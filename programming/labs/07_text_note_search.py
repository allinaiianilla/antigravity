"""Lab 07: Local Markdown Note Search (解决“笔记多了找不到”问题，通往 RAG 第一步).

Features:
- Multi-keyword search across all Markdown files in a folder
- Simple relevance scoring (keyword match count + filename bonus)
- Line-numbered context snippets

Run:
    python3 programming/labs/07_text_note_search.py "反馈闭环"
    python3 programming/labs/07_text_note_search.py "python json" --dir .
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass
class SearchHit:
    file_path: Path
    score: int
    snippets: list[tuple[int, str]]


def search_markdown(root: Path, query: str, max_snippets: int = 3) -> list[SearchHit]:
    """Search Markdown files under root for all query terms (case-insensitive)."""
    terms = [t.lower() for t in query.split() if t.strip()]
    if not terms:
        return []

    hits: list[SearchHit] = []
    for md_file in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in md_file.relative_to(root).parts):
            continue
        text = md_file.read_text(encoding="utf-8", errors="ignore")
        lower_text = text.lower()
        name_lower = md_file.name.lower()

        if not all(term in lower_text or term in name_lower for term in terms):
            continue

        score = sum(lower_text.count(term) for term in terms)
        score += sum(5 for term in terms if term in name_lower)

        snippets: list[tuple[int, str]] = []
        for lineno, line in enumerate(text.splitlines(), start=1):
            ll = line.lower()
            if any(term in ll for term in terms):
                clean = line.strip()
                if len(clean) > 120:
                    clean = clean[:117] + "..."
                snippets.append((lineno, clean))
                if len(snippets) >= max_snippets:
                    break

        hits.append(SearchHit(file_path=md_file, score=score, snippets=snippets))

    hits.sort(key=lambda h: (-h.score, str(h.file_path)))
    return hits


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description="Search local Markdown notes with relevance ranking")
    parser.add_argument("query", help="Search keywords (space-separated AND match)")
    parser.add_argument("--dir", type=Path, default=repo_root, help="Directory to search")
    parser.add_argument("--top", type=int, default=8, help="Max files to show")
    args = parser.parse_args()

    hits = search_markdown(args.dir, args.query)[: max(1, args.top)]
    if not hits:
        print(f"没有找到同时包含 '{args.query}' 的 Markdown 文档。")
        return

    print(f"=== 搜索 '{args.query}' | 命中 {len(hits)} 个文档 ===")
    for hit in hits:
        try:
            display = hit.file_path.relative_to(args.dir)
        except ValueError:
            display = hit.file_path
        print(f"\n[{hit.score:>3} pts] {display}")
        for lineno, snippet in hit.snippets:
            print(f"  L{lineno}: {snippet}")


if __name__ == "__main__":
    main()
