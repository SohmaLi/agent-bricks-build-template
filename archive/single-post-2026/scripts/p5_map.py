"""P5 — bản đồ khối top-level trong .sp26-article (tag/class/box) + chụp mẫu đầu tiên mỗi loại. Chạy từ todo/.
python ../scratch/sp2026/p5_map.py [desktop,mobile] [prefix]"""
import sys, json, re
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
VPS = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}
want = (sys.argv[1] if len(sys.argv) > 1 else 'desktop,mobile').split(',')
pre = sys.argv[2] if len(sys.argv) > 2 else 'cur'
url = f'{BASE}/?p=494681&preview=true'
G = '../scratch/g3/p5/'
import os; os.makedirs(G, exist_ok=True)
M = r"""() => { const root=document.querySelector('.sp26-article #ftwp-postcontent')||document.querySelector('.sp26-article');
 const out=[]; let i=0;
 for (const e of root.children){ const b=e.getBoundingClientRect();
   const key=e.tagName.toLowerCase()+'.'+[...e.classList].filter(c=>!/^wp-image|^wp-container|is-layout|^b-|brxe-[a-z0-9]{6}$/.test(c)).slice(0,3).join('.');
   e.setAttribute('data-p5', i);
   out.push({i:i++, key, y:Math.round(b.y+scrollY), h:Math.round(b.height), w:Math.round(b.width), mt:getComputedStyle(e).marginTop, mb:getComputedStyle(e).marginBottom, txt:(e.innerText||'').slice(0,40).replace(/\n/g,' ')}); }
 return {rootW:Math.round(root.getBoundingClientRect().width), sw:document.documentElement.scrollWidth, vw:innerWidth, blocks:out}; }"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k in want:
        w, h = VPS[k]
        pg = new_wp_page(br, w, h); goto_settled(pg, url)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important} #brx-header,.sp26-layout__aside,.sp26-progress{visibility:hidden!important}')
        d = pg.evaluate(M); res[k] = d
        seen = set()
        for b in d['blocks']:
            if b['key'] in seen or b['h'] == 0: continue
            seen.add(b['key'])
            loc = pg.locator(f'[data-p5="{b["i"]}"]')
            loc.scroll_into_view_if_needed(); settle(pg)
            name = re.sub(r'[^a-z0-9]+', '-', b['key'])[:50]
            loc.screenshot(path=G + f'{pre}-{k}-{b["i"]:03d}-{name}.png')
        pg.context.close()
    br.close()
json.dump(res, open('../scratch/sp2026/p5_map.json', 'w'), ensure_ascii=False, indent=1)
for k, d in res.items():
    print(k, 'rootW', d['rootW'], 'sw', d['sw'], d['vw'])
    for b in d['blocks']: print(f" {b['i']:3d} y{b['y']:6d} h{b['h']:5d} w{b['w']} mt{b['mt']} mb{b['mb']} {b['key'][:60]} | {b['txt']}")
