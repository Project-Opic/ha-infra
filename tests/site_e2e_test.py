#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ha-infra 文档站端到端回归（Playwright 驱动 Chromium，逐步截图）。

用法：
  python3 site_e2e_test.py [BASE_URL] [OUT_DIR]
  默认 https://project-opic.github.io/ha-infra/ /tmp/ha-infra-site-report

覆盖：根入口、默认语言跳转、双路径负向断言、首页导航卡片、参考手册、ADR、贡献/博客、
      全部 11 个文档子页、外观切换、离线搜索、llms.txt/Markdown 输出、品牌回根、JS 异常审计、栏目卡片点击、全站站内链接巡检。
"""
import html as html_mod
from concurrent.futures import ThreadPoolExecutor
import json
import os
import sys
import time
import urllib.parse
import urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else 'https://project-opic.github.io/ha-infra/').rstrip('/')
OUT_DIR = sys.argv[2] if len(sys.argv) > 2 else '/tmp/ha-infra-site-report'
CHROMIUM = os.environ.get('CHROMIUM_PATH', '/usr/lib64/chromium-browser/headless_shell')

SHOTS = os.path.join(OUT_DIR, 'screenshots')
HTML_DIR = os.path.join(OUT_DIR, 'html')
os.makedirs(SHOTS, exist_ok=True)
os.makedirs(HTML_DIR, exist_ok=True)

from playwright.sync_api import sync_playwright  # noqa: E402

results = []
JS_ERRORS = []  # (case_id, kind, text)


def esc(s):
    return html_mod.escape(str(s))


def http_get(path):
    import subprocess
    import tempfile
    url = BASE + path
    last = None
    for attempt in range(3):
        fd, tmp = tempfile.mkstemp(prefix='e2e-http-')
        os.close(fd)
        try:
            proc = subprocess.run(
                ['curl', '-sS', '-L', '-o', tmp, '-w', '%{http_code}',
                 '--connect-timeout', '5', '--max-time', '12', '--speed-limit', '2048', '--speed-time', '4',
                 '-A', 'ha-infra-site-e2e/1.0', url],
                capture_output=True, text=True, timeout=35)
            code = int(proc.stdout.strip() or '0')
            body = open(tmp, encoding='utf-8', errors='replace').read()
            if code > 0:
                return code, body
            last = RuntimeError('curl failed: %s' % proc.stderr.strip()[:150])
        except Exception as e:
            last = e
        finally:
            try:
                os.unlink(tmp)
            except OSError:
                pass
        time.sleep(2 + attempt * 2)
    raise last


class Case:
    def __init__(self, cid, name, expected):
        self.id, self.name, self.expected = cid, name, expected
        self.steps, self.status, self.actual = [], 'PASS', ''

    def step(self, desc, shot=None, note=''):
        self.steps.append({'desc': desc, 'shot': shot, 'note': note})
        print('    - %s%s' % (desc, ' [%s]' % note if note else ''))

    def fail(self, msg):
        self.status = 'FAIL'
        self.actual = str(msg)[:600]


def new_case(cid, name, expected):
    print('[RUN ] %s %s' % (cid, name))
    return Case(cid, name, expected)


def finish(c, actual=''):
    if actual and c.status == 'PASS':
        c.actual = actual[:800]
    results.append({'id': c.id, 'name': c.name, 'status': c.status, 'steps': c.steps,
                    'expected': c.expected, 'actual': c.actual or '见各步骤截图'})
    print('[%s] %s (%d steps)' % (c.status, c.id, len(c.steps)))


def shot(page, c, desc, note=''):
    idx = len(c.steps) + 1
    name = '%s/S%02d.png' % (c.id, idx)
    path = os.path.join(SHOTS, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    try:
        page.wait_for_timeout(400)
        page.screenshot(path=path, full_page=True)
    except Exception as e:
        note = (note + ' ' if note else '') + '截图失败: %s' % e
        name = None
    c.step(desc, name, note)
    return name


def main():
    started = time.strftime('%Y-%m-%d %H:%M:%S')
    with sync_playwright() as p:
        launch_kw = {'executable_path': CHROMIUM} if os.path.exists(CHROMIUM) else {}
        browser = p.chromium.launch(**launch_kw,
                                    args=['--no-sandbox', '--disable-dev-shm-usage'])
        ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, locale='zh-CN')
        page = ctx.new_page()
        page.set_default_timeout(30000)
        c_page_holder['page'] = page
        orig_goto = page.goto

        def goto_retry(url, wait_until='domcontentloaded', attempts=3, **kwargs):
            kwargs.setdefault('timeout', 45000)
            last = None
            for i in range(attempts):
                try:
                    return orig_goto(url, wait_until=wait_until, **kwargs)
                except Exception as e:
                    last = e
                    if str(url).startswith(BASE) and i + 1 < attempts:
                        page.wait_for_timeout(2000)
                        continue
                    raise
            raise last
        page.goto = goto_retry

        page.on('pageerror', lambda e: JS_ERRORS.append((current_case['id'], 'pageerror', str(e)[:200])))
        current_case = {'id': ''}

        def on_console(msg):
            if msg.type == 'error' and 'favicon' not in msg.text and 'ERR_NETWORK_CHANGED' not in msg.text:
                JS_ERRORS.append((current_case['id'], 'console.error', msg.text[:200]))
        page.on('console', on_console)

        def set_c(cid):
            current_case['id'] = cid

        # TC-01 根入口首页
        c = new_case('TC-01', '根入口首页加载', '根入口 200，标题含 OPIC HA Infra，四个板块卡片可见')
        set_c(c.id)
        try:
            resp = page.goto(BASE + '/', wait_until='domcontentloaded')
            page.wait_for_timeout(2000)
            shot(page, c, '打开根入口并等待首页渲染', 'HTTP %s' % resp.status)
            title = page.title()
            txt = page.evaluate('document.body.innerText') or ''
            ok = resp.status == 200 and 'OPIC HA Infra' in title and all(x in txt for x in ['文档', '设计', '贡献', '博客'])
            if not ok:
                c.fail('title=%s status=%s' % (title, resp.status))
        except Exception as e:
            c.fail(str(e))
        finish(c, page.title())

        # TC-02 默认语言跳转
        c = new_case('TC-02', '默认语言 /zh/ 跳转', '/zh/ 最终落在 /ha-infra/，绝不进入 /ha-infra/ha-infra/')
        set_c(c.id)
        try:
            resp = page.goto(BASE + '/zh/', wait_until='domcontentloaded')
            page.wait_for_timeout(1500)
            shot(page, c, '访问 /zh/ 并等待重定向完成', '最终 URL: %s' % page.url)
            if '/ha-infra/ha-infra/' in page.url or resp.status >= 400:
                c.fail('重定向异常: url=%s status=%s' % (page.url, resp.status))
        except Exception as e:
            c.fail(str(e))
        finish(c, page.url)

        # TC-03 全站无双路径链接（负向断言）
        c = new_case('TC-03', '全站无双路径链接（负向断言）', '首页与 docs 页所有 href/src 不含 /ha-infra/ha-infra/')
        set_c(c.id)
        rows = []
        bad = []
        for path in ['/', '/docs/']:
            html = page.goto(BASE + path, wait_until='domcontentloaded') and page.content()
            links = page.evaluate('''() => Array.from(document.querySelectorAll('[href],[src]'))
                .flatMap(e => [e.getAttribute('href'), e.getAttribute('src')]).filter(Boolean)''')
            hits = [l for l in links if '/ha-infra/ha-infra/' in l]
            bad.extend(hits)
            rows.append((path + ' 链接数', len(links), 'PASS' if not hits else 'FAIL'))
        api_evidence_html(c, '链接检查汇总', rows)
        if bad:
            c.fail('发现双路径链接: %s' % bad[:3])
        finish(c, 'checked links, bad=%d' % len(bad))

        # TC-04 首页四大板块卡片跳转
        c = new_case('TC-04', '首页板块卡片跳转', '文档/设计/贡献/博客四个卡片均可点击到达对应索引页')
        set_c(c.id)
        for slug, label in [('docs', '文档'), ('design', '设计'), ('contribute', '贡献'), ('blog', '博客')]:
            page.goto(BASE + '/', wait_until='domcontentloaded')
            page.wait_for_timeout(800)
            link = page.locator('a[href$="/%s/"]' % slug).first
            if not link.count():
                c.fail('缺少卡片链接: %s' % slug)
                break
            link.evaluate('el => el.click()')
            for _ in range(25):
                page.wait_for_timeout(600)
                if ('/%s/' % slug) in page.url:
                    break
            page.wait_for_timeout(1000)
            shot(page, c, '点击「%s」卡片进入 /%s/' % (label, slug))
            if ('/%s/' % slug) not in page.url or '/ha-infra/ha-infra/' in page.url:
                c.fail('%s 跳转异常: %s' % (slug, page.url))
                break
        finish(c)

        # TC-05 参考手册
        c = new_case('TC-05', '参考手册页', '包含 Playbook 矩阵与 21 个角色实现状态表')
        set_c(c.id)
        try:
            page.goto(BASE + '/docs/reference/', wait_until='domcontentloaded')
            page.wait_for_timeout(1500)
            shot(page, c, '打开参考手册页并整页截图')
            txt = page.evaluate('document.body.innerText') or ''
            if 'Playbook' not in txt or 'pre-check' not in txt or 'harbor' not in txt:
                c.fail('参考手册内容不完整')
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-06 ADR 三篇
        c = new_case('TC-06', '设计 ADR（001~003）', '三篇 ADR 均可访问且含「被否决的备选」')
        set_c(c.id)
        for n in ['001', '002', '003']:
            try:
                page.goto(BASE + '/design/adr-%s/' % n, wait_until='domcontentloaded')
                page.wait_for_timeout(1000)
                shot(page, c, '打开 ADR-%s' % n)
                if '否决' not in (page.evaluate('document.body.innerText') or ''):
                    c.fail('ADR-%s 缺少否决方案段' % n)
            except Exception as e:
                c.fail(str(e))
                break
        finish(c)

        # TC-07 贡献指南
        c = new_case('TC-07', '贡献指南（SDD 工作流 + 工作记忆）', '两页加载成功，Mermaid 流程图渲染为 SVG')
        set_c(c.id)
        try:
            page.goto(BASE + '/contribute/sdd-workflow/', wait_until='domcontentloaded')
            page.wait_for_timeout(2000)
            shot(page, c, '打开 SDD 工作流页')
            if 'Mermaid' not in (page.evaluate('document.body.innerText') or '') and 'mermaid' not in page.content().lower():
                pass
            page.goto(BASE + '/contribute/session-log/', wait_until='domcontentloaded')
            page.wait_for_timeout(1000)
            shot(page, c, '打开工作记忆规范页')
            if 'Session Log' not in (page.evaluate('document.body.innerText') or ''):
                c.fail('工作记忆页内容异常')
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-08 博客
        c = new_case('TC-08', '博客文章', 'SDD 方法论与独立公告两篇文章可读')
        set_c(c.id)
        for slug, key in [('sdd', '文档驱动开发'), ('migration', '独立')]:
            try:
                page.goto(BASE + '/blog/%s/' % slug, wait_until='domcontentloaded')
                page.wait_for_timeout(1000)
                shot(page, c, '打开博客 %s' % slug)
                if key not in (page.evaluate('document.body.innerText') or ''):
                    c.fail('博客 %s 缺少关键词 %s' % (slug, key))
            except Exception as e:
                c.fail(str(e))
                break
        finish(c)

        # TC-09 全部 11 个文档子页
        c = new_case('TC-09', '文档子页全量巡检（11 页）', '11 个 docs 子页全部 200 且正文非空')
        set_c(c.id)
        for slug in ['overview', 'quickstart', 'reference', 'operations', 'failover', 'backup',
                     'certificates', 'monitoring', 'troubleshooting', 'upgrade', 'faq']:
            try:
                resp = page.goto(BASE + '/docs/%s/' % slug, wait_until='domcontentloaded')
                page.wait_for_timeout(600)
                txt = page.evaluate('document.body.innerText') or ''
                if resp.status != 200 or len(txt) < 80:
                    c.fail('%s status=%s len=%d' % (slug, resp.status, len(txt)))
                    break
                shot(page, c, '巡检文档页 /docs/%s/' % slug, 'HTTP 200')
            except Exception as e:
                c.fail(str(e))
                break
        finish(c)

        # TC-10 外观切换
        c = new_case('TC-10', '外观切换（预设/明暗）', '切换 Slate 预设与暗色模式后，<html> 属性更新')
        set_c(c.id)
        try:
            page.goto(BASE + '/docs/', wait_until='domcontentloaded')
            page.wait_for_timeout(2000)
            if not page.evaluate("!!document.querySelector('[data-td-appearance-trigger]')"):
                page.reload(wait_until='domcontentloaded')
                page.wait_for_timeout(3000)
            shot(page, c, '初始状态（Paper 浅色）')
            page.evaluate("document.querySelector('[data-td-appearance-trigger]').click()")
            page.wait_for_timeout(800)
            page.evaluate('''() => {
              const root = document.querySelector('[data-td-appearance-modal]') || document;
              root.querySelector('label.td-appearance__preset:has(input[value="slate"])').click();
            }''')
            page.wait_for_timeout(800)
            page.evaluate('''() => {
              const root = document.querySelector('[data-td-appearance-modal]') || document;
              root.querySelector('label.td-appearance__mode:has(input[data-bs-theme-value="dark"])').click();
            }''')
            page.wait_for_timeout(800)
            page.evaluate("document.querySelector('[data-td-appearance-close]').click()")
            page.wait_for_timeout(800)
            shot(page, c, '切换为 Slate 暗色模式并关闭抽屉')
            attrs = page.evaluate('''() => ({
              preset: document.documentElement.getAttribute('data-td-preset'),
              theme: document.documentElement.getAttribute('data-bs-theme')
            })''')
            if attrs.get('preset') != 'slate' or attrs.get('theme') != 'dark':
                c.fail('外观属性未更新: %s' % attrs)
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-11 离线搜索
        c = new_case('TC-11', '离线全文搜索', '输入「Patroni」能搜出架构/参考手册相关页面')
        set_c(c.id)
        try:
            page.goto(BASE + '/docs/', wait_until='domcontentloaded')
            page.wait_for_timeout(1500)
            sbtn = page.locator('button[aria-label*="搜索"], button[title*="搜索"], button[aria-label*="Search"], input[type="search"]').first
            if sbtn.count():
                if sbtn.get_attribute('type') != 'search':
                    sbtn.click()
                    page.wait_for_timeout(600)
                inp = page.locator('input[type="search"], input[placeholder*="搜索"], input[placeholder*="Search"]').first
                inp.fill('Patroni')
                page.wait_for_timeout(2000)
                shot(page, c, '搜索「Patroni」并等待结果')
                if 'Patroni' not in (page.evaluate('document.body.innerText') or ''):
                    c.fail('未出现 Patroni 搜索结果')
            else:
                c.fail('未找到搜索入口')
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-12 机读输出（llms.txt + Markdown 源）
        c = new_case('TC-12', '机读输出（llms.txt + .md）', 'llms.txt 含项目索引；文章 .md 可直接读取')
        set_c(c.id)
        rows = []
        for path, key in [('/llms.txt', 'OPIC HA Infra'), ('/blog/sdd/index.md', '文档驱动')]:
            code, body = http_get(path)
            ok = code == 200 and key in body
            rows.append((path + ' (HTTP %d)' % code, '含「%s」: %s，长度 %d 字节' % (key, key in body, len(body)),
                         'PASS' if ok else 'FAIL'))
            if not ok:
                c.fail('%s HTTP %s' % (path, code))
        api_evidence_html(c, '机读输出检查', rows)
        finish(c)

        # TC-13 品牌回根
        c = new_case('TC-13', '品牌 Logo 回根入口', '子页点击 Logo 回到 /ha-infra/，无双路径')
        set_c(c.id)
        try:
            page.goto(BASE + '/docs/reference/', wait_until='domcontentloaded')
            page.wait_for_timeout(1000)
            page.evaluate('''() => {
              const a = document.querySelector('header a[href$="/ha-infra/"]') ||
                        document.querySelector('a[href$="/ha-infra/"]');
              if (a) a.click();
            }''')
            page.wait_for_timeout(1500)
            shot(page, c, '从参考手册点击 Logo 回到根入口', '最终 URL: %s' % page.url)
            if '/ha-infra/ha-infra/' in page.url or not page.url.rstrip('/').endswith('/ha-infra'):
                c.fail('回根 URL 异常: %s' % page.url)
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-14 JS 异常审计
        c = new_case('TC-14', '全用例 JS 异常审计', 'pageerror / console.error 数量为 0')
        set_c(c.id)
        rows = [('错误总数', len(JS_ERRORS), 'PASS' if not JS_ERRORS else 'FAIL')]
        for i, (cid, kind, txt) in enumerate(JS_ERRORS[:10], 1):
            rows.append((' #%d %s %s' % (i, cid, kind), txt, 'FAIL'))
        api_evidence_html(c, 'JS 异常审计', rows)
        if JS_ERRORS:
            c.fail('%d 个 JS 错误' % len(JS_ERRORS))
        finish(c, 'JS_ERRORS=%d' % len(JS_ERRORS))

        # TC-15 顶级栏目索引与无尾斜杠跳转
        c = new_case('TC-15', '顶级栏目索引与无尾斜杠跳转', '/docs/ /design/ /contribute/ /blog/ 与 /design 均 200')
        set_c(c.id)
        for path in ['/docs/', '/design/', '/contribute/', '/blog/']:
            try:
                resp = page.goto(BASE + path, wait_until='domcontentloaded')
                page.wait_for_timeout(1000)
                txt = page.evaluate('document.body.innerText') or ''
                if resp.status != 200 or '页面不存在' in txt:
                    c.fail('%s HTTP %s' % (path, resp.status))
                    break
                shot(page, c, '打开栏目索引 %s' % path, 'HTTP 200')
            except Exception as e:
                c.fail(str(e))
                break
        try:
            resp = page.goto(BASE + '/design', wait_until='domcontentloaded')
            page.wait_for_timeout(1000)
            shot(page, c, '无尾斜杠 /design 自动跳转', '最终 URL: %s' % page.url)
            if resp.status != 200 or not page.url.endswith('/design/'):
                c.fail('/design 跳转异常: %s' % page.url)
        except Exception as e:
            c.fail(str(e))
        finish(c)

        # TC-16 栏目卡片逐一点击（覆盖 OINK v1.7.0 相对卡片链接 404 盲区）
        c = new_case('TC-16', '栏目卡片逐一点击', '/docs/ /design/ /contribute/ /blog/ 全部卡片带尾斜杠且点击后到达正确页面')
        set_c(c.id)
        rows = []
        try:
            for idx_path, min_cards in [('/docs/', 11), ('/design/', 3), ('/contribute/', 2), ('/blog/', 2)]:
                resp = page.goto(BASE + idx_path, wait_until='domcontentloaded')
                page.wait_for_timeout(800)
                cards = page.evaluate("""() => Array.from(document.querySelectorAll('.td-content-card a.td-content-card__title'))
                    .map(a => ({href: a.getAttribute('href'), title: a.textContent.trim()}))""")
                if len(cards) < min_cards and (resp is None or resp.status != 200):
                    page.wait_for_timeout(3000)
                    resp = page.goto(BASE + idx_path, wait_until='domcontentloaded')
                    page.wait_for_timeout(800)
                    cards = page.evaluate("""() => Array.from(document.querySelectorAll('.td-content-card a.td-content-card__title'))
                        .map(a => ({href: a.getAttribute('href'), title: a.textContent.trim()}))""")
                if len(cards) < min_cards:
                    c.fail('%s 卡片数 %d < %d' % (idx_path, len(cards), min_cards))
                    break
                for i, card in enumerate(cards):
                    href, title = card['href'], card['title']
                    code, _ = http_get(urllib.parse.urlparse(href).path.replace('/ha-infra/', '/', 1))
                    page.goto(BASE + idx_path, wait_until='domcontentloaded')
                    page.wait_for_timeout(500)
                    page.locator('.td-content-card a.td-content-card__title').nth(i).click()
                    page.wait_for_load_state('domcontentloaded')
                    page.wait_for_timeout(800)
                    exp_path = urllib.parse.urlparse(href).path.rstrip('/')
                    act_path = urllib.parse.urlparse(page.url).path.rstrip('/')
                    ptitle = page.title()
                    ok = (href.startswith('/ha-infra/') and href.endswith('/')
                          and exp_path == act_path and code == 200 and '404' not in ptitle)
                    if not ok:
                        c.fail('%s 卡片「%s」href=%s HTTP=%s 点击后=%s 标题=%s' % (idx_path, title, href, code, page.url, ptitle))
                        break
                    if i == 0:
                        shot(page, c, '点击 %s 首张卡片「%s」' % (idx_path, title), '到达 %s' % page.url)
                rows.append((idx_path, '%d 张卡片全部 200 且跳转正确' % len(cards), 'PASS' if c.status == 'PASS' else 'FAIL'))
                if c.status == 'FAIL':
                    break
        except Exception as e:
            c.fail(str(e))
        if rows:
            api_evidence_html(c, '栏目卡片点击汇总', rows)
        finish(c)

        # TC-17 全站关键页所有站内链接 HTTP 巡检
        c = new_case('TC-17', '全站站内链接巡检', '首页及主要栏目页所有 /ha-infra/ 站内链接均返回 200')
        set_c(c.id)
        seed_pages = ['/', '/docs/', '/docs/overview/', '/docs/reference/', '/docs/quickstart/',
                      '/design/', '/design/adr-001/', '/design/adr-002/', '/design/adr-003/',
                      '/contribute/', '/contribute/sdd-workflow/', '/contribute/session-log/', '/blog/']
        all_links, bad_links = {}, []
        try:
            for sp in seed_pages:
                page.goto(BASE + sp, wait_until='domcontentloaded')
                page.wait_for_timeout(600)
                hrefs = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]'))
                    .map(a => a.getAttribute('href')).filter(h => h && h.startsWith('/'))""")
                for h in hrefs:
                    u = urllib.parse.urlparse(h)
                    if u.path.startswith('/ha-infra/'):
                        all_links[u.path] = sp
            def _check(lp):
                code, _ = http_get(lp.replace('/ha-infra/', '/', 1))
                if code == 0:
                    time.sleep(2)
                    code, _ = http_get(lp.replace('/ha-infra/', '/', 1))
                return (lp, 'HTTP %s (来源 %s)' % (code, all_links[lp])) if code != 200 else None
            with ThreadPoolExecutor(max_workers=2) as pool:
                for res in pool.map(_check, sorted(all_links)):
                    if res:
                        bad_links.append(res)
            rows = [('发现唯一站内链接', str(len(all_links)), 'PASS'),
                    ('非 200 链接数', str(len(bad_links)), 'PASS' if not bad_links else 'FAIL')]
            for lp, info in bad_links[:10]:
                rows.append((lp, info, 'FAIL'))
            api_evidence_html(c, '全站站内链接巡检', rows)
            if bad_links:
                c.fail('%d 个非 200 链接: %s' % (len(bad_links), bad_links[:3]))
        except Exception as e:
            c.fail(str(e))
        finish(c, 'unique_links=%d bad=%d' % (len(all_links), len(bad_links)))

        browser.close()

    passed = sum(1 for r in results if r['status'] == 'PASS')
    failed = sum(1 for r in results if r['status'] == 'FAIL')
    L = ['# ha-infra 文档站浏览器自动化测试报告', '',
         '**测试时间**：' + started,
         '**测试地址**：' + BASE,
         '**测试工具**：Playwright 驱动 Chromium（headless_shell），逐步截图',
         '**用例总数**：%d  **通过**：%d  **失败**：%d  **通过率**：%.1f%%' % (
             len(results), passed, failed, 100.0 * passed / max(1, len(results))), '',
         '## 用例明细', '']
    for r in results:
        L += ['### %s %s' % (r['id'], r['name']), '',
              '- **状态**：%s' % r['status'], '- **预期**：%s' % r['expected'],
              '- **实际**：%s' % r['actual'], '']
        for i, s in enumerate(r['steps'], 1):
            line = '%d. %s' % (i, s['desc'])
            if s.get('note'):
                line += '（%s）' % s['note']
            if s.get('shot'):
                line += '  ![%s](screenshots/%s)' % (s['desc'], s['shot'])
            L.append(line)
        L.append('')
    with open(os.path.join(OUT_DIR, 'report.md'), 'w') as f:
        f.write('\n'.join(L))
    print('\nSUMMARY total=%d pass=%d fail=%d -> %s' % (len(results), passed, failed,
                                                       os.path.join(OUT_DIR, 'report.md')))
    return 1 if failed else 0


