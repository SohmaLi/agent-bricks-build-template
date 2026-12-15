"""P5 — lấy markup các biến thể vnx-blockquote trên bài đã đăng (chỉ đọc). Chạy từ todo/."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
URLS = ['/hosting-vps-vietnix-chiu-duoc-bao-nhieu-nguoi-truy-cap-cung-luc/', '/so-sanh-vps-va-vietnix-enterprise-cloud/',
        '/tim-hieu-hai-dong-cpu-intel-va-amd/', '/fido2-la-gi/']
JS = r"""() => { const out={}; document.querySelectorAll('[class*="vnx-blockquote"],[class*="wp-block-vnx"]').forEach(e=>{
  const k=e.className.replace(/\s+/g,' ').trim(); if(out[k]) return; out[k]=e.outerHTML.slice(0,8000); }); return out; }"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, 1440, 900)
    for u in URLS:
        goto_settled(pg, BASE + u)
        for k, v in pg.evaluate(JS).items(): res.setdefault(k, (u, v))
    br.close()
json.dump(res, open('../scratch/sp2026/p0/bq_variants.json', 'w'), ensure_ascii=False, indent=1)
for k, (u, v) in res.items(): print('##', k, '<-', u); print(v[:600]); print()
