"""Lab 06: Spaced Repetition (SRS) Scheduler Engine (解决“背完就忘”的遗忘曲线问题).

Simplified SM-2 algorithm:
- Quality score 1 = Forgot (reset interval to 1 day)
- Quality score 2 = Hard   (small interval boost, slight ease drop)
- Quality score 3 = Good   (standard SM-2 progression)
- Quality score 4 = Easy   (larger interval boost, ease increase)

Run:
    python3 programming/labs/06_habit_srs_engine.py --demo
"""

from __future__ import annotations

import argparse
import datetime as dt
from dataclasses import dataclass


@dataclass
class CardState:
    card_id: str
    interval_days: int = 0
    repetitions: int = 0
    ease: float = 2.5
    due_date: str = ""


def review_card(state: CardState, quality: int, today: dt.date | None = None) -> CardState:
    """Compute the next SRS state for a card given quality 1..4."""
    if quality not in {1, 2, 3, 4}:
        raise ValueError("评分必须是 1（忘了）/ 2（模糊）/ 3（记住）/ 4（秒答）")

    ref_date = today or dt.date.today()
    ease = state.ease
    reps = state.repetitions

    if quality == 1:
        reps = 0
        interval = 1
        ease = max(1.3, round(ease - 0.2, 2))
    elif quality == 2:
        reps += 1
        interval = 1 if reps == 1 else max(2, round(state.interval_days * 1.2))
        ease = max(1.3, round(ease - 0.1, 2))
    elif quality == 3:
        reps += 1
        if reps == 1:
            interval = 1
        elif reps == 2:
            interval = 4
        else:
            interval = max(5, round(state.interval_days * ease))
    else:  # quality == 4 (easy)
        reps += 1
        if reps == 1:
            interval = 3
        elif reps == 2:
            interval = 7
        else:
            interval = max(8, round(state.interval_days * ease * 1.3))
        ease = round(ease + 0.15, 2)

    due = (ref_date + dt.timedelta(days=interval)).isoformat()
    return CardState(
        card_id=state.card_id,
        interval_days=interval,
        repetitions=reps,
        ease=ease,
        due_date=due,
    )


def due_today(cards: list[CardState], today: dt.date | None = None) -> list[CardState]:
    """Return cards whose due_date is empty or on/before today."""
    cutoff = (today or dt.date.today()).isoformat()
    return [c for c in cards if not c.due_date or c.due_date <= cutoff]


def run_demo() -> None:
    print("=== 简化版 SM-2 间隔重复模拟（观察记忆间隔如何越拉越长）===")
    card = CardState(card_id="get-the-hang-of")
    sim_date = dt.date(2026, 12, 21)
    sequence = [(3, "记住"), (3, "记住"), (4, "秒答"), (1, "突然忘了"), (3, "重新记住")]

    for step, (q, label) in enumerate(sequence, start=1):
        card = review_card(card, quality=q, today=sim_date)
        print(
            f"第 {step} 次复习（{sim_date}，自评：{q}-{label}） → "
            f"下次间隔 {card.interval_days} 天 | 下次复习：{card.due_date} | "
            f"熟练度因子：{card.ease}"
        )
        sim_date = dt.date.fromisoformat(card.due_date)


def main() -> None:
    parser = argparse.ArgumentParser(description="Simplified SM-2 SRS Scheduler")
    parser.add_argument("--demo", action="store_true", help="Run a 5-step review simulation")
    args = parser.parse_args()
    if args.demo or True:
        run_demo()


if __name__ == "__main__":
    main()
