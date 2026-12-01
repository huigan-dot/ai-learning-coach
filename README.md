# AI 学习教练

一个面向长期学习的 AI skill。它先了解学习者的目标、已有基础和时间，再查找资料、画出学习地图、制定一周计划，并根据作品与反馈调整下一步。适用于英语、编程、投资知识、健身等需要逐步练习的主题。

## 它能做什么

- **了解起点。** 结合已有作品或短练习判断各项能力，记下独立完成的部分和得到的帮助。
- **规划一周。** 给出全局学习地图，每次将本周任务细化到材料、动作、预计时长、产出和验收。多个科目共用时间预算。
- **联网选材。** 按学习者的语言、视频和材料偏好检索，核对资料出处。可使用已安装的 Agent Reach 补充站内搜索和字幕，并分别说明实际查到的内容与画面。
- **陪练与复盘。** 新知识可先看短示范，再自己试。按需使用苏格拉底式提问，根据作品给反馈，安排跨周复测。
- **保存进度。** 每份定稿计划为独立 Markdown，后续反馈和调整追加在该计划内，跨会话从记录继续。

## 安装

需要已安装 [Git](https://git-scm.com/) 和支持文件读写的 Codex 或 Claude Code。联网检索需要当前助手具备网络访问能力。Agent Reach 为可选补充工具，可按其[官方说明](https://github.com/Panniantong/Agent-Reach)安装。仅运行链接采集脚本时需要 Python 3。

### Codex

将仓库克隆到用户级 skills 目录。PowerShell 中执行：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE/.agents/skills" | Out-Null
git clone https://github.com/huigan-dot/ai-learning-coach.git "$env:USERPROFILE/.agents/skills/ai-learning-coach"
```

开始新会话，在对话中输入：

```text
使用 $ai-learning-coach。我想学习 Python，先了解我的基础和可用时间，再帮我制定第一周计划。
```

若 skill 未出现在可选列表，可在新会话中直接指定其文件路径，或在仓库目录内说“请读取当前目录的 SKILL.md”。

### Claude Code

如果只使用 Claude Code，可将仓库克隆到用户级 skills 目录：

```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE/.claude/skills" | Out-Null
git clone https://github.com/huigan-dot/ai-learning-coach.git "$env:USERPROFILE/.claude/skills/ai-learning-coach"
```

在 Claude Code 新会话中输入 `/ai-learning-coach`，或指定 `SKILL.md` 的完整路径并提出学习需求。Codex 与 Claude Code 要共享同一份学习记录时，应让两个入口指向同一个可写目录；两个独立克隆各自保有自己的档案。

### 已有本地目录

也可以直接在本项目目录启动助手，请它读取 `SKILL.md`。如果需要技能出现在用户级目录，将该目录复制或链接到相应的 skills 目录。先检查目标位置已有内容，避免覆盖旧档案。

## 开始学习

首次启动时，老师会使用 `assets/templates/` 中的模板，为缺失的个人偏好、本周安排和计划目录创建空白文件。已有文件会保留。

可以这样提出需求：

```text
我想提高英语听力，先了解我的基础。我的母语是中文，希望优先看视频。
```

```text
我已经学过收入和成本，请用苏格拉底式提问考考我是否理解利润。
```

```text
继续上次的课。今天只有 20 分钟，请结合我的记录调整。
```

需要直接解释时可以说“先直接讲给我听”。提出新学科或新一周计划时，老师会先确认必要的能力、时间和材料偏好。

## 更新

在仓库目录执行 `git pull --ff-only`。个人目录不在 Git 跟踪范围内；更新前仍建议备份学习档案。若修改了 skill 自身的已跟踪文件，先检查本地修改，再决定如何合并。

## 致谢与许可

本项目采用 **CC BY-NC 4.0 署名-非商业性使用许可**，第三方材料按各自许可使用。完整说明见 [LICENSE.md](LICENSE.md)。

教学方法参考韩先凯（byoungd）及贡献者的[《人生进阶指南》](https://github.com/byoungd/up)，相关改编及来源见 [references/method.md](references/method.md)。其正文与学习模板采用 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)，商业用途需另获授权。

苏格拉底课堂参考 [Jane Street 的 socratic-tutor](https://github.com/janestreet/agent_skills/tree/45a7e47ad18b692e0df94df5619bc38b482f3d51/socratic-tutor)，已依本项目工作流改编，其 MIT 许可原文见 [references/LICENSE-socratic-tutor.txt](references/LICENSE-socratic-tutor.txt)。

单次聚焦一项能力、根据练习提供即时反馈的教学安排，也参考了 [mattpocock/skills 的 teach](https://github.com/mattpocock/skills/tree/main/skills/productivity/teach)。本项目的课堂规则可独立使用。
