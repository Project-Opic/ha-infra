---
title: ha-infra 独立成仓，文档站同步上线
linkTitle: 独立公告
date: 2026-12-10
description: ha-infra 从 opic-deploy 迁移至独立仓库，并采用 pgsty/oink 主题建立伴生文档站。
---

`ha-infra` 已自 [opic-deploy](https://github.com/Project-Opic/opic-deploy) 独立为仓库
[Project-Opic/ha-infra](https://github.com/Project-Opic/ha-infra)，以便独立演进。

## 迁移方式

- 采用 `git subtree split --prefix=ha-infra` 保留该目录的完整提交历史；
- 原 `opic-deploy` 中的 `ha-infra/` 目录仅保留 `MOVED.md` 指引，避免双源漂移；
- 历史找回：`git log --all -- ha-infra/`（在 opic-deploy 仓库中）。

## 文档站

本站基于 [pgsty/oink](https://github.com/pgsty/oink) Hugo 主题（Docsy 血统），代码与文档同源维护于 `site/` 目录：

- 每次推送 `main` 自动构建发布至 GitHub Pages；
- 文档三分类：**参考与交付**（docs/）、**设计决策**（design/ADR）、**工作记忆**（`AGENTS.md` + Session Log）；
- 全站提供 Markdown 纯文本与 `llms.txt`，人和 Agent 读同一份源。

## 下一步

按 [文档驱动开发](/zh/blog/sdd/) 的工程约定，把 13 个骨架角色逐个补全为实机验证过的实现——每一步都先有 spec 和设计文档，后有代码。优先级见 `docs/specs/README.md`。
