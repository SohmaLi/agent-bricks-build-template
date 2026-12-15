import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
J = """() => { const out=[]; document.querySelectorAll('#brx-header, #brx-header > *, header, .sp26-progress, .sp26-toc').forEach(e=>{const b=e.getBoundingClientRect(); const cs=getComputedStyle(e); out.push([e.tagName+'#'+e.id+'.'+[...e.classList].slice(0,3).join('.'), Math.round(b.top), Math.round(b.height), cs.position, cs.top, cs.visibility, cs.transform.slice(0,30)])}); return out }"""
with sync_playwright() as p:
    br = p.chromium.launch()
    for w,h in ((1440,900),(375,812)):
        pg = new_wp_page(br, w, h); goto_settled(pg, f'{BASE}/?p=494681&preview=true')
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        for y in (0, 1500, 3000, 2600):
            pg.mouse.wheel(0, y - pg.evaluate('scrollY')); pg.wait_for_timeout(700)
            print(w, y, json.dumps(pg.evaluate(J), ensure_ascii=False))
        pg.context.close()
    br.close()
