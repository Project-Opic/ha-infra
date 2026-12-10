# docs/specs — 文档驱动开发（SDD）工作区

本目录是 SDD 流程的**执行层**：SPEC / DESIGN / ADR 模板与进行中条目。
流程说明见站点 [SDD 工作流](https://project-opic.github.io/ha-infra/zh/contribute/sdd-workflow/)，
工作记忆规范见 [Session Log 规范](SESSION-LOG.md)。

## 目录

| 路径 | 说明 |
|---|---|
| `templates/spec-template.md` | 需求文档模板（用户故事 + 验收标准必填） |
| `templates/design-template.md` | 设计文档模板（方案对比 + 边界 + 回退） |
| `templates/adr-template.md` | 架构决策记录模板 |
| `SESSION-LOG.md` | 会话日志写作规范 |
| `active/` | 进行中的 SPEC/DESIGN（完成后归档到 `archive/` 并在站点留档） |
| `archive/` | 已交付条目的归档 |

## 当前进行中

| # | 主题 | 状态 | 链接 |
|---|---|---|---|
| 1 | harbor 角色补全（ADR-002 落地） | 📋 SPEC 待写 | active/0001-harbor-role/ |

## 使用约定

1. 开工：复制模板到 `active/<NNNN>-<slug>/`，填写 SPEC；人评审通过后再写 DESIGN；
2. 设计含架构取舍时，同步产出 ADR 到 `site/content/zh/design/`（与代码同 PR）；
3. 交付：SPEC/DESIGN 移 `archive/`，站点 docs 同步更新，Session Log 入库。
