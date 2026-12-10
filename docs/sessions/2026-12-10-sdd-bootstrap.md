# 2026-12-10 SDD 引导会话：仓库独立、文档站上线与工程约定确立

## 背景

- `ha-infra` 自 `opic-deploy` 独立成仓（subtree split 保留历史）；
- 任务：参考 pgsty/oink 的 SDD 方法论（<https://oink.pgsty.com/zh/blog/sdd/>），
  建立全套工程文档与伴生文档站，开发模式切换为文档驱动。

## 过程

1. `git subtree split --prefix=ha-infra` 生成独立历史，推送至新仓库
   `Project-Opic/ha-infra`（原目录保留 MOVED.md 防双源漂移）；
2. 选定 oink Hugo 主题（Docsy 血统，Hugo Module 引入）+ oink-starter 骨架；
3. 文档三分类落地：
   - 参考与交付：`site/content/zh/docs/`（迁移既有 docs/ 十篇 + 新增参考手册）；
   - 设计决策：`site/content/zh/design/`（ADR-001 DRBD 数据面 / ADR-002 Harbor 拓扑 / ADR-003 Pigsty 委托）；
   - 工作记忆：`AGENTS.md` 索引层 + `docs/sessions/` 编年体；
4. SDD 执行层：`docs/specs/`（SPEC/DESIGN/ADR 模板 + active 队列）。

## 取舍与判断

- **主题选型 oink**：单一 hugo.yaml、无 npm 工具链、内置 llms.txt 与多版本——
  「最小化摩擦」符合基础设施项目的维护成本预期；GitHub Pages workflow 开箱即用。
- **站点放 `site/` 子目录**而非仓库根：避免与 Ansible 工程文件混杂，workflow 以
  `working-directory: site` 适配。
- **中文为默认语言**：项目读者以中文运维团队为主；en 索引留待后续。
- **骨架角色（13 个）不做一次性补全**：SDD 要求小步可验收，首个 SPEC 定为 harbor 角色。

## 结果

- 文档站构建通过并发布至 GitHub Pages（项目 Pages 工作流）；
- 工程文档全套：docs(11) + blog(2) + design(3 ADR) + contribute(2)；
- SDD 资产：AGENTS.md + specs 模板 ×3 + SESSION-LOG 规范。

## 遗留与下一步

- [ ] harbor 角色 SPEC（active/0001-harbor-role/）——按 ADR-002 展开；
- [ ] 英文版章节索引（低优先级）；
- [ ] `15.verify` 稳态门禁 348 格的具体检查项落地（SPEC 待写）。
