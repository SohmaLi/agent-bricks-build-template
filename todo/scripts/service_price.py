#!/usr/bin/env python3
"""
service_price.py — Lấy dữ liệu bảng giá từ tool **Service Price Manager** (plugin vietnix-center) và kiểm template
Bricks dùng Query Loop + dynamic tag {vnx_sp_*} của tool. Quy trình: `todo/rules/pricing_flow.md`.

Tool lưu số liệu trong DB ({prefix}manager_price_service + _info); template KHÔNG ghi giá cứng mà lặp bằng query type
`vnxsp_{pkg|cycle|row}__{table_id}` và in giá bằng tag `{vnx_sp_sale}`, `{vnx_sp_link}`...

Lệnh (chạy từ thư mục todo/):
  python3 scripts/service_price.py list
  python3 scripts/service_price.py get maxspeed --out ../scratch/pricing/maxspeed.json
  python3 scripts/service_price.py get maxspeed --format md --out ../scratch/pricing/maxspeed.md
  ../.venv/bin/python scripts/service_price.py get server --via-admin --out ../scratch/pricing/server.json  # chưa có API key
  python3 scripts/service_price.py check bricks-json/sec-pricing.json --data ../scratch/pricing/maxspeed.json   # gate G1.5

API: GET {VNX_API_URL}/wp-json/vnx_api/service-price[/<id>] — header `api-key`, IP máy gọi phải nằm trong
"Allow IP" của plugin. Cấu hình trong .env (hoặc biến môi trường):
  VNX_API_URL   site có bật tool (mặc định = WP_URL)
  VNX_API_KEY   API key của plugin vietnix-center

`check` exit 1 khi có lỗi (tag sai tên, tag nằm ngoài vòng lặp nó cần, query type sai bảng, giá ghi cứng...).
"""
from __future__ import annotations

import argparse
import http.cookiejar
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.lib.bricks_mcp import _get_config  # noqa: E402

QUERY_RE = re.compile(r'^vnxsp_(pkg|cycle|row)__([a-z0-9-]+)$')
TAG_RE = re.compile(r'\{vnx_sp_([a-z_]+)((?::[^{}:]+)*)\}')

# Tag → vòng lặp cần có (copy TAG_HELP của tools/inc/vietnix-service-price/class-service-price-bricks.php, nhánh stag
# 2026-11-26). Khi có --data thì dùng `bricks.tags[].needs` từ API thay cho bảng này.
TAG_NEEDS: dict[str, list[str]] = {
    'table_name': [], 'name': ['pkg'], 'pid': ['pkg'], 'index': ['pkg'], 'popular': ['pkg'],
    'description': ['pkg'], 'specs_title': ['pkg'], 'note': ['pkg'],
    'cycle': ['cycle'], 'cycle_badge': ['cycle'], 'cycle_popular': ['cycle'], 'cycle_months': ['cycle'],
    'billingcycle': ['cycle'],
    'regular': ['pkg', 'cycle'], 'sale': ['pkg', 'cycle'], 'total': ['pkg', 'cycle'], 'discount': ['pkg', 'cycle'],
    'saving': ['pkg', 'cycle'], 'tag': ['pkg', 'cycle'], 'promo_text': ['pkg', 'cycle'], 'code': ['pkg', 'cycle'],
    'link': ['pkg', 'cycle'],
    'row': ['row'], 'row_desc': ['row'],
    'info': ['pkg', 'row'], 'info_extra': ['pkg', 'row'], 'info_icon': ['pkg', 'row'], 'info_icon_class': ['pkg', 'row'],
}
DIM_ARG = {'pkg': 'p', 'cycle': 'c', 'row': 'r'}


# --------------------------------------------------------------------------------------------- API

def _api_base() -> str:
    base = _get_config('VNX_API_URL') or _get_config('WP_URL')
    if not base:
        sys.exit('❌ Thiếu VNX_API_URL (hoặc WP_URL) trong .env')
    return base.rstrip('/')


