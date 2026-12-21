"""Lab 01: Basic Input/Output (基础输入输出与双语问候).

Run:
    python3 programming/labs/01_greeting.py
"""


def build_greeting(name: str, focus: str) -> str:
    """Return a bilingual greeting based on user's name and study focus."""
    clean_name = name.strip() or "Learner"
    choice = focus.strip().lower()

    if choice in {"1", "english", "en", "英语"}:
        return (
            f"你好，{clean_name}！今天主攻【英语】：记住“先开口，再纠错”。\n"
            f"Hi {clean_name}! Focus on English today: speak first, refine later."
        )
    if choice in {"2", "python", "coding", "code", "编程"}:
        return (
            f"你好，{clean_name}！今天主攻【Python】：先把最小版本跑起来。\n"
            f"Hi {clean_name}! Focus on Python today: make it work, then make it clean."
        )
    return (
        f"你好，{clean_name}！欢迎来到 AI 颠覆性学习系统。\n"
        f"Hi {clean_name}! Welcome to your AI-Native Learning OS."
    )


def main() -> None:
    name = input("你叫什么名字？(What's your name?) ").strip()
    focus = input("今天想练什么？[1] 英语  [2] 编程  [直接回车=都看看]: ")
    print("\n" + build_greeting(name, focus))


if __name__ == "__main__":
    main()
