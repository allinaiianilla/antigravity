"""Lab 04: Personal Expense Tracker (解决“钱不知道花哪了”问题).

Features:
- Add expenses stored in CSV (UTF-8, Excel-friendly)
- Summarize spending by category and month
- Budget warning when monthly spend reaches >= 80% or exceeds budget

Run:
    python3 programming/labs/04_expense_tracker.py add 35 food "午餐牛肉面"
    python3 programming/labs/04_expense_tracker.py summary --budget 3000
    python3 programming/labs/04_expense_tracker.py list --limit 10
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

DEFAULT_FILE = Path(__file__).resolve().parent / "expenses_local.csv"
FIELDNAMES = ["date", "amount", "category", "note"]


def parse_amount(raw: str) -> Decimal:
    """Validate and return a positive monetary amount with 2 decimal places."""
    try:
        value = Decimal(raw).quantize(Decimal("0.01"))
    except InvalidOperation as exc:
        raise ValueError(f"无效金额: {raw}") from exc
    if value <= 0:
        raise ValueError("金额必须大于 0。")
    return value


def add_expense(
    amount: str,
    category: str,
    note: str = "",
    date_str: str | None = None,
    file_path: Path = DEFAULT_FILE,
) -> dict[str, str]:
    """Append one expense row to CSV and return the stored record."""
    valid_amount = parse_amount(amount)
    row_date = date_str or dt.date.today().isoformat()
    dt.date.fromisoformat(row_date)  # Validate YYYY-MM-DD format

    record = {
        "date": row_date,
        "amount": f"{valid_amount:.2f}",
        "category": category.strip().lower() or "other",
        "note": note.strip(),
    }

    file_exists = file_path.exists() and file_path.stat().st_size > 0
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(record)
    return record


def load_expenses(file_path: Path = DEFAULT_FILE, month: str | None = None) -> list[dict[str, str]]:
    """Load expenses from CSV, optionally filtered by YYYY-MM."""
    if not file_path.exists():
        return []
    with file_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if month:
        rows = [r for r in rows if r.get("date", "").startswith(month)]
    return rows


def summarize(rows: list[dict[str, str]], budget: float | None = None) -> dict:
    """Compute total spending, category breakdown, and budget status."""
    by_category: dict[str, Decimal] = defaultdict(lambda: Decimal("0.00"))
    total = Decimal("0.00")
    for row in rows:
        amt = Decimal(row["amount"])
        by_category[row["category"]] += amt
        total += amt

    sorted_cats = sorted(by_category.items(), key=lambda kv: kv[1], reverse=True)
    status = "ok"
    if budget is not None and budget > 0:
        ratio = float(total) / budget
        if ratio > 1.0:
            status = "exceeded"
        elif ratio >= 0.8:
            status = "warning"

    return {
        "count": len(rows),
        "total": total,
        "by_category": [(k, v) for k, v in sorted_cats],
        "budget": budget,
        "status": status,
    }


def format_summary(data: dict, month: str) -> str:
    lines = [f"=== 支出汇总 ({month}) | 共 {data['count']} 笔 ==="]
    lines.append(f"  总支出：¥{data['total']:.2f}")
    if data["budget"]:
        pct = (float(data["total"]) / data["budget"]) * 100
        remaining = Decimal(str(data["budget"])) - data["total"]
        lines.append(f"  预算使用：{pct:.1f}%（剩余 ¥{remaining:.2f}）")
        if data["status"] == "exceeded":
            lines.append("  🚨 预警：已超出本月预算！")
        elif data["status"] == "warning":
            lines.append("  ⚠️ 提醒：已使用 ≥80% 预算，注意节制。")
    if data["by_category"]:
        lines.append("  分类明细：")
        for cat, amt in data["by_category"]:
            share = (amt / data["total"] * 100) if data["total"] > 0 else Decimal("0")
            lines.append(f"    - {cat:<12} ¥{amt:>8.2f}  ({share:>5.1f}%)")
    else:
        lines.append("  暂无记录。")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Personal CSV Expense Tracker")
    parser.add_argument("--file", type=Path, default=DEFAULT_FILE, help="CSV data file path")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="Record a new expense")
    p_add.add_argument("amount", help="Expense amount (positive number)")
    p_add.add_argument("category", help="Category, e.g. food, transport, books")
    p_add.add_argument("note", nargs="?", default="", help="Optional note")
    p_add.add_argument("--date", help="Date YYYY-MM-DD (default: today)")

    p_sum = sub.add_parser("summary", help="Show monthly expense summary")
    p_sum.add_argument("--month", default=dt.date.today().strftime("%Y-%m"), help="YYYY-MM")
    p_sum.add_argument("--budget", type=float, default=None, help="Monthly budget limit")

    p_list = sub.add_parser("list", help="List recent expenses")
    p_list.add_argument("--limit", type=int, default=10, help="Rows to show")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "add":
        rec = add_expense(args.amount, args.category, args.note, args.date, args.file)
        print(f"已记账：{rec['date']} | {rec['category']} | ¥{rec['amount']} | {rec['note']}")
    elif args.command == "summary":
        rows = load_expenses(args.file, args.month)
        print(format_summary(summarize(rows, args.budget), args.month))
    elif args.command == "list":
        rows = load_expenses(args.file)[-max(1, args.limit) :]
        if not rows:
            print("暂无支出记录。")
            return
        for r in rows:
            print(f"{r['date']} | {r['category']:<10} | ¥{r['amount']:>8} | {r['note']}")


if __name__ == "__main__":
    main()