def api_get(path: str) -> Any:
    key = _get_config('VNX_API_KEY')
    if not key:
        sys.exit('❌ Thiếu VNX_API_KEY trong .env — lấy ở WP Admin → Vietnix Center (Portal API), xem pricing_flow.md §2')
    url = f'{_api_base()}/wp-json/vnx_api/{path}'
    # Cookie jar: vietnix.vn/stag trả 307 + cookie `vfw` ở request đầu (cookie challenge).
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    req = urllib.request.Request(url, headers={'api-key': key, 'Accept': 'application/json',
                                               'User-Agent': 'Mozilla/5.0 (service-price-reader)'})
    try:
        with opener.open(req, timeout=30) as resp:
            body = json.loads(resp.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode('utf-8')).get('message', '')
        except Exception:
            msg = ''
        hint = {404: 'route chưa có → tool Service Pricing chưa deploy/bật trên site này, hoặc sai id bảng giá',
                403: 'IP máy này chưa nằm trong Allow IP của plugin',
                401: 'API key sai/thiếu'}.get(e.code, '')
        sys.exit(f'❌ {e.code} {url}: {msg}' + (f'\n   → {hint}' if hint else ''))
    if not body.get('success'):
        sys.exit(f"❌ {url}: {body.get('message')}")
    return body['data']


def admin_get(table_id: str) -> dict:
    """Đường dự phòng khi chưa có API key / IP whitelist: đọc qua admin-ajax của tool bằng phiên WP đã đăng nhập
    (lib/wp_login.py). Chỉ đọc: `vnx_service_price_tags` (query type + tag + giá trị mẫu) và `vnx_price_service_list`
    (gói/giá/thông số). Trả về JSON cùng shape chính như API `service-price/{id}` (đủ cho `table_md` và `check --data`)."""
    from playwright.sync_api import sync_playwright
    from scripts.lib.wp_login import new_wp_page, goto_settled, _wp_url

    base = _wp_url().rstrip('/')
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = new_wp_page(browser, 1280, 800)
        goto_settled(page, base + '/wp-admin/')
        links = page.eval_on_selector_all('#adminmenu a', 'els => els.map(e => e.getAttribute("href"))')
        data = None
        for href in [h for h in links if h and 'page=' in h and 'vietnix' in h.lower()]:
            goto_settled(page, href if href.startswith('http') else base + '/wp-admin/' + href)
            data = page.evaluate('() => window.vnxPriceServiceData || null')
            if data:
                break
        if not data:
            sys.exit('❌ Không thấy trang tool Service Pricing trong wp-admin (tool chưa bật / user không có quyền)')
        res = {}
        for action, extra in (('vnx_service_price_tags', {'id': table_id}), ('vnx_price_service_list', {})):
            raw = page.evaluate('''async ([a, n, extra]) => { const f = new FormData(); f.append('action', a); f.append('nonce', n);
                for (const k in extra) f.append(k, extra[k]);
                const r = await fetch(ajaxurl, {method: 'POST', body: f, credentials: 'same-origin'}); return await r.text(); }''',
                                [action, data['nonce'], extra])
            body = json.loads(raw)
            if not body.get('success'):
                sys.exit(f'❌ {action}: {body.get("data")}')
            res[action] = body['data']
        browser.close()

    labels = {c['key']: c['label'] for c in data.get('cycles') or []}
    money = lambda v: f'{int(float(v)):,}'.replace(',', '.') if v not in ('', None) else ''  # noqa: E731
    pkgs = [p for p in res['vnx_price_service_list']['packages'] if p.get('table_id') == table_id]
    if not pkgs:
        sys.exit(f'❌ Không có gói nào thuộc bảng `{table_id}`')
    cycles = [{'position': i + 1, 'id': c['billingcycle'], 'label': labels.get(c['billingcycle'], c['billingcycle']),
               'badge': c.get('cycle_badge', ''), 'popular': bool(c.get('popular_cycle'))} for i, c in enumerate(pkgs[0]['cycles'])]
    return {
        'id': table_id, 'name': pkgs[0].get('category', ''), 'source': f'admin-ajax ({base})',
        'cycles': cycles,
        'packages': [{
            'position': i + 1, 'id': f"p{p['pid']}", 'pid': p['pid'], 'name': p['name'], 'popular': bool(p.get('popular')),
            'description': p.get('description', ''), 'specsTitle': p.get('specs_title', ''), 'note': p.get('note', ''),
            'prices': [{'cycle': c['billingcycle'], 'regular': money(c.get('regular_price')), 'sale': money(c.get('price')),
                        'total': money(c.get('subtotal')), 'saving': '',
                        'tag': (p.get('promos', {}).get(c['billingcycle']) or {}).get('tag', ''),
                        'promoText': (p.get('promos', {}).get(c['billingcycle']) or {}).get('text', ''),
                        'code': (p.get('promos', {}).get(c['billingcycle']) or {}).get('code', ''),
                        'link': c.get('register_link', '')} for c in p['cycles']],
            'info': [{'text': s.get('content', ''), 'extra': s.get('extra', ''), 'icon': s.get('icon', '')} for s in p.get('specs', [])],
        } for i, p in enumerate(pkgs)],
        'bricks': res['vnx_service_price_tags'],
    }


