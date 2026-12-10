---
title: 文档驱动开发：ha-infra 的工程约定
linkTitle: 文档驱动开发
date: 2026-12-10
description: 借鉴 pgsty/oink SDD 方法论，ha-infra 采用「先文档后代码、小步可验收、Session Log 即资产」的开发模式。
---

> 文档不是代码写完以后的补充，而是写代码之前的输入、开发过程中的工作记忆，以及交付时的验收标准。

ha-infra 自 2026-12-10 起切换为**文档驱动开发（SDD）**模式。方法论参考
[pgsty/oink 的 SDD 实践](https://oink.pgsty.com/zh/blog/sdd/)，结合本项目（Ansible 基础设施代码）落地为以下约定。

## 三条铁律

1. **先许愿，后动工**：任何功能/角色开发前必须有 SPEC（需求）与 DESIGN（设计）文档，人读过后拍板开工。
2. **小步快跑**：每个 PR 是一个可独立验收的小单元（单个角色或单个 playbook 的一处增强），禁止一次性糊大的。
3. **验收照手册走**：交付 = 代码 + 文档 + 验证记录；验收人按文档站教程把流程走通才算数。

## 文档三分类

| 类别 | 位置 | 说明 |
|---|---|---|
| 参考与交付 | `site/content/zh/docs/` | 面向使用者：架构、安装、运维、排障 |
| 设计决策 | `site/content/zh/design/`（ADR） | 记录 Why：取舍、边界、否决方案 |
| 工作记忆 | `AGENTS.md` + `docs/sessions/` | 两层制：编年体原始记录 + 定期整理的索引 |

## Agent 协作要点（供 AI 编码代理阅读）

- 开工先读 `AGENTS.md`（索引）→ 相关 ADR（取舍）→ `docs/specs/`（模板与流程）；
- 动手前把 SPEC/DESIGN 按模板写好放在 `docs/specs/`，提交进 PR；
- 每个开发会话结束写 Session Log（`docs/sessions/YYYY-MM-DD-<主题>.md`），记录 What/How/**Why**；
- 单元级别的 YAML/Jinja 自测自报，不做逐行人工 review；宏观方向与架构品味由人把控；
- 复杂度惩罚：能用 Ansible 内置模块就不用自定义插件，能一行说明白的逻辑不引入第二抽象。

## 为什么是 SDD

ha-infra 的维护者就是 AI 编码代理 + 人类架构师的组合。Agent 是「失忆的天才」——
昨天的取舍、踩过的坑必须写在它能读到的地方，否则它会把你早就否掉的方案重新实现一遍，
而且实现得还挺完整。**Session Log 比代码更难得**：代码只记录 What 和 How，Why 必须在文档里。

> 如果一个变更交付不出质量合格的文档，那这个变更就不应该合入。
