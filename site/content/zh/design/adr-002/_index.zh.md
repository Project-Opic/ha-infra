---
title: ADR-002：Harbor 采用 external PG / Redis + 三节点共享 NFS
linkTitle: ADR-002
weight: 2
description: Harbor 高可用拓扑：外置数据库与缓存、共享数据面、DNS 轮询入口。
---

- 状态：已接受（2026-12）
- 决策者：OPIC 平台组
- 相关角色：`harbor`

## 上下文

Harbor 单点故障会导致全平台镜像拉取中断（2026-12-09 曾实测：
Harbor 502 直接阻塞 K8s 镜像分发）。需要三节点 HA。

## 决策

- **数据库外置**：Harbor 使用 external PostgreSQL（由 ADR-003 的 Patroni 集群提供），
  而非自带容器库；
- **缓存外置**：Redis 走 Sentinel 三节点（`opicRedis` 密码 + `mymaster` 主名）；
- **数据共享**：registry 数据目录走 ADR-001 的 NFS VIP（`/opt/opic/harbor/data`）；
- **入口**：Traefik 按 Host 路由 `registry.*` 到各节点 Harbor（18701），DNS 多 A 轮询。

## 后果

- ✅ Harbor 任一节点故障，客户端重试即切到健康节点；
- ✅ PG/Redis 自身有 HA，Harbor 本身近乎无状态；
- ⚠ DNS 轮询无健康剔除（入口 VIP .4 未实装，见已知限制）；故障节点需人工摘除或等客户端超时重试。

## 被否决的备选

| 方案 | 否决理由 |
|---|---|
| Harbor 自带 PG/SQLite 容器 | 自带 HA 方案（Helm + 外部依赖）本身也要求外置库，徒增一层 |
| 单 Harbor + 冷备 | RTO 小时级，不满足平台底座要求 |
