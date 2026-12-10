---
title: 参考手册
linkTitle: 参考
weight: 3
description: Playbook 矩阵、21 个角色的实现状态、group_vars 变量与 hosts 清单说明。
---

## Playbook 矩阵

| Playbook | 角色 | 对应 runbook | 说明 |
|---|---|---|---|
| 00.pre-check | pre-check | H0 | OS/NTP/磁盘/端口/防火墙 只读核查 |
| 01.drbd | drbd | P2a | DRBD 9.2.20 内核模块编译 + nfsdata 资源 |
| 02.ganesha | ganesha | P1/P2a | NFS-Ganesha 15.7 源码编译 + systemd |
| 03.keepalived | keepalived | P2a/P2b | NFS VIP + chk-drbd track_script |
| 04.harbor-deploy | harbor | P4/P5 | Harbor ×3 external_database/redis |
| 05.etcd | (pigsty) | P3a | etcd ×3（Pigsty etcd role） |
| 06.pg-ha | (pigsty) | P3c | Patroni + PG18 ×3（Pigsty deploy.yml） |
| 07.redis-ha | redis-ha | P3b | Redis 7 + Sentinel ×3 |
| 08.kafka | kafka | 阶段2-C | Kafka KRaft ×3 SCRAM |
| 09.minio | minio | 阶段2-E | MinIO 6盘 EC:3 ×3 |
| 10.apps | casdoor/zitadel/gitea/temporal/nats | 阶段3 | 应用面 5 件 |
| 11.vibe | vibe | 阶段2-D | VIBE code-server |
| 12.traefik | traefik | P6 | 入口层 Traefik ×3 |
| 13.monitoring | monitoring | §35 | Grafana + VL + Alertmanager |
| 14.security | security | §四 | cfssl PKI + SCRAM |
| 15.verify | verify | H10 | 稳态总门禁 348 格 |
| all | — | — | 全量串行（停写窗需人工确认，不推荐） |

## 角色实现状态

> 状态口径：`完整` = defaults+tasks+templates 齐备且经过实机验证；`骨架` = 目录与入口具备，内容待按 SDD 流程补全。

| 角色 | 状态 | 备注 |
|---|---|---|
| pre-check | ✅ 完整 | 只读核查 |
| drbd | ✅ 完整 | nfsdata.res.j2 |
| keepalived | ✅ 完整 | conf + chk + notify ×2 |
| ganesha | ✅ 完整 | ganesha.conf.j2 |
| harbor | ⚠ 骨架 | 待按 ADR-002 补全 |
| pg-ha | ⚠ 骨架 | 委托 Pigsty（ADR-003） |
| redis-ha | ⚠ 骨架 | 待填 |
| etcd | ⚠ 骨架 | 委托 Pigsty |
| kafka | ⚠ 骨架 | 待填 |
| minio | ⚠ 骨架 | 待填 |
| casdoor / zitadel / gitea / temporal / nats | ⚠ 骨架 | 待填 |
| vibe / traefik / monitoring / security | ⚠ 骨架 | 待填 |
| verify | ⚠ 占位 | 稳态总门禁 |

## 变量与清单

- 全部默认变量集中在 `group_vars/all.yml`（约 100 行），按「组件 → 版本 → 端口 → 路径 → 凭据引用」分节；
- 主机清单以 `hosts.example` 为模板，按 `[admin]`（管控面）/ `[infra]`（数据面）分组标注；
- 凭据不落库：全部经 Ansible Vault 或环境变量注入，禁止明文入 git（见 [证书管理](../certificates/)）。

## 相关阅读

- [架构总览](../overview/) —— 这些组件如何拼成一个集群
- [贡献指南](/zh/contribute/sdd-workflow/) —— 如何按 SDD 流程把 ⚠ 骨架角色补成 ✅ 完整