# --------------------------------------------------------------------------------------------- markdown

def table_md(t: dict) -> str:
    cyc = {c['id']: c for c in t['cycles']}
    out = [f"### Bảng giá `{t['id']}` — {t['name']}",
           "- Chu kỳ: " + ', '.join(f"{c['position']}. {c['label']}" + (f" ({c['badge']})" if c['badge'] else '')
                                     + (' ⭐' if c['popular'] else '') + f" `{c['id']}`" for c in t['cycles']),
           f"- Gói đang hiện: {len(t['packages'])} (ẩn: {t.get('hidden_packages', 0)})"]
    for p in t['packages']:
        out.append(f"\n**{p['position']}. {p['name']}**" + (' ⭐ phổ biến' if p['popular'] else '') + f" — pid {p['pid']}")
        if p.get('description'):
            out.append(f"_{p['description']}_")
        out.append('| Chu kỳ | Giá gốc | Giá bán | Tạm tính | Tag | Mã giảm | Link |')
        out.append('|---|---|---|---|---|---|---|')
        for pr in p['prices']:
            code = f"{pr['promoText']} {pr['code']}".strip()
            out.append(f"| {cyc.get(pr['cycle'], {}).get('label', pr['cycle'])} | {pr['regular']} | {pr['sale']} | "
                       f"{pr['total']} | {pr['tag']} | {code} | {pr['link']} |")
        if p.get('info'):
            out.append('\nThông số: ' + '; '.join(
                f"[{i['icon'] or '-'}] {i['text']}" + (f" ({i['extra']})" if i['extra'] else '') for i in p['info'] if i['text']))
    b = t.get('bricks') or {}
    if b:
        out.append('\n**Query Loop**: ' + ', '.join(f"`{q['type']}` ({q['label']}, {q['count']})" for q in b.get('queries', [])))
        out.append('\n| Tag | Cần vòng lặp | Ví dụ |')
        out.append('|---|---|---|')
        for tg in b.get('tags', []):
            out.append(f"| `{tg['tag']}` | {', '.join(tg['needs']) or '-'} | {tg['example']} |")
    return '\n'.join(out) + '\n'


# --------------------------------------------------------------------------------------------- check

