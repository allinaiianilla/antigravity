"""AI-Native Learning OS CLI Tool (零依赖命令行学习助手).

Commands:
    python3 tools/study_cli.py today       # 查看今日最小闭环任务 + 推荐词条
    python3 tools/study_cli.py quiz        # 启动单词主动回忆测验（支持 --count / --category）
    python3 tools/study_cli.py new-log     # 生成今日 Markdown 学习日志
    python3 tools/study_cli.py stats       # 查看仓库词库、日志与练习进度统计
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = REPO_ROOT / "logs"
VOCAB_FILE = REPO_ROOT / "english" / "VOCAB_BANK.json"
PROGRESS_FILE = REPO_ROOT / "english" / "progress_local.json"
TEMPLATE_FILE = REPO_ROOT / "templates" / "DAILY_LOG_TEMPLATE.md"
LABS_DIR = REPO_ROOT / "programming" / "labs"

# Allow importing Lab 02 quiz logic directly without extra packages.
sys.path.insert(0, str(LABS_DIR))
import importlib.util  # noqa: E402


def load_vocab_items() -> list[dict]:
    if not VOCAB_FILE.exists():
        return []
    return json.loads(VOCAB_FILE.read_text(encoding="utf-8"))


def load_progress() -> dict[str, dict[str, int]]:
    if not PROGRESS_FILE.exists():
        return {}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def cmd_today(_args: argparse.Namespace) -> None:
    today = dt.date.today().isoformat()
    vocab = load_vocab_items()
    pick = random.choice(vocab) if vocab else None

    print(f"=== 今日 AI 颠覆性学习任务 ({today}) ===")
    print("\n[5 分钟保底版 / Minimum Viable Study]")
    print("  1. 英语：打开 prompts/PROMPT_LIBRARY.md，用 Prompt #1 跟 AI 聊 2 轮。")
    if pick:
        print(f"  2. 今日推荐词：{pick['word']} — {pick['zh']}")
        print(f"     例句：{pick['example']}")
    print("  3. 记录：写 1 句你今天学到的东西（越短越好）。")

    print("\n[15~30 分钟标准闭环]")
    print("  1. 运行测验：python3 tools/study_cli.py quiz --count 5")
    print("  2. 编程挑战：打开 programming/EXERCISES.md，推进 1 小步或用 Prompt #6 猜代码输出。")
    print("  3. 生成日志：python3 tools/study_cli.py new-log")


def cmd_quiz(args: argparse.Namespace) -> None:
    quiz_path = LABS_DIR / "02_vocab_quiz.py"
    spec = importlib.util.spec_from_file_location("vocab_quiz", quiz_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"无法加载测验脚本: {quiz_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.run_quiz(count=max(1, args.count), category=args.category)


def cmd_new_log(args: argparse.Namespace) -> None:
    LOGS_DIR.mkdir(parents=True, exist_ok=True)
    date_str = args.date or dt.date.today().isoformat()
    existing = sorted(LOGS_DIR.glob(f"{date_str}*.md"))
    if existing and not args.force:
        print(f"今日日志已存在：{existing[0].relative_to(REPO_ROOT)}")
        print("如需新建另一份，可加 --force 或指定 --label。")
        return

    day_num = len(list(LOGS_DIR.glob("*.md"))) + 1
    suffix = args.label or f"day{day_num:02d}"
    target = LOGS_DIR / f"{date_str}_{suffix}.md"

    template = TEMPLATE_FILE.read_text(encoding="utf-8")
    content = (
        template.replace("{{DATE}}", date_str)
        .replace("{{DAY_NUM}}", f"{day_num:02d}")
    )
    target.write_text(content, encoding="utf-8")
    print(f"已生成日志：{target.relative_to(REPO_ROOT)}")


def cmd_stats(_args: argparse.Namespace) -> None:
    vocab = load_vocab_items()
    progress = load_progress()
    logs = sorted(LOGS_DIR.glob("*.md")) if LOGS_DIR.exists() else []
    labs = sorted(LABS_DIR.glob("*.py")) if LABS_DIR.exists() else []

    categories: dict[str, int] = {}
    for item in vocab:
        cat = item.get("category", "other")
        categories[cat] = categories.get(cat, 0) + 1

    mastered = sum(
        1 for stat in progress.values()
        if stat.get("correct", 0) >= 2 and stat.get("correct", 0) > stat.get("wrong", 0)
    )
    reviewed = len(progress)

    print("=== 学习系统进度统计 (Learning OS Stats) ===")
    print(f"  词库总量：{len(vocab)} 个（分类：{', '.join(f'{k}:{v}' for k, v in sorted(categories.items()))}）")
    print(f"  已复习词条：{reviewed} 个 | 初步掌握（答对≥2且多于答错）：{mastered} 个")
    print(f"  学习日志：{len(logs)} 篇")
    if logs:
        print(f"  最近一篇：{logs[-1].relative_to(REPO_ROOT)}")
    print(f"  可运行编程实验：{len(labs)} 个")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Antigravity AI-Native Learning OS CLI"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_today = sub.add_parser("today", help="Show today's minimum viable study plan")
    p_today.set_defaults(func=cmd_today)

    p_quiz = sub.add_parser("quiz", help="Run the interactive English vocab quiz")
    p_quiz.add_argument("--count", type=int, default=5, help="Number of words")
    p_quiz.add_argument("--category", default="all", help="Word category filter")
    p_quiz.set_defaults(func=cmd_quiz)

    p_log = sub.add_parser("new-log", help="Create a new daily log from template")
    p_log.add_argument("--date", help="Date in YYYY-MM-DD (default: today)")
    p_log.add_argument("--label", help="Custom filename suffix")
    p_log.add_argument("--force", action="store_true", help="Create even if today's log exists")
    p_log.set_defaults(func=cmd_new_log)

    p_stats = sub.add_parser("stats", help="Show study repository statistics")
    p_stats.set_defaults(func=cmd_stats)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
