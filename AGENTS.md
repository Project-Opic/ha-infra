# AGENTS.md — ha-infra 工作记忆索引（Agent 开工先读本文件）

> 本文件是工作记忆的**索引层**（第二层）。原始记录见 `docs/sessions/`（编年体，只增不改）。
> 维护规则见站点 [工作记忆规范](https://project-opic.github.io/ha-infra/zh/contribute/session-log/)。

## 项目一句话

Ansible 化（kubeasz 风格）的 OPIC 高可用基础设施：DRBD/NFS 数据面 + Harbor ×3 +
Patroni/PG18 + Redis Sentinel + Kafka KRaft + MinIO + Traefik + 应用面五件 + 监控/证书/门禁。

## 必读顺序（新会话开工前）

1. 本文件（索引）
2. 相关 ADR：`site/content/zh/design/adr-00*/`（架构取舍与已否决方案）
3. 相关 SPEC/DESIGN：`docs/specs/`（进行中的需求与设计）
4. 手册：`site/content/zh/docs/`（架构、快速开始、参考手册）

## 当前状态（2026-12-10 更新）

- ✅ 完整角色：`pre-check` / `drbd` / `keepalived` / `ganesha`
- ⚠ 骨架角色：harbor、redis-ha、kafka、minio、apps(casdoor/zitadel/gitea/temporal/nats)、
  vibe、traefik、monitoring、security、verify
- 🔗 委托 Pigsty：etcd、pg-ha（ADR-003）
- 📚 文档站已上线（oink 主题，GitHub Pages），SDD 流程生效（见 `docs/specs/README.md`）
- ✅ 浏览器回归 17/17 通过（含卡片点击与全站链接巡检）：`docs/test-reports/2026-12-11-site/report.md`

## 关键取舍速查

| 主题 | 结论 | 出处 |
|---|---|---|
| 镜像数据面 | DRBD 主备 + Ganesha 单活 + VIP（非共享存储/分布式 FS） | ADR-001 |
| Harbor | external PG/Redis + 共享 NFS + DNS 轮询入口 | ADR-002 |
| PG/etcd | 委托 Pigsty，不自研 | ADR-003 |
| 凭据 | 全部 Vault/环境变量注入，禁明文入 git | docs/05-certificates |
| 开发模式 | 文档驱动（SDD），先 SPEC/DESIGN 后代码 | docs/specs/ |

## 已否决方案（勿重复提议）

- Ceph/GlusterFS 做镜像数据面（复杂度过高，ADR-001）
- Harbor 自带数据库容器（HA 仍依赖外置，ADR-002）
- 自研 Patroni role（重复造轮子，ADR-003）
- 全量 `all.yml` 一键直推（停写窗需人工确认，README 明示不推荐）

## 下一步方向（按优先级）

1. `harbor` 角色补全（ADR-002 已定设计，SPEC 见 docs/specs/ 首个条目）
2. `redis-ha` 角色（Sentinel ×3，复用 12-09 事故中的修复经验）
3. `verify` 稳态门禁 348 格落地

## 会话索引

| 日期 | 主题 | 记录 |
|---|---|---|
| 2026-12-10 | 仓库独立 + 文档站上线 + SDD 流程建立 | `docs/sessions/2026-12-10-sdd-bootstrap.md` |
| 2026-12-10 | 文档站排障（baseURL 双路径/内容目录/首页数据）+ 浏览器回归 14/14 全绿 | `docs/sessions/2026-12-10-site-fix.md` |
| 2026-12-11 | 栏目卡片链接 404 排查与修复（OINK v1.7.0 尾斜杠根路径） | `docs/sessions/2026-12-11-card-links-fix.md` |
