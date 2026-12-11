---
title: OPIC HA Infra
linkTitle: 首页
description: Ansible 化的高可用基础设施：DRBD/NFS、Harbor、PostgreSQL、Redis、Kafka、MinIO 与入口层，文档驱动开发。
---

OPIC HA Infra 把一套生产级高可用基础设施 **定义为代码**（Ansible，kubeasz 风格），覆盖：

| 层 | 组件 | HA 方式 |
|---|---|---|
| 镜像存储 | DRBD 9 + NFS-Ganesha 15 + Keepalived VIP | 主备（nopreempt） |
| 镜像仓库 | Harbor ×3（external PG / Redis） | 多节点共享 NFS 数据面 |
| 数据库 | Patroni + PostgreSQL 18 + etcd + PgBouncer | Raft leader 选举 |
| 缓存 | Redis 7 + Sentinel ×3 | 哨兵仲裁 |
| 消息 | Kafka KRaft ×3（SCRAM） | Raft |
| 对象存储 | MinIO EC:3（6 盘 ×3 节点） | 纠删码 |
| 入口 | Traefik ×3 | DNS 多 A 轮询 |
| 应用面 | Casdoor / ZITADEL / Gitea / Temporal / NATS | 双实例 + 外部 PG |

{{< cards >}}
{{< card link="/docs/" title="文档">}}架构、快速开始、参考手册、运维与排障{{< /card >}}
{{< card link="/design/" title="设计">}}架构决策记录（ADR）与设计取舍{{< /card >}}
{{< card link="/contribute/" title="贡献">}}文档驱动开发（SDD）工作流与工作记忆规范{{< /card >}}
{{< card link="/blog/" title="博客">}}迁移公告、方法论与工程动态{{< /card >}}
{{< /cards >}}

> **工程约定**：本项目采用 [文档驱动开发（SDD）](/blog/sdd/) —— 文档与代码同等地位，先写文档再写代码，交付物包含文档站本身。详见 [贡献指南](/contribute/sdd-workflow/)。
