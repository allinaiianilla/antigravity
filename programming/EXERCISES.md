# 编程分阶段实操任务书（12 个通关挑战）

> **通关规则**：每完成一题，在下方 `[ ]` 改成 `[x]`，并把你的改动提交到 GitHub。  
> **不会就用** [`prompts/PROMPT_LIBRARY.md`](../prompts/PROMPT_LIBRARY.md) 里的 Prompt #5（苏格拉底导师），别直接要答案！

---

## 🟢 青铜级（Week 1~3：跑起来 + 改一点点）

- [ ] **挑战 1：个性化打招呼**
  - 运行 `python3 programming/labs/01_greeting.py`。
  - 改动目标：除了名字，再询问“今天想练英语还是编程”，并根据回答打印不同的鼓励语。
- [ ] **挑战 2：升级猜数字游戏**
  - 运行 `python3 programming/labs/03_guess_number.py`。
  - 改动目标：新增一个“地狱难度（1~100，最多猜 6 次）”，并记录历史最佳成绩。
- [ ] **挑战 3：扩充你的专属词库**
  - 在 [`english/VOCAB_BANK.json`](../english/VOCAB_BANK.json) 里亲手新增 **3 个**你平时最想学会的英文词或短语（注意检查 JSON 逗号和引号！）。
- [ ] **挑战 4：运行词库测验**
  - 运行 `python3 programming/labs/02_vocab_quiz.py` 完成一轮 5 题测验，并看一遍它的错题复习输出。

---

## 🔵 白银级（Week 4~8：读写数据 + 真实工具）

- [ ] **挑战 5：给词库加上“按分类抽题”**
  - 给 `02_vocab_quiz.py` 加一个启动选项：让用户选择练 `all`、`coding`、`daily` 还是 `work`。
- [ ] **挑战 6：新增 `add-word` 命令**
  - 在 [`tools/study_cli.py`](../tools/study_cli.py) 里新增一个命令，允许通过终端直接向 `VOCAB_BANK.json` 添加新词。
- [ ] **挑战 7：统计连续学习天数（Streak）**
  - 读懂 `tools/study_cli.py` 的 `cmd_stats` 函数，新增一个逻辑：根据 `logs/YYYY-MM-DD_*.md` 的日期计算当前连续打卡天数。
- [ ] **挑战 8：写出你的第一个单元测试**
  - 新建 `programming/labs/test_quiz.py`，用 Python 内置 `unittest` 测试“答案去掉前后空格和大小写后依然算对”。

---

## 🟣 黄金级（Week 9~12：独立设计 + AI 协同交付）

- [ ] **挑战 9：写一份 1 页的需求说明书**
  - 构思 1 个你生活中的真实小痛点，写进 `programming/MY_PROJECT_SPEC.md`（写清楚：痛点、输入、输出、MVP 范围）。
- [ ] **挑战 10：做出 MVP 可运行版本**
  - 用 AI 结对编程 5 步法把工具做出来，放在 `programming/my_project/`。
- [ ] **挑战 11：用 AI 做一次严格 Code Review 并重构**
  - 把核心文件丢给 Prompt #7，至少采纳 2 条改进意见并提交 commit。
- [ ] **挑战 12：写英文版运行说明并完成展示**
  - 给你的小项目配一份简洁清晰的英文 `README.md`，并用英文向 AI 介绍它 5 轮！
