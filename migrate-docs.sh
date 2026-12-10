#!/usr/bin/env bash
# migrate-docs.sh — 把仓库 docs/*.md 迁移为 oink 文档站页面（front matter + 内部链接重写）
# 用法: bash migrate-docs.sh <repo_root> <site_content_zh_docs_dir>
set -euo pipefail
REPO="$1"; DOCS="$2"

python3 - "$REPO" "$DOCS" <<'PY'
import re, sys, pathlib

repo = pathlib.Path(sys.argv[1])
docs = pathlib.Path(sys.argv[2])

META = {  # file: (slug, weight, title, linkTitle, description)
  "00-architecture.md":   ("overview",       1, "架构总览",   "架构", "集群拓扑、节点角色、组件关系、数据流与已知限制"),
  "01-setup-guide.md":    ("quickstart",     2, "快速开始",   "开始", "环境要求与 P0→P8 分步安装（每步带门禁）"),
  "02-operations.md":     ("operations",     4, "运维手册",   "运维", "日常巡检、稳态门禁与各组件例行操作"),
  "03-failover.md":       ("failover",       5, "故障切换",   "切换", "NFS VIP、Patroni、Harbor、etcd、Kafka、Redis 故障切换"),
  "04-backup-restore.md": ("backup",         6, "备份恢复",   "备份", "pgBackRest、DRBD、配置备份与已验证场景"),
  "05-certificates.md":   ("certificates",   7, "证书管理",   "证书", "cfssl PKI、Harbor TLS、etcd 证书与 CA 确权规则"),
  "06-monitoring.md":     ("monitoring",     8, "监控指南",   "监控", "Grafana 面板、告警与稳态门禁 348 格"),
  "07-troubleshooting.md":("troubleshooting",9, "排障指南",   "排障", "S1~S10 十个场景、日志位置与排障纪律"),
  "08-upgrade.md":        ("upgrade",       10, "升级指南",   "升级", "Harbor、PG、DRBD、Docker、Pigsty 升级与回退"),
  "09-faq.md":            ("faq",           11, "FAQ",        "FAQ",  "常见问题"),
}
slug_by_file = {f: m[0] for f, m in META.items()}

def repl(m):
    text, target = m.group(1), m.group(2)
    base = target.split("/")[-1]
    if base in slug_by_file:
        depth = target.count("/") - (1 if target.startswith("./") else 0)
        prefix = "../" * (depth + (0 if target.startswith("docs/") else 1))
        return f"]({prefix}{slug_by_file[base]}/)"
    return m.group(0)

for fname, (slug, weight, title, link, desc) in sorted(META.items()):
    src = repo / "docs" / fname
    body = src.read_text()
    body = re.sub(r"^# [^\n]*\n", "", body, count=1)  # 去掉原 H1（front matter 取代）
    body = re.sub(r"\[([^\]]*)\]\(([^)]+)\)", repl, body)
    out = docs / slug
    out.mkdir(parents=True, exist_ok=True)
    fm = f"---\ntitle: {title}\nlinkTitle: {link}\nweight: {weight}\ndescription: {desc}\n---\n\n"
    (out / "_index.zh.md").write_text(fm + body.strip() + "\n")
    print("migrated:", fname, "->", slug)
PY
echo DONE
