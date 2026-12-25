# 使用说明书：手把手教你用这套学习系统（HOW TO USE）

> **先放心**：仓库里有 18 个文件，但你**绝对不需要全打开，也不需要一次性看完**。  
> 这份文档只做一件事：用最具体、照着做就能跑通的方式，告诉你 **点哪里、说什么、敲什么、什么时候做**。

---

## 一、先记住一个极简画面：你只有 3 个角色要配合

| 角色 | 作用 | 你怎么用它 |
| :--- | :--- | :--- |
| **📱 你 + AI 对话窗（主战场）** | 练习、纠错、出题、陪练 | 你先开口/先猜/先试，AI 秒级诊断 |
| **🗂️ 这个 GitHub 仓库（大脑硬盘）** | 存计划、词库、代码、日志 | 手机端只当“参考书/看板”；电脑端用来跑脚本和改代码 |
| **🔄 每天 1 个闭环（发动机）** | 防止“看了就忘” | **先试一下 → 看 AI 改错 → 自己再用一次 → 记 1 行** |

**一句话总结你每天要做的事**：
> 打开手机对话框 → 跟 AI 练 1 次（英语或编程）→ 让 AI 帮你把收获记进 GitHub 仓库。

---

## 二、手机端手把手操作（你现在就能照做）

你不需要在手机上装 Python，也不需要用命令行，**只需要会发消息**。

### 场景 1：5 分钟练英语（照抄这 4 步）

