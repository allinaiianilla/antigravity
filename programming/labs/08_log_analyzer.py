"""Lab 08: Log & Error Analyzer (解决“面对几百行报错日志不知从何看起”问题).

Parses standard log lines like:
    2026-12-21 10:15:02 ERROR TimeoutError: Request timed out after 5s

Run:
    python3 programming/labs/08_log_analyzer.py --demo
    python3 programming/labs/08_log_analyzer.py path/to/app.log
"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

LOG_PATTERN = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>DEBUG|INFO|WARNING|WARN|ERROR|CRITICAL)\s+(?P<message>.+)$"
)
EXC_PATTERN = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*(?:Error|Exception|Warning))")

DEMO_LOG = """\
2026-12-21 09:00:01 INFO Study CLI started
2026-12-21 09:01:12 WARNING Cache miss for key: vocab_q1
2026-12-21 09:02:44 ERROR TimeoutError: API did not respond in 5s
2026-12-21 09:03:10 ERROR TimeoutError: API did not respond in 5s
2026-12-21 09:05:00 INFO Quiz session finished (score=4/5)
2026-12-21 09:10:22 ERROR ValueError: Invalid amount '-10'
2026-12-21 09:12:00 WARNING Budget usage reached 85%
2026-12-21 09:15:33 ERROR TimeoutError: API did not respond in 5s
2026-12-21 09:20:00 CRITICAL DiskQuotaError: Unable to write backup
"""


def analyze_lines(lines: list[str]) -> dict:
    """Summarize log levels, top error types, and peak error hours."""
    levels: Counter[str] = Counter()
    error_types: Counter[str] = Counter()
    error_messages: Counter[str] = Counter()
    unparsed = 0

    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        match = LOG_PATTERN.match(line)
        if not match:
            unparsed += 1
            continue

        level = match.group("level")
        if level == "WARN":
            level = "WARNING"
        msg = match.group("message").strip()
        levels[level] += 1

        if level in {"ERROR", "CRITICAL"}:
            exc_match = EXC_PATTERN.match(msg)
            err_type = exc_match.group(1) if exc_match else "GeneralError"
            error_types[err_type] += 1
            error_messages[msg] += 1

    return {
        "levels": dict(levels),
        "error_types": error_types.most_common(5),
        "top_errors": error_messages.most_common(5),
        "unparsed": unparsed,
    }


def format_report(summary: dict) -> str:
    lines = ["=== 日志诊断报告 (Log Analysis Report) ==="]
    lines.append("级别统计：")
    for level in ["INFO", "WARNING", "ERROR", "CRITICAL", "DEBUG"]:
        count = summary["levels"].get(level, 0)
        if count:
            lines.append(f"  - {level:<8} : {count}")

    if summary["error_types"]:
        lines.append("\n高频异常类型 (Top Errors)：")
        for err_type, count in summary["error_types"]:
            lines.append(f"  - {err_type:<20} x {count}")

    if summary["top_errors"]:
        lines.append("\n最值得优先排查的具体报错：")
        for msg, count in summary["top_errors"]:
            lines.append(f"  - [{count}x] {msg}")

    if summary["unparsed"]:
        lines.append(f"\n未能匹配标准格式的行数：{summary['unparsed']}")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze application logs and highlight top errors")
    parser.add_argument("log_file", nargs="?", type=Path, help="Path to log file")
    parser.add_argument("--demo", action="store_true", help="Run analysis on built-in sample log")
    args = parser.parse_args()

    if args.demo or not args.log_file:
        print("（运行内置示例日志。传入文件路径可分析你的真实日志。）\n")
        raw_lines = DEMO_LOG.splitlines()
    else:
        raw_lines = args.log_file.read_text(encoding="utf-8", errors="ignore").splitlines()

    print(format_report(analyze_lines(raw_lines)))


if __name__ == "__main__":
    main()
