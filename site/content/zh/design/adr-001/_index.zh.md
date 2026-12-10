---
title: ADR-001：DRBD + NFS-Ganesha + Keepalived 作为镜像数据面
linkTitle: ADR-001
weight: 1
description: 镜像仓库数据面选型的取舍：主备 DRBD 而非共享存储或分布式文件系统。
---

- 状态：已接受（2026-12）
- 决策者：OPIC 平台组
- 相关角色：`drbd` / `ganesha` / `keepalived`

## 上下文

Harbor 三节点需要共享同一个 registry 数据目录（约数百 GB 镜像层）。
可选方案：共享存储（SAN/NAS 外挂）、分布式文件系统（Ceph/GlusterFS）、
块级主备复制（DRBD）+ 单活 NFS 输出。

## 决策

采用 **DRBD 9（主备）→ XFS → NFS-Ganesha 15.7 → Keepalived VIP** 链路：

- DRBD 在 133↔134 两台 NVMe 节点间做块级同步复制，资源名 `nfsdata`；
- Ganesha 仅 Primary 输出 `/srv/nfs/harbor`，keepalived `nopreempt` 控制切换（约 7s）；
- 三台 Harbor 以 NFSv4 挂载 VIP 路径，应用无感切换。

## 后果

- ✅ 不引入第三方存储集群，运维面最小；数据强一致（同步复制）。
- ⚠ 133+134 同时故障 = 镜像数据不可用（见 [已知限制](/zh/docs/overview/#已知限制)）；
- ⚠ Ganesha 单活，写入面只在 Primary；切换瞬间有秒级抖动。

## 被否决的备选

| 方案 | 否决理由 |
|---|---|
| Ceph/GlusterFS | 为三节点小集群引入整套分布式存储，复杂度过高（复杂度惩罚） |
| 单机 NFS + 定时 rsync | RPO 不为 0，registry 层一致性无保障 |
| 对象存储后端（Silo/MinIO driver） | Harbor 对 S3 后端支持良好，但当时需保留文件系统语义给 jobservice/chart 等附属数据 |