**第 1 步（你发给 AI）**——不用每次翻仓库，直接复制这句：
```text
开始今天的 5 分钟英语练习：一次只问我 1 个简单问题，我答完你最多指出 2 个问题，给我 1 个更地道的升级版，再让我造 1 句。每条回复不超过 6 行。
```
*(或者你想按剧本练：打开 [`prompts/PROMPT_LIBRARY.md`](./prompts/PROMPT_LIBRARY.md)，复制里面的 Prompt #1、#2 或 #3 发给我。)*

**第 2 步（AI 会问你）**：
> Great! Question 1: What did you do earlier today? (Try a short English sentence!)

**第 3 步（你先硬着头皮答，不怕错）**：
```text
Today I build a study plan with AI on phone.
```

**第 4 步（AI 诊断升级，你再照着用 1 句）**：
- AI 会告诉你：
  - 诊断：`build` 过去式用 `built`；`on phone` 建议加 `my`。
  - 升级版：`Today I built a study plan with AI on my phone.`
  - 锁存任务：请你用 `on my phone` 再造 1 句。
- 你立刻回一句自己的生活句子，比如：`I read news on my phone every morning.`
- **这样就算完成 1 轮高质量闭环！** 聊 2~3 轮就可以收工。

---

### 场景 2：5 分钟手机练 Python（不用敲键盘）

**直接发给 AI**：
```text
我在手机上，给我出 1 道入门级 Python「读代码猜输出」题，代码 6~10 行，等我猜完再解释。
```
- 你回复你猜的输出结果（猜错完全没关系）。
- AI 会逐行用大白话讲清楚为什么输出这个结果。
- **进阶玩法**：发这句让 AI 结合仓库带你读代码：
  ```text
  打开仓库里的 programming/labs/01_greeting.py，逐行用大白话解释这个脚本是怎么工作的，再问我 1 个理解题。
  ```

---

### 场景 3：不打开电脑，怎么把学习记录存进 GitHub？

在当前这个已连接 GitHub 的对话里，你**什么文件都不用手动编辑**，练完直接发一句：
```text
把刚才我们练的内容整理成今天的学习日志，写进 logs/ 目录并推送到 GitHub。
```
如果你想顺便把新学到的好词加进词库，直接说：
```text
把 "on my phone" 和 "get the hang of" 加到 english/VOCAB_BANK.json 里并推送。
```
AI 会自动帮你按 [`templates/DAILY_LOG_TEMPLATE.md`](./templates/DAILY_LOG_TEMPLATE.md) 的格式写入并提交。

---

### 场景 4：手机上怎么查看仓库里的文档？

1. 打开浏览器或 GitHub App，进入：  
   https://github.com/allinaiianilla/antigravity
2. 往下滑会看到 [`README.md`](./README.md) 的导航表格，**直接点蓝色链接**就能跳转。
3. 手机上只推荐平时常看这 3 个页面：
   - [`prompts/PROMPT_LIBRARY.md`](./prompts/PROMPT_LIBRARY.md)（不知道怎么提问时，进去复制一条）
   - [`english/SCENARIOS_AND_DRILLS.md`](./english/SCENARIOS_AND_DRILLS.md)（想看中英表达升级对照时看）
   - `logs/` 文件夹（偶尔翻看自己以前写了啥，超有成就感）

---

## 三、电脑端手把手操作（有电脑时跑代码 & 改文件）

当你坐在电脑前，想真正动手跑脚本、改 Python 代码时，按下面步骤来。

### 第一次准备（只需做 1 次）

打开终端（Windows 用 PowerShell/CMD，Mac/Linux 用 Terminal），依次运行：

```bash
# 1. 把仓库下载到电脑
git clone https://github.com/allinaiianilla/antigravity.git

# 2. 进入仓库文件夹
cd antigravity

# 3. 确认电脑有 Python 3（能打印版本号就行，比如 Python 3.12.x）
python3 --version
```
*(Windows 如果 `python3` 报错，改成 `python --version`，下面所有命令里的 `python3` 也换成 `python`。)*

---

### 日常直接可用的 6 条工具命令（v2.0）

在 `antigravity` 文件夹里运行：

| 你想干嘛 | 复制运行这条命令 | 运行后会发生什么 |
| :--- | :--- | :--- |
| **看今天要做什么** | `python3 tools/study_cli.py today` | 打印今日 5 分钟/15 分钟任务 + 随机抽 1 个推荐词和例句 |
| **查任意一周的双轨课表** | `python3 tools/study_cli.py roadmap --week 1` | 同时显示第 N 周的「编程解决问题目标」+「英语真实沟通任务」 |
| **按阶段/分类背单词** | `python3 tools/study_cli.py quiz --count 5 --quarter Q1` | 终端出题：自评 `y`/`n`（没记住的下次优先考；支持 `--quarter Q1~Q4` 和 `--category`） |
| **安全添加新词条** | `python3 tools/study_cli.py add-word` | 交互式把新词写进 `english/VOCAB_BANK.json`，不怕 JSON 写错 |
| **生成今天的日志** | `python3 tools/study_cli.py new-log` | 自动在 `logs/` 下新建 `YYYY-MM-DD_dayXX.md`，填好模板 |
| **看累积进度与连续天数** | `python3 tools/study_cli.py stats` | 显示 80 词库分布、已掌握数、连续打卡天数、建议当前周次 |

---

### 运行 8 个「解决真实问题」的 Python 实战脚本

```bash
# Q1 入门三件套（先体验成就感）
python3 programming/labs/01_greeting.py
python3 programming/labs/03_guess_number.py
python3 programming/labs/02_vocab_quiz.py --quarter Q1

# Q1~Q2 实用工具五件套（直接解决生活/工作问题）
python3 programming/labs/04_expense_tracker.py add 35 food "午餐牛肉面"
python3 programming/labs/04_expense_tracker.py summary --budget 3000
python3 programming/labs/05_file_organizer.py ./some_folder          # 先预览不真移动！
python3 programming/labs/06_habit_srs_engine.py --demo               # 模拟遗忘曲线排期
python3 programming/labs/07_text_note_search.py "反馈闭环"           # 全文搜本地笔记
python3 programming/labs/08_log_analyzer.py --demo                   # 报错日志 Top 诊断

# 一键跑通全部自动化单元测试
python3 -m unittest discover -s programming/tests -v
```

### 你怎么自己动手改代码？（以挑战 1 为例）

1. 打开 [`programming/EXERCISES.md`](./programming/EXERCISES.md)，挑一个还没打钩的 `[ ]` 挑战（先做挑战 1）。
2. 用编辑器（比如 VS Code）打开对应文件（如 `programming/labs/01_greeting.py`）。
3. **先自己试着改**；如果不知道怎么改，把代码发给 AI，并加上 Prompt #5：
   ```text
   我想给这段代码加一个功能：[写你想加什么]。先别直接给我完整代码，分步骤提示我怎么改。
   ```
4. 改完立刻在终端重跑一次验证有没有报错。
5. 如果报错了，把**报错全文 + 相关代码**发给 AI，用 Prompt #8 查原因并自己修复。

### 改完怎么同步回 GitHub？

```bash
# 1. 看改了哪些文件
git status

# 2. 把改动加入暂存区
git add .

# 3. 提交（括号里用简单英文写改了啥，顺手练英语！）
git commit -m "feat: customize greeting script"

# 4. 推送到 GitHub
git push origin main
```
*(如果下次你让 AI 在云端改过仓库，电脑上开工前先跑一句 `git pull` 拉取最新内容。)*

---

## 四、不知道打开哪个文件？直接按需求查表

| 我现在的情况 | 只打开这 1 个东西 | 忽略其他 |
| :--- | :--- | :--- |
| 只有 5 分钟、脑子很累 | [`prompts/PROMPT_LIBRARY.md`](./prompts/PROMPT_LIBRARY.md) → 复制 Prompt #1 | 其他都不用看 |
| 想练具体英文场景/看地道说法 | [`english/SCENARIOS_AND_DRILLS.md`](./english/SCENARIOS_AND_DRILLS.md) | 不用管编程文件夹 |
| 有电脑，想练 Python | [`programming/EXERCISES.md`](./programming/EXERCISES.md) → 按顺序打钩 | 不用从头读 `PLAN.md` |
| 想背单词、看自己的进度 | 运行 `python3 tools/study_cli.py quiz` 和 `stats` | — |
| 想学阅读/写作/决策等新领域 | [`meta_learning/AI_LEARNING_DOMAINS.md`](./meta_learning/AI_LEARNING_DOMAINS.md) + Prompt #9/#10 | — |
| 周日晚上想复盘 | [`templates/WEEKLY_REVIEW_TEMPLATE.md`](./templates/WEEKLY_REVIEW_TEMPLATE.md) + Prompt #12 | — |
| 忘了这套方法的整体逻辑 | [`PLAN.md`](./PLAN.md) | — |

---

## 五、可直接照抄的「一周执行课表」（新手前 4 周）

每天不需要固定时间，碎片时间即可：

| 星期 | 时长 | 具体做什么 | 产出 |
| :--- | :--- | :--- | :--- |
| **周一** | 5~15 min | 手机：用 Prompt #1 聊 3 轮英语 | 1 个升级表达 + 1 句自造句 |
| **周二** | 5~15 min | 手机：用 Prompt #6 猜 1 道 Python 代码输出题 | 弄懂 1 个小语法点 |
| **周三** | 15 min | 手机/电脑：选 [`SCENARIOS_AND_DRILLS.md`](./english/SCENARIOS_AND_DRILLS.md) 1 个场景对练 5 轮 | 记下 2 个新表达 |
| **周四** | 15~30 min | 电脑（或手机看代码）：运行/推进 [`EXERCISES.md`](./programming/EXERCISES.md) 的 1 个挑战 | 1 次小改动或 `git push` |
| **周五** | 5 min | 极简保底日：抽 3~5 个词或聊 2 轮英语 | 不断链就行！ |
| **周六** | 15~30 min | 自由玩：用 Prompt #9（费曼法）讲 1 个新概念给 AI 听，或改小游戏 | 1 条“讲明白了”的笔记 |
| **周日** | 10~15 min | 复盘日：把本周几句话丢给 Prompt #12，让 AI 做诊断并定下周 3 个微目标 | 1 份周复盘日志 |

> **最低及格线**：这 7 天里只要完成 **3 天**，就远远超过绝大多数人。

---

## 六、常见卡点 Q&A

**Q1：漏了好几天没学，怎么办？**  
**绝对不要补作业！** 直接当今天是新的一天，发一句：`帮我做今天 5 分钟的保底英语练习`，重新接上就行。

**Q2：我觉得 `study_cli.py` 代码太长看不懂？**  
太正常了！你不需要一次全看懂。只问 AI 一小段：`帮我只解释 tools/study_cli.py 里的 cmd_today 函数，用大白话讲`。

**Q3：想往词库里加自己的单词，怕 JSON 格式写错？**  
直接发给 AI：`帮我把这 3 个词加进 english/VOCAB_BANK.json：[词1、词2、词3]`，AI 会帮你保证 JSON 格式正确并推送。

**Q4：我目前没有电脑，能一直用手机学下去吗？**  
完全可以！前 4 周你只需要：
1. 每天用手机跟 AI 练英语（Prompt #1~#4）
2. 每周 2 次用手机做「读代码猜输出 / 找 Bug」（Prompt #6）
3. 每次练完让我帮你更新仓库里的 `logs/` 和 `VOCAB_BANK.json`
等什么时候坐到电脑前，直接 `git clone` 下来体验脚本就行。

**Q5：现在下一步立刻做什么？**  
直接回到聊天框，复制下面**任意一句**发给我，立刻开始：
- `开始 Day 1 英语，用 Prompt #1 跟我聊 3 轮`
- `给我出 1 道手机端 Python 读代码猜输出题`
- `用大白话给我讲一遍 programming/labs/01_greeting.py`
