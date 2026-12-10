---
title: 工作记忆规范
linkTitle: 工作记忆规范
weight: 2
description: 两层制工作记忆：编年体 Session Log 完整保留 + AGENTS.md 定期索引。
---

Agent 是「失忆的天才」。项目运转所需的部落知识（Tribal Knowledge）必须显式沉淀，
否则同样的坑会反复踩、被否决的方案会被重新实现。

## 两层制

### 第一层：编年体 Session Log（完整保留）

- 位置：`docs/sessions/YYYY-MM-DD-<主题>.md`；
- 每个开发会话结束即写，规范见 `docs/specs/SESSION-LOG.md`；
- 只增不改：记录当时的判断，哪怕事后被证明是错的——**当某个修复日后出问题，
  你最想看的正是当初为什么这么做**。

### 第二层：AGENTS.md 定期索引

- 位置：仓库根 `AGENTS.md`（Agent 开工必读的第一份文件）；
- 每次里程碑（或每周）把 Session Log 总结为索引：进行中的主题、关键取舍、
  已否决方案、下一步方向；
- 只有索引没有原始记录 = 部落知识二次失传，两层缺一不可。

## 记录什么

| 记录 | 位置 |
|---|---|
| 需求与验收标准 | SPEC（`docs/specs/`） |
| 方案取舍与边界 | DESIGN + ADR（`site/content/zh/design/`） |
| 会话过程与 Why | Session Log（`docs/sessions/`） |
| 主题索引 | `AGENTS.md` |
| 用户-facing 变更 | 站点文档同步更新（docs 与代码同 PR） |
