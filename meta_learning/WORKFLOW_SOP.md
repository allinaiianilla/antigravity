# 标准操作流程（SOP）：每天 / 每周 / 每月怎么执行

> 目标：**把启动门槛降到 10 秒以内**，让你在手机上、通勤时、疲惫时都能丝滑跑通闭环。

---

## 一、三档每日模式（按当天精力自由选）

### 🟢 档位 A：5 分钟保底模式（最忙/最累时用）
1. 打开 [`prompts/PROMPT_LIBRARY.md`](../prompts/PROMPT_LIBRARY.md) → 复制 **Prompt #1**。
2. 和 AI 完成 **2 轮英语对话**（先自己答，再看 Upgrade，再造 1 句）。
3. 发一句总结给 AI 存入今天日志 → **今日打卡完成 ✅**。

### 🟡 档位 B：15 分钟标准模式（推荐日常主力）
1. **5 min 英语**：复习 5 个词条（`python3 tools/study_cli.py quiz --count 5` 或直接看 `VOCAB_BANK.json`）+ 2 轮场景对话。
2. **8 min 编程**：
   - 有电脑：打开 [`programming/EXERCISES.md`](../programming/EXERCISES.md) 推进 1 个小改动并运行验证。
   - 仅手机：用 **Prompt #6** 玩 1 道「读代码猜输出 / 找 Bug」微游戏。
3. **2 min 锁存**：记下今天 **1 个英语新表达 + 1 个编程小领悟**。

### 🔵 档位 C：30~60 分钟深度模式（周末/整块时间）
1. **15 min 英语深练**：用 **Prompt #3** 完成 1 场 5~8 轮完整角色扮演，总结 3 条改进。
2. **30 min 项目推进**：用 AI 结对编程 5 步法给仓库里的脚本加真实功能，提交 Git commit（用英文写 commit message）。
3. **10 min 费曼巩固**：选今天最容易模糊的 1 个概念，用 **Prompt #9** 讲给 AI 学生听，直到讲顺。

---

## 二、每周日复盘 SOP（15 分钟）

1. 回顾 `logs/` 下本周所有学习记录。
2. 复制 [`templates/WEEKLY_REVIEW_TEMPLATE.md`](../templates/WEEKLY_REVIEW_TEMPLATE.md) 创建本周复盘文件。
3. 把本周摘要贴给 **Prompt #12**（每周 AI 诊断与自适应调参）。
4. **只做 1 个减法 + 定下周 3 个微目标**（绝不贪多！）。
5. 推送到 GitHub。

---

## 三、每月迭代 SOP（20 分钟）

1. 运行 `python3 tools/study_cli.py stats` 查看累积产出。
2. 给 [`english/VOCAB_BANK.json`](../english/VOCAB_BANK.json) 补充本月最实用的新词。
3. 回顾 [`PLAN.md`](../PLAN.md) 的阶段里程碑：如果太简单，把难度上调半档；如果连续两周完不成，就把目标砍半、保住闭环。
4. 选 1 个跨学科微主题（参考 [`AI_LEARNING_DOMAINS.md`](./AI_LEARNING_DOMAINS.md)）做一次迁移实战。
