"""AI-Native Learning OS CLI Tool (零依赖命令行学习助手 v2.0).

Commands:
    python3 tools/study_cli.py today                        # 今日最小闭环任务 + 推荐词条
    python3 tools/study_cli.py roadmap --week 1             # 查看第 1~52 周双轨课表（编程+英语）
    python3 tools/study_cli.py quiz --count 5 --quarter Q1  # 单词主动回忆测验（支持分类/季度）
    python3 tools/study_cli.py add-word                     # 安全添加新词条到 VOCAB_BANK.json
    python3 tools/study_cli.py new-log                      # 生成今日 Markdown 学习日志
    python3 tools/study_cli.py stats                        # 统计词库、连续打卡天数、实验与掌握度
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import random
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = REPO_ROOT / "logs"
VOCAB_FILE = REPO_ROOT / "english" / "VOCAB_BANK.json"
PROGRESS_FILE = REPO_ROOT / "english" / "progress_local.json"
TEMPLATE_FILE = REPO_ROOT / "templates" / "DAILY_LOG_TEMPLATE.md"
LABS_DIR = REPO_ROOT / "programming" / "labs"
PROG_CURRICULUM = REPO_ROOT / "programming" / "YEAR_CURRICULUM.md"
ENG_CURRICULUM = REPO_ROOT / "english" / "YEAR_CURRICULUM.md"


def load_vocab_items() -> list[dict]:
    if not VOCAB_FILE.exists():
        return []
    return json.loads(VOCAB_FILE.read_text(encoding="utf-8"))


def save_vocab_items(items: list[dict]) -> None:
    VOCAB_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def load_progress() -> dict[str, dict[str, int]]:
    if not PROGRESS_FILE.exists():
        return {}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def parse_week_row(md_path: Path, week: int) -> list[str] | None:
    """Extract a specific week row (e.g. **W01**) from a curriculum Markdown table."""
    if not md_path.exists():
        return None
    target = f"**W{week:02d}**"
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("|") and target in line:
            cols = [c.strip() for c in line.strip().strip("|").split("|")]
            return cols
    return None


def compute_streak(logs: list[Path]) -> int:
    """Count consecutive days of logs ending at the most recent logged date."""
    dates: set[dt.date] = set()
    pattern = re.compile(r"^(\d{4}-\d{2}-\d{2})")
    for path in logs:
        m = pattern.match(path.name)
        if m:
            try:
                dates.add(dt.date.fromisoformat(m.group(1)))
            except ValueError:
                continue
    if not dates:
        return 0
    latest = max(dates)
    streak = 0
    cursor = latest
    while cursor in dates:
        streak += 1
        cursor -= dt.timedelta(days=1)
    return streak


def cmd_today(_args: argparse.Namespace) -> None:
    today = dt.date.today().isoformat()
    vocab = load_vocab_items()
    q1_pool = [v for v in vocab if v.get("quarter") == "Q1"] or vocab
    pick = random.choice(q1_pool) if q1_pool else None

    print(f"=== 今日 AI 颠覆性学习任务 ({today}) ===")
    print("\n[5 分钟保底版 / Minimum Viable Study]")
    print("  1. 英语：打开 prompts/PROMPT_LIBRARY.md，用 Prompt #1 跟 AI 聊 2 轮。")
    if pick:
        print(f"  2. 今日推荐词（{pick.get('quarter', 'Q1')}）：{pick['word']} — {pick['zh']}")
        print(f"     例句：{pick['example']}")
    print("  3. 记录：写 1 句你今天学到的东西（越短越好）。")

    print("\n[15~30 分钟标准闭环]")
    print("  1. 查本周目标：python3 tools/study_cli.py roadmap --week 1")
    print("  2. 单词测验：python3 tools/study_cli.py quiz --count 5 --quarter Q1")
    print("  3. 编程实战：打开 programming/YEAR_CURRICULUM.md 或运行 labs/*.py")
    print("  4. 生成日志：python3 tools/study_cli.py new-log")


def cmd_roadmap(args: argparse.Namespace) -> None:
    week = args.week
    if not (1 <= week <= 52):
        print("请输入 1 到 52 之间的周数。")
        return

    quarter = f"Q{(week - 1) // 13 + 1}"
    print(f"=== 第 {week:02d} 周双轨学习任务（{quarter}）===")

    prog_cols = parse_week_row(PROG_CURRICULUM, week)
    if prog_cols and len(prog_cols) >= 6:
        print("\n[💻 编程课：解决真实问题]")
        print(f"  课名：{prog_cols[1]}")
        print(f"  🎯 解决问题：{prog_cols[2]}")
        print(f"  💪 解锁能力：{prog_cols[3]}")
        print(f"  ✅ 验收产出：{prog_cols[4]}")
        print(f"  🛠 最小知识：{prog_cols[5]}")
    else:
        print("\n[💻 编程课] 未找到对应周次，请查看 programming/YEAR_CURRICULUM.md。")

    eng_cols = parse_week_row(ENG_CURRICULUM, week)
    if eng_cols and len(eng_cols) >= 6:
        print("\n[🗣️ 英语课：真实场景使用]")
        print(f"  主题：{eng_cols[1]}")
        print(f"  🎯 沟通问题：{eng_cols[2]}")
        print(f"  💪 表达能力：{eng_cols[3]}")
        print(f"  💬 万能句型：{eng_cols[4]}")
        print(f"  ✅ 通关任务：{eng_cols[5]}")
    else:
        print("\n[🗣️ 英语课] 未找到对应周次，请查看 english/YEAR_CURRICULUM.md。")

    print(f"\n💡 快捷测验：python3 tools/study_cli.py quiz --count 5 --quarter {quarter}")


def cmd_quiz(args: argparse.Namespace) -> None:
    quiz_path = LABS_DIR / "02_vocab_quiz.py"
    spec = importlib.util.spec_from_file_location("vocab_quiz", quiz_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"无法加载测验脚本: {quiz_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.run_quiz(count=max(1, args.count), category=args.category, quarter=args.quarter)


def cmd_add_word(args: argparse.Namespace) -> None:
    word = args.word or input("英文单词/短语: ").strip()
    zh = args.zh or input("中文释义: ").strip()
    category = (args.category or input("分类 [daily/work/coding/thinking/meta/communication/api_data/product]: ").strip() or "daily").lower()
    quarter = (args.quarter or input("阶段 [Q1/Q2/Q3/Q4, 默认 Q1]: ").strip() or "Q1").upper()
    example = args.example or input("英文例句: ").strip()
    tip = args.tip or input("记忆/用法提示（可留空）: ").strip()

    if not word or not zh:
        print("单词和中文释义不能为空。")
        return

    slug = re.sub(r"[^a-z0-9]+", "-", word.lower()).strip("-") or "word"
    items = load_vocab_items()
    if any(item.get("id") == slug or item.get("word", "").lower() == word.lower() for item in items):
        print(f"词条 '{word}' 已存在，未重复添加。")
        return

    entry = {
        "id": slug,
        "word": word,
        "zh": zh,
        "category": category,
        "quarter": quarter if quarter in {"Q1", "Q2", "Q3", "Q4"} else "Q1",
        "example": example or f"I'll practice using '{word}' today.",
        "tip": tip or "来自日常实战新增。",
    }
    items.append(entry)
    save_vocab_items(items)
    print(f"✅ 已添加词条：{entry['word']} ({entry['quarter']} · {entry['category']}) — 词库现共 {len(items)} 词。")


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
    quarters: dict[str, int] = {}
    for item in vocab:
        cat = item.get("category", "other")
        categories[cat] = categories.get(cat, 0) + 1
        q = item.get("quarter", "Q1")
        quarters[q] = quarters.get(q, 0) + 1

    mastered = sum(
        1 for stat in progress.values()
        if stat.get("correct", 0) >= 2 and stat.get("correct", 0) > stat.get("wrong", 0)
    )
    reviewed = len(progress)
    streak = compute_streak(logs)
    suggested_week = min(52, max(1, (len(logs) // 5) + 1))

    print("=== 学习系统进度统计 (Learning OS Stats) ===")
    print(f"  词库总量：{len(vocab)} 个")
    print(f"    按阶段：{', '.join(f'{k}:{v}' for k, v in sorted(quarters.items()))}")
    print(f"    按分类：{', '.join(f'{k}:{v}' for k, v in sorted(categories.items()))}")
    print(f"  已复习词条：{reviewed} 个 | 初步掌握（答对≥2且多于答错）：{mastered} 个")
    print(f"  学习日志：{len(logs)} 篇 | 当前连续记录：{streak} 天")
    if logs:
        print(f"  最近一篇：{logs[-1].relative_to(REPO_ROOT)}")
    print(f"  可运行编程实验：{len(labs)} 个 | 建议当前周次：W{suggested_week:02d}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Antigravity AI-Native Learning OS CLI v2.0"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_today = sub.add_parser("today", help="Show today's minimum viable study plan")
    p_today.set_defaults(func=cmd_today)

    p_roadmap = sub.add_parser("roadmap", help="Show a specific week's dual-track goal")
    p_roadmap.add_argument("--week", type=int, default=1, help="Week number (1-52)")
    p_roadmap.set_defaults(func=cmd_roadmap)

    p_quiz = sub.add_parser("quiz", help="Run the interactive English vocab quiz")
    p_quiz.add_argument("--count", type=int, default=5, help="Number of words")
    p_quiz.add_argument("--category", default="all", help="Word category filter")
    p_quiz.add_argument("--quarter", default="all", help="Quarter filter: all, Q1, Q2, Q3, Q4")
    p_quiz.set_defaults(func=cmd_quiz)

    p_add = sub.add_parser("add-word", help="Add a new vocab entry safely")
    p_add.add_argument("--word", help="English word or phrase")
    p_add.add_argument("--zh", help="Chinese meaning")
    p_add.add_argument("--category", help="Category tag")
    p_add.add_argument("--quarter", help="Quarter tag (Q1-Q4)")
    p_add.add_argument("--example", help="Example sentence")
    p_add.add_argument("--tip", help="Usage tip")
    p_add.set_defaults(func=cmd_add_word)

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
