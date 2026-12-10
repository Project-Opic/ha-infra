---
title: SDD 工作流
linkTitle: SDD 工作流
weight: 1
description: SPEC → DESIGN → 任务拆解 → 实现 → 验收的完整流程与准出门禁。
---

> 宏观路线和方向有没有走错，这是不能偷懒的地方。——[SDD 方法论](/zh/blog/sdd/)

## 流程总览

```mermaid
flowchart LR
    A[SPEC 需求文档] --> B[DESIGN 设计文档]
    B --> C[任务拆解<br/>小步 PR]
    C --> D[实现 + 自测]
    D --> E[对抗审查<br/>Agent × Agent]
    E --> F[人工验收<br/>照手册走通]
    F --> G[合并 + Session Log]
```

## 第一步：SPEC（许愿）

- 用 `docs/specs/templates/spec-template.md` 写需求：**用户故事 + 验收标准**是必填；
- 人类必须读 SPEC（至少读用户故事），拍板「对，就是这个」后才允许进入设计；
- SPEC 含糊 = 抽卡。宁可花半天把愿望说清楚，也不要边跑边改方向。

## 第二步：DESIGN（设计）

- 用 `docs/specs/templates/design-template.md`：目标、约束、方案对比、边界、回退预案；
- 涉及架构取舍的必须写 ADR（`site/content/zh/design/`，复制 adr-template.md）；
- 设计评审通过（人签字）才允许动工。

## 第三步：任务拆解

- 每个 PR 一个可独立验收的小单元：单个角色的 defaults/tasks/templates，或单个 playbook 的一处增强；
- PR 描述里链接 SPEC/DESIGN/ADR，附验证记录（实机输出或 molecule 结果）。

## 第四步：实现与测试

- 实现：Agent 主力；单元级（YAML/Jinja 语法、--check 干跑）自测自报；
- 对抗审查：第二个 Agent 以反对立场 review，双方都达不成共识才升级到人；
- 暴力测试：实机 `--check` + 单节点灰度 + 稳态门禁（`15.verify`）三段式。

## 第五步：验收（人工，不可外包）

- 照文档站手册把受影响流程走一遍（[快速开始](/zh/docs/quickstart/) 是最低验收集）；
- 验收 = 拿自己的信誉背书。没过验收的代码不许合并。

## 复杂度惩罚

- 能用内置模块就不用自定义插件；能变量解决就不加新角色；
- 任何「看起来更通用」的抽象，必须在 DESIGN 中论证必要性，否则拒绝；
- 代码行数不是资产，**Session Log 才是**。