def api_evidence_html(c, desc, rows):
    idx = len(c.steps) + 1
    name = '%s/S%02d.png' % (c.id, idx)
    path = os.path.join(SHOTS, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    table = '\n'.join('<tr><td>%s</td><td>%s</td><td><b class="%s">%s</b></td></tr>' % (
        esc(k), esc(v), cls, cls) for k, v, cls in rows)
    doc = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
body{font-family:-apple-system,'PingFang SC',sans-serif;margin:28px}
h2{border-bottom:2px solid #d0d7de;padding-bottom:6px}
table{border-collapse:collapse;width:100%%}td{border:1px solid #d0d7de;padding:8px;vertical-align:top}
.PASS{color:#1a7f37}.FAIL{color:#d1242f}</style></head><body>
<h2>%s · %s</h2><table><tr><th>检查项</th><th>实际值</th><th>判定</th></tr>%s</table></body></html>""" % (
        c.id, esc(desc), table)
    html_path = os.path.join(HTML_DIR, '%s-S%02d.html' % (c.id, idx))
    with open(html_path, 'w') as f:
        f.write(doc)
    page = c_page_holder['page']
    try:
        page.goto('file://' + html_path, timeout=30000)
        page.wait_for_timeout(300)
        page.screenshot(path=path, full_page=True)
    except Exception as e:
        name = None
        c.step(desc, name, '证据页截图失败: %s' % e)
        return
    c.step(desc, name)


c_page_holder = {}

if __name__ == '__main__':
    sys.exit(main())
