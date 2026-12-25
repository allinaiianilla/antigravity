"""Lab 02: Interactive Bilingual Vocab Quiz (升级版单词测验 + 错题追踪).

Reads structured vocabulary from english/VOCAB_BANK.json and records local
review stats in english/progress_local.json (ignored by git).

Run:
    python3 programming/labs/02_vocab_quiz.py
    python3 programming/labs/02_vocab_quiz.py --count 5 --category coding
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
VOCAB_FILE = REPO_ROOT / "english" / "VOCAB_BANK.json"
PROGRESS_FILE = REPO_ROOT / "english" / "progress_local.json"


def load_vocab(category: str | None = None, quarter: str | None = None) -> list[dict]:
    """Load vocabulary entries, optionally filtered by category and quarter."""
    items = json.loads(VOCAB_FILE.read_text(encoding="utf-8"))
    if category and category != "all":
        items = [item for item in items if item.get("category") == category]
    if quarter and quarter.lower() != "all":
        target_q = quarter.upper()
        items = [item for item in items if item.get("quarter", "").upper() == target_q]
    return items


def load_progress() -> dict[str, dict[str, int]]:
    """Load local quiz progress counters."""
    if not PROGRESS_FILE.exists():
        return {}
    try:
        return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def save_progress(progress: dict[str, dict[str, int]]) -> None:
    """Persist local quiz progress."""
    PROGRESS_FILE.write_text(
        json.dumps(progress, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def choose_words(items: list[dict], progress: dict[str, dict[str, int]], count: int) -> list[dict]:
    """Prioritize words with fewer correct answers or more misses."""
    shuffled = items[:]
    random.shuffle(shuffled)

    def priority_key(item: dict) -> tuple[int, int]:
        stat = progress.get(item["id"], {"correct": 0, "wrong": 0})
        score = stat.get("correct", 0) - stat.get("wrong", 0)
        return (score, stat.get("correct", 0))

    shuffled.sort(key=priority_key)
    return shuffled[: min(count, len(shuffled))]


def normalize(text: str) -> str:
    """Normalize text for forgiving comparison."""
    return " ".join(text.strip().lower().split())


def run_quiz(count: int = 5, category: str = "all", quarter: str = "all") -> None:
    """Run an interactive flashcard/recall quiz in the terminal."""
    items = load_vocab(category=category, quarter=quarter)
    if not items:
        print(
            f"没有找到分类 '{category}' / 季度 '{quarter}' 的词条，请检查 english/VOCAB_BANK.json。"
        )
        return

    progress = load_progress()
    selected = choose_words(items, progress, count)
    missed: list[dict] = []
    correct_count = 0

    print(
        f"\n=== 英语高频词主动回忆测验（共 {len(selected)} 题，分类：{category}，阶段：{quarter}）==="
    )
    print("规则：看到英文先在脑中想中文意思，按回车看答案并自评是否答对。\n")

    for idx, item in enumerate(selected, start=1):
        q_tag = item.get("quarter", "Q1")
        print(f"[{idx}/{len(selected)}] {item['word']}  ({q_tag} · {item['category']})")
        input("先想一想意思（或输入你的答案），按回车揭晓答案: ")
        print(f"  中文：{item['zh']}")
        print(f"  例句：{item['example']}")
        print(f"  提示：{item['tip']}")

        verdict = normalize(input("  你答对/记住了吗？[y=记住了 / n=没记住 / q=提前结束]: "))
        if verdict == "q":
            print("\n已提前结束，本轮进度已保存。")
            break

        stat = progress.setdefault(item["id"], {"correct": 0, "wrong": 0})
        if verdict in {"y", "yes", "1", "ok", "对"}:
            stat["correct"] += 1
            correct_count += 1
            print("  ✅ 已记录：掌握度 +1\n")
        else:
            stat["wrong"] += 1
            missed.append(item)
            print("  🔁 已记录：下次会优先再抽到它！\n")

    save_progress(progress)
    print(f"=== 本轮小结：记住 {correct_count} / {len(selected)} ===")
    if missed:
        print("待加强词条（推荐用它们各造 1 个短句发给 AI 纠错）：")
        for item in missed:
            print(f"  - {item['word']}: {item['zh']}")
    else:
        print("太棒了，这一轮全部拿下！")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Interactive bilingual vocab quiz")
    parser.add_argument("--count", type=int, default=5, help="Number of words to quiz")
    parser.add_argument(
        "--category",
        default="all",
        help="Filter category: all, daily, coding, work, thinking, meta, communication, api_data, product",
    )
    parser.add_argument(
        "--quarter",
        default="all",
        help="Filter quarter: all, Q1, Q2, Q3, Q4",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_quiz(count=max(1, args.count), category=args.category, quarter=args.quarter)


if __name__ == "__main__":
    main()
