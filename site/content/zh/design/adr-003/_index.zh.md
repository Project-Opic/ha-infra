---
title: ADR-003：etcd 与 PostgreSQL 委托 Pigsty 而非自研 Ansible
linkTitle: ADR-003
weight: 3
description: 数据库与 DCS 层复用 Pigsty 成熟方案，Ansible 只做编排入口。
---

- 状态：已接受（2026-12）
- 决策者：OPIC 平台组
- 相关角色：`etcd` / `pg-ha`

## 上下文

PG18 + Patroni + etcd 的 HA 组合配置面极大（证书、Raft 参数、failover 钩子、
pgBackRest、PgBouncer、HAProxy……）。自研 Ansible 角色工期以周计，且可靠性未经生产打磨。

## 决策

- etcd ×3 与 Patroni + PG18 ×3 **直接采用 Pigsty 的成熟 role**；
- ha-infra 的 `05.etcd.yml` / `06.pg-ha.yml` 仅作为**编排入口**（变量注入 + 调用 Pigsty）；
- 备份使用 pgBackRest，仓库节点 141。

## 后果

- ✅ 站在 Pigsty 的生产验证之上，配置面收敛到 group_vars；
- ✅ 升级路径跟随 Pigsty 社区；
- ⚠ Pigsty 版本升级需回归验证（见 [升级指南](/zh/docs/upgrade/)）；
- ⚠ 对 PG 参数的定制需走 Pigsty 变量层，禁止直接改模板（否则升级冲突）。

## 被否决的备选

| 方案 | 否决理由 |
|---|---|
| 自研 Patroni role | 重复造轮子，HA 边界场景（脑裂、延迟降级）风险自担 |
| 云厂商 RDS 等价物 | 本项目为离线/私有云环境，无托管服务可用 |
