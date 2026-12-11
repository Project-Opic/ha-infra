#!/usr/bin/env python3
"""在 GitHub Actions 上串行/低并发执行 8 个 OPIC 文档站的 17 项浏览器回归。"""
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SITES = [
    ('opic-3fs', 'OPIC 3FS', 'FoundationDB'),
    ('opic-ops', 'OPIC 技术底座', 'MCP'),
    ('opic-k8sboard', 'OPIC K8sBoard', 'Kuboard'),
    ('opic-bastion', 'OPIC Bastion', 'next-terminal'),
    ('opic-deploy', 'OPIC Deploy', 'Temporal'),
    ('opic-clc', 'OPIC CLC', 'Temporal'),
    ('opic-ign', 'OPIC IGN', 'NATS'),
]
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/docs-site-reports'
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def run_one(item):
    slug, name, kw = item
    dst = os.path.join(OUT, slug)
    log = os.path.join(OUT, f'{slug}.log')
    if slug == 'ha-infra':
        cmd = ['python3', '-u', os.path.join(HERE, 'site_e2e_test.py'),
               f'https://project-opic.github.io/{slug}/', dst]
    else:
        cmd = ['python3', '-u', os.path.join(HERE, 'generic_site_test.py'),
               f'https://project-opic.github.io/{slug}/', dst, name, kw]
    with open(log, 'w') as f:
        rc = subprocess.call(cmd, stdout=f, stderr=subprocess.STDOUT, timeout=600)
    summary = ''
    rep = os.path.join(dst, 'report.md')
    if os.path.exists(rep):
        for line in open(rep, encoding='utf-8'):
            if '用例总数' in line:
                summary = line.strip()
                break
    print(f'[{slug}] rc={rc} {summary}', flush=True)
    return slug, rc, summary


def main():
    # ha-infra 专属用例 + 7 站通用用例，2 路并发
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(run_one, [('ha-infra', 'OPIC HA Infra', 'Patroni')] + SITES))
    failed = [r for r in results if r[1] != 0]
    print(f'MATRIX_DONE total={len(results)} failed={len(failed)}', flush=True)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
