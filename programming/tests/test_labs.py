"""Automated unit tests for Antigravity Python labs (zero external deps).

Run:
    python3 -m unittest discover -s programming/tests -v
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

LABS_DIR = Path(__file__).resolve().parent.parent / "labs"


def load_lab(filename: str, module_name: str):
    path = LABS_DIR / filename
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {path}")
    mod = importlib.util.module_from_spec(spec)
    # Register in sys.modules before exec_module so @dataclass works cleanly in Python 3.12
    import sys

    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod


greeting_mod = load_lab("01_greeting.py", "lab01_greeting")
quiz_mod = load_lab("02_vocab_quiz.py", "lab02_quiz")
expense_mod = load_lab("04_expense_tracker.py", "lab04_expense")
organizer_mod = load_lab("05_file_organizer.py", "lab05_organizer")
srs_mod = load_lab("06_habit_srs_engine.py", "lab06_srs")
search_mod = load_lab("07_text_note_search.py", "lab07_search")
log_mod = load_lab("08_log_analyzer.py", "lab08_log")


class TestLabs(unittest.TestCase):
    def test_greeting_focus_branches(self):
        self.assertIn("英语", greeting_mod.build_greeting("Alex", "1"))
        self.assertIn("Python", greeting_mod.build_greeting("Alex", "python"))
        self.assertIn("Learner", greeting_mod.build_greeting("   ", ""))

    def test_vocab_bank_quarters_and_normalization(self):
        all_items = quiz_mod.load_vocab()
        self.assertGreaterEqual(len(all_items), 80)
        q1_items = quiz_mod.load_vocab(quarter="Q1")
        q4_items = quiz_mod.load_vocab(quarter="Q4")
        self.assertEqual(len(q1_items), 20)
        self.assertEqual(len(q4_items), 20)
        self.assertEqual(quiz_mod.normalize("  Hello   WORLD "), "hello world")

    def test_expense_tracker_add_and_budget_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "expenses.csv"
            expense_mod.add_expense("45.5", "food", "lunch", "2026-12-01", csv_path)
            expense_mod.add_expense("50", "books", "python", "2026-12-02", csv_path)
            rows = expense_mod.load_expenses(csv_path, "2026-12")
            summary = expense_mod.summarize(rows, budget=100.0)
            self.assertEqual(summary["total"], Decimal("95.50"))
            self.assertEqual(summary["status"], "warning")
            with self.assertRaises(ValueError):
                expense_mod.add_expense("-5", "food", "bad", "2026-12-03", csv_path)

    def test_file_organizer_dry_run_and_apply(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "photo.png").write_text("img", encoding="utf-8")
            (root / "notes.md").write_text("hi", encoding="utf-8")
            (root / "notes_copy.unknown").write_text("x", encoding="utf-8")

            preview = organizer_mod.organize_directory(root, apply=False)
            self.assertEqual(len(preview), 3)
            self.assertTrue((root / "photo.png").exists())  # Dry-run moves nothing

            organizer_mod.organize_directory(root, apply=True)
            self.assertTrue((root / "images" / "photo.png").exists())
            self.assertTrue((root / "documents" / "notes.md").exists())
            self.assertTrue((root / "others" / "notes_copy.unknown").exists())

            # Idempotent: second run has no top-level files left
            self.assertEqual(organizer_mod.organize_directory(root, apply=False), [])

    def test_srs_engine_progression_and_reset(self):
        base = dt.date(2026, 12, 21)
        card = srs_mod.CardState(card_id="refactor")
        card = srs_mod.review_card(card, quality=3, today=base)
        self.assertEqual(card.interval_days, 1)
        card = srs_mod.review_card(card, quality=3, today=base)
        self.assertEqual(card.interval_days, 4)
        card = srs_mod.review_card(card, quality=1, today=base)
        self.assertEqual(card.interval_days, 1)
        self.assertEqual(card.repetitions, 0)

    def test_markdown_search_ranks_hits(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "python_tips.md").write_text("Learn Python loops and Python tests.", encoding="utf-8")
            (root / "other.md").write_text("Only python once.", encoding="utf-8")
            hits = search_mod.search_markdown(root, "python")
            self.assertEqual(len(hits), 2)
            self.assertEqual(hits[0].file_path.name, "python_tips.md")

    def test_log_analyzer_counts_top_errors(self):
        lines = log_mod.DEMO_LOG.splitlines()
        report = log_mod.analyze_lines(lines)
        self.assertEqual(report["levels"]["ERROR"], 4)
        self.assertEqual(report["levels"]["CRITICAL"], 1)
        self.assertEqual(report["error_types"][0], ("TimeoutError", 3))


if __name__ == "__main__":
    unittest.main()
