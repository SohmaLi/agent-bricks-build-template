"""P5 — computed style của phần tử trong .sp26-article theo danh sách selector. Chạy từ todo/.
python ../scratch/sp2026/p5_cs.py desktop "sel1" "sel2" ..."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
VPS = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}
vp = sys.argv[1]; sels = sys.argv[2:]
P = ['fontFamily','fontSize','lineHeight','fontWeight','letterSpacing','color','textAlign','marginTop','marginBottom','paddingTop','paddingRight','paddingBottom','paddingLeft','borderTopWidth','borderTopColor','borderRadius','backgroundColor','display','width','height']
JS = r"""([sels,P]) => sels.map(s => { const e=document.querySelector('.sp26-article '+s); if(!e) return [s,null];
  const c=getComputedStyle(e), b=e.getBoundingClientRect(); const o={}; P.forEach(k=>o[k]=c[k]); o.box=[Math.round(b.x),Math.round(b.width),Math.round(b.height)]; return [s,o]; })"""
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, *VPS[vp]); goto_settled(pg, f'{BASE}/?p=494681&preview=true')
    for s, o in pg.evaluate(JS, [sels, P]):
        print('==', s); print('  ', json.dumps(o, ensure_ascii=False) if o else None)
    br.close()
