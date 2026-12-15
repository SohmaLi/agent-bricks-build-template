"""Chụp 1 vùng (selector) trên post test ở 3 viewport + đo bbox/computed style.
python ../scratch/sp2026/shot_sec.py <label> <selector> [measure_js]"""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
label, sel = sys.argv[1], sys.argv[2]
mjs = sys.argv[3] if len(sys.argv) > 3 else None
import os
url = os.environ.get('SHOT_URL') or f'{BASE}/?p=494681&preview=true'
WRAP = {'desktop': 1152, 'tablet': 720, 'mobile': 343}
VP = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}
out = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k, (w, h) in VP.items():
        pg = new_wp_page(br, w, h)
        goto_settled(pg, url)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        if os.environ.get('SHOT_URL'):
            pg.add_style_tag(content=sel + '{max-width:%dpx;margin-left:auto!important;margin-right:auto!important}' % WRAP[k])
        settle(pg)
        el = pg.locator(sel).first
        el.screenshot(path=f'../scratch/g3/{label}-{k}.png')
        if mjs:
            out[k] = pg.evaluate(mjs)
        pg.context.close()
    br.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
