---
title: 设计
linkTitle: 设计
weight: 20
description: 架构决策记录（ADR）：每个关键取舍的上下文、决策与后果。
---

架构决策记录（Architecture Decision Records）回答一个问题：**当时为什么这么做？**

ha-infra 的每个 ADR 包含：状态（提议/已接受/已废弃）、上下文、决策、后果、被否决的备选方案。
新增决策请复制 `docs/specs/templates/adr-template.md` 填写。

{{< cards >}}
{{< card link="/design/adr-001/" title="ADR-001">}}DRBD + NFS-Ganesha + Keepalived 作为镜像数据面{{< /card >}}
{{< card link="/design/adr-002/" title="ADR-002">}}Harbor 采用 external PG / Redis 三节点共享 NFS{{< /card >}}
{{< card link="/design/adr-003/" title="ADR-003">}}etcd 与 PostgreSQL 委托 Pigsty 而非自研 Ansible{{< /card >}}
{{< /cards >}}
