"""Lab 03: Number Guessing Game (带难度分级与输入校验的猜数字小游戏).

Run:
    python3 programming/labs/03_guess_number.py
"""

import random

DIFFICULTIES = {
    "1": ("Easy (1-10)", 10, 5),
    "2": ("Normal (1-30)", 30, 6),
    "3": ("Hard (1-100)", 100, 7),
}


def ask_int(prompt: str) -> int | None:
    """Safely ask the user for an integer; return None if they want to quit."""
    while True:
        raw = input(prompt).strip().lower()
        if raw in {"q", "quit", "exit"}:
            return None
        try:
            return int(raw)
        except ValueError:
            print("请输入有效数字（或输入 q 退出）。Please enter a valid number.")


def play_game() -> None:
    print("=== 猜数字小游戏 / Guess the Number ===")
    print("[1] 简单 (1-10, 5 次机会)")
    print("[2] 普通 (1-30, 6 次机会)")
    print("[3] 困难 (1-100, 7 次机会)")

    choice = input("选择难度 [默认 1]: ").strip() or "1"
    label, max_num, max_tries = DIFFICULTIES.get(choice, DIFFICULTIES["1"])
    target = random.randint(1, max_num)

    print(f"\n开始挑战：{label}，你有 {max_tries} 次机会！输入 q 可随时退出。")

    for attempt in range(1, max_tries + 1):
        guess = ask_int(f"第 {attempt}/{max_tries} 次猜测：")
        if guess is None:
            print("已退出游戏，下次再来！")
            return

        if guess < 1 or guess > max_num:
            print(f"提示：请输入 1 到 {max_num} 之间的数字。")
            continue

        if guess == target:
            print(f"🎉 猜中了！答案就是 {target}，你用了 {attempt} 次！")
            return
        if guess < target:
            print("偏小了 (Too low) ↑")
        else:
            print("偏大了 (Too high) ↓")

    print(f"\n机会用完啦，正确答案是 {target}。Try again next time!")


if __name__ == "__main__":
    play_game()
