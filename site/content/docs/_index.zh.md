---
title: 文档
linkTitle: 文档
weight: 10
description: 架构总览、快速开始、参考手册、运维手册与排障指南。
---

本章节是 ha-infra 的使用者文档：从架构到日常运维。

{{< cards >}}
{{< card link="/docs/overview/" title="架构总览">}}集群拓扑、节点角色、组件关系、数据流与已知限制{{< /card >}}
{{< card link="/docs/quickstart/" title="快速开始">}}环境要求与 P0→P8 分步安装（每步带门禁）{{< /card >}}
{{< card link="/docs/reference/" title="参考手册">}}Playbook 矩阵、21 个角色完整度、变量与主机清单{{< /card >}}
{{< card link="/docs/operations/" title="运维手册">}}日常巡检、稳态门禁与各组件例行操作{{< /card >}}
{{< card link="/docs/failover/" title="故障切换">}}NFS VIP / Patroni / Harbor / etcd / Kafka / Redis 切换{{< /card >}}
{{< card link="/docs/backup/" title="备份恢复">}}pgBackRest / DRBD / 配置备份与已验证场景{{< /card >}}
{{< card link="/docs/certificates/" title="证书管理">}}cfssl PKI、Harbor TLS、etcd 证书与 CA 确权规则{{< /card >}}
{{< card link="/docs/monitoring/" title="监控指南">}}Grafana 面板、告警与稳态门禁 348 格{{< /card >}}
{{< card link="/docs/troubleshooting/" title="排障指南">}}S1~S10 十个场景、日志位置与排障纪律{{< /card >}}
{{< card link="/docs/upgrade/" title="升级指南">}}Harbor / PG / DRBD / Docker / Pigsty 与回退{{< /card >}}
{{< card link="/docs/faq/" title="FAQ">}}常见问题{{< /card >}}
{{< /cards >}}