def _strings(obj: Any, path: str = ''):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _strings(v, f'{path}.{k}' if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _strings(v, f'{path}[{i}]')


def _load_elements(path: str) -> list[dict]:
    data = json.loads(Path(path).read_text(encoding='utf-8'))
    if isinstance(data, dict):
        data = data.get('content') or data.get('elements') or []
    return data


def _money_literals(table: dict) -> set[str]:
    vals = set()
    for p in table.get('packages', []):
        for pr in p['prices']:
            for k in ('regular', 'sale', 'total'):
                v = str(pr.get(k) or '').strip()
                if re.fullmatch(r'\d{1,3}(\.\d{3})+', v):  # chỉ số tiền đã format (490.000) — tránh khớp số nhỏ
                    vals.add(v)
    return vals


def check(template_path: str, data_path: Optional[str]) -> int:
    els = _load_elements(template_path)
    by_id = {e['id']: e for e in els}
    table = json.loads(Path(data_path).read_text(encoding='utf-8')) if data_path else None
    needs = dict(TAG_NEEDS)
    if table:
        for tg in (table.get('bricks') or {}).get('tags', []):
            m = re.fullmatch(r'\{vnx_sp_([a-z_]+)\}', tg['tag'])
            if m:
                needs[m.group(1)] = tg['needs']

    errors: list[str] = []
    warns: list[str] = []

    def loop_of(e: dict) -> Optional[tuple[str, str]]:
        s = e.get('settings') or {}
        ot = (s.get('query') or {}).get('objectType', '')
        m = QUERY_RE.match(ot or '')
        if not m:
            return None
        if not s.get('hasLoop'):
            errors.append(f"{e['id']} ({e.get('name')}): có query `{ot}` nhưng thiếu `hasLoop: true` → không lặp")
            return None
        return m.group(1), m.group(2)

    loops = {e['id']: lp for e in els if (lp := loop_of(e))}
    tables_used = {t for _, t in loops.values()}
    if table and tables_used - {table['id']}:
        errors.append(f"Query loop trỏ bảng {sorted(tables_used - {table['id']})} ≠ bảng của --data `{table['id']}`")
    if len(tables_used) > 1:
        warns.append(f'Template dùng nhiều bảng giá: {sorted(tables_used)}')

    def ancestors(e: dict):
        cur, seen = e, set()
        while cur and cur['id'] not in seen:
            seen.add(cur['id'])
            yield cur
            cur = by_id.get(cur.get('parent'))

    for e in els:
        chain = list(ancestors(e))
        ctx = [loops[a['id']] for a in chain if a['id'] in loops]  # trong → ngoài, gồm chính element
        kinds_seen: list[str] = [k for k, _ in ctx]
        # Dòng thông tin phải nằm trong vòng lặp Gói (mỗi gói có dòng riêng)
        if e['id'] in loops and loops[e['id']][0] == 'row' and 'pkg' not in kinds_seen[1:]:
            warns.append(f"{e['id']}: loop Dòng thông tin không nằm trong loop Gói → lặp dòng chung của bảng, "
                         "tag {vnx_sp_info*} sẽ rỗng nếu thiếu p=")
        for path, text in _strings(e.get('settings') or {}):
            for m in TAG_RE.finditer(text):
                key, raw_args = m.group(1), m.group(2)
                where = f"{e['id']} ({e.get('name')}) {path}: {m.group(0)}"
                if key not in needs:
                    errors.append(f'{where} — tag không tồn tại')
                    continue
                args = dict(a.split('=', 1) if '=' in a else (a, True) for a in raw_args.split(':') if a)
                if table and 't' in args and args['t'] != table['id']:
                    errors.append(f"{where} — t={args['t']} ≠ bảng `{table['id']}`")
                has_table = bool(ctx) or 't' in args
                if not has_table:
                    errors.append(f'{where} — không có vòng lặp {{vnx_sp}} bao quanh và không có t= → tag rỗng')
                    continue
                for dim in needs[key]:
                    if dim in kinds_seen or DIM_ARG[dim] in args:
                        continue
                    if dim == 'cycle':
                        warns.append(f'{where} — không có loop Chu kỳ / c= → luôn lấy CHU KỲ ĐẦU')
                    else:
                        errors.append(f"{where} — cần loop {dim} (hoặc tham số {DIM_ARG[dim]}=) → tag rỗng")

    # Giá ghi cứng: số tiền của bảng xuất hiện dưới dạng chữ thường (không qua tag)
    if table:
        lits = _money_literals(table)
        for e in els:
            for path, text in _strings(e.get('settings') or {}):
                plain = TAG_RE.sub('', text)
                hit = sorted(v for v in lits if re.search(rf'(?<![\d.]){re.escape(v)}(?![\d.])', plain))
                if hit:
                    errors.append(f"{e['id']} ({e.get('name')}) {path}: giá ghi cứng {hit} — dùng tag {{vnx_sp_*}}")

    # Nút đăng ký: giữ tracking conversion như widget cũ (khuyến nghị, không chặn)
    for e in els:
        s = e.get('settings') or {}
        link = json.dumps(s.get('link') or {}, ensure_ascii=False)
        if '{vnx_sp_link' in link:
            cls = s.get('_cssClasses', '')
            attrs = {a.get('name') for a in s.get('_attributes') or []}
            miss = [x for x in ('data-price', 'data-period', 'data-product-name') if x not in attrs]
            if 'vnx-btn-conversion' not in cls or miss:
                warns.append(f"{e['id']}: nút đăng ký thiếu tracking (class vnx-btn-conversion / {', '.join(miss) or '-'})")

    if not loops:
        errors.append('Không có Query Loop vnxsp_* nào — template chưa nối với tool Service Pricing')

    for w in warns:
        print(f'⚠️  {w}', file=sys.stderr)
    if errors:
        print(f'❌ CHECK FAIL ({len(errors)} lỗi) — {template_path}', file=sys.stderr)
        for x in errors:
            print(f'   - {x}', file=sys.stderr)
        return 1
    n_tags = sum(len(TAG_RE.findall(t)) for e in els for _, t in _strings(e.get('settings') or {}))
    print(f'✅ CHECK PASS — {len(loops)} loop, {n_tags} tag {{vnx_sp_*}}, bảng {sorted(tables_used)}', file=sys.stderr)
    return 0


# --------------------------------------------------------------------------------------------- main

def _write(text: str, out: Optional[str]):
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(text, encoding='utf-8')
        print(f'→ {out}', file=sys.stderr)
    else:
        print(text)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list', help='Liệt kê bảng giá (id, tên, số gói)')
    g = sub.add_parser('get', help='Lấy 1 bảng giá + bảng tra cứu Query Loop / tag')
    g.add_argument('id')
    g.add_argument('--format', choices=('json', 'md'), default='json')
    g.add_argument('--out')
    g.add_argument('--via-admin', action='store_true',
                   help='Đọc qua admin-ajax bằng phiên WP đăng nhập (khi chưa có API key/IP whitelist). Cần .venv có Playwright')
    c = sub.add_parser('check', help='Gate G1.5: kiểm JSON Bricks dùng loop/tag {vnx_sp_*} đúng')
    c.add_argument('template', help='File JSON Bricks của section')
    c.add_argument('--data', help='JSON bảng giá (output của `get`) — để kiểm id bảng, tag needs, giá ghi cứng')
    args = ap.parse_args()

    if args.cmd == 'list':
        items = api_get('service-price')['items']
        for it in items:
            print(f"{it['id']:<30} {it['packages']:>3} gói  {it['name']}")
        return 0 if items else 1
    if args.cmd == 'get':
        t = admin_get(args.id) if args.via_admin else api_get(f'service-price/{args.id}')
        _write(table_md(t) if args.format == 'md' else json.dumps(t, ensure_ascii=False, indent=2), args.out)
        return 0
    return check(args.template, args.data)


if __name__ == '__main__':
    sys.exit(main())
