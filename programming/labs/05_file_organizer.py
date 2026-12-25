"""Lab 05: Safe File Organizer (解决“桌面/下载目录太乱找不到文件”问题).

Safety first:
- Defaults to --dry-run (preview only, moves NOTHING unless --apply is passed)
- Prevents overwriting by auto-renaming duplicate filenames (file_1.ext)
- Idempotent: running twice won't move already-organized files

Run:
    python3 programming/labs/05_file_organizer.py ./messy_folder          # preview only
    python3 programming/labs/05_file_organizer.py ./messy_folder --apply  # actually move
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

CATEGORY_MAP: dict[str, set[str]] = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".rtf"},
    "spreadsheets": {".csv", ".xlsx", ".xls", ".tsv"},
    "code": {".py", ".js", ".ts", ".html", ".css", ".json", ".yaml", ".yml", ".sh"},
    "audio_video": {".mp3", ".wav", ".mp4", ".mov", ".mkv"},
    "archives": {".zip", ".tar", ".gz", ".7z", ".rar"},
}


def classify_extension(suffix: str) -> str:
    """Map a file extension to a category folder name."""
    ext = suffix.lower()
    for category, extensions in CATEGORY_MAP.items():
        if ext in extensions:
            return category
    return "others"


def unique_destination(dest: Path) -> Path:
    """Avoid overwriting existing files by appending _1, _2, ..."""
    if not dest.exists():
        return dest
    stem, suffix, parent = dest.stem, dest.suffix, dest.parent
    idx = 1
    while True:
        candidate = parent / f"{stem}_{idx}{suffix}"
        if not candidate.exists():
            return candidate
        idx += 1


def plan_moves(target_dir: Path) -> list[tuple[Path, Path]]:
    """Compute (source, destination) pairs for top-level files only."""
    moves: list[tuple[Path, Path]] = []
    reserved: set[Path] = set()

    for entry in sorted(target_dir.iterdir()):
        if not entry.is_file() or entry.name.startswith("."):
            continue
        category = classify_extension(entry.suffix)
        dest = entry.parent / category / entry.name
        while dest.exists() or dest in reserved:
            dest = unique_destination(dest)
            if dest in reserved:
                dest = dest.parent / f"{dest.stem}_x{dest.suffix}"
        reserved.add(dest)
        moves.append((entry, dest))
    return moves


def organize_directory(target_dir: Path, apply: bool = False) -> list[tuple[Path, Path]]:
    """Preview or apply file moves inside target_dir."""
    if not target_dir.is_dir():
        raise FileNotFoundError(f"目录不存在: {target_dir}")
    moves = plan_moves(target_dir)
    if apply:
        for src, dst in moves:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
    return moves


def main() -> None:
    parser = argparse.ArgumentParser(description="Safe file organizer with dry-run preview")
    parser.add_argument("directory", type=Path, help="Folder to organize")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files (without this flag, only previews)",
    )
    args = parser.parse_args()

    moves = organize_directory(args.directory, apply=args.apply)
    if not moves:
        print("没有需要整理的文件。")
        return

    mode = "已执行移动" if args.apply else "预览模式（未真实移动，加 --apply 执行）"
    print(f"=== {mode} | 共 {len(moves)} 个文件 ===")
    for src, dst in moves:
        print(f"  {src.name}  →  {dst.relative_to(args.directory)}")


if __name__ == "__main__":
    main()
