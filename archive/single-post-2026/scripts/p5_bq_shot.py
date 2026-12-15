"""P5 — chèn TẠM (chỉ trong trình duyệt, không ghi DB) markup 5 biến thể basic_block lấy từ bài thật
vào bài test 494681 rồi chụp từng khối. Chạy từ todo/:  python ../scratch/sp2026/p5_bq_shot.py desktop,mobile <prefix>"""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
VPS = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}
vps = sys.argv[1].split(','); pre = sys.argv[2]
SRC = sys.argv[3] if len(sys.argv) > 3 else 'bq_variants.json'
d = json.load(open('../scratch/sp2026/p0/' + SRC))
html = ''.join(v for k, (u, v) in d.items() if 'basic_block' in k or SRC != 'bq_variants.json')
JS = r"""(h) => { const c=document.querySelector('.sp26-article #ftwp-postcontent')||document.querySelector('.sp26-article');
  const p=c.querySelector(':scope>p'); const t=document.createElement('div'); t.innerHTML=h;
  [...t.children].reverse().forEach(n=>p.after(n)); document.querySelectorAll('script').forEach(sc=>{ if(sc.textContent.includes('sp26-copy')) (0,eval)(sc.textContent); });
  return t.children.length; }"""
with sync_playwright() as p:
    br = p.chromium.launch()
    for vp in vps:
        pg = new_wp_page(br, *VPS[vp]); goto_settled(pg, f'{BASE}/?p=494681&preview=true')
        print(vp, 'inserted', pg.evaluate(JS, html)); settle(pg)
        for n, el in enumerate(pg.query_selector_all('.sp26-article :is(.basic_block,pre.wp-block-code,.vnx-table-coupon)')):
            cls = el.get_attribute('class').split()[-1] + f'-{n}'
            el.scroll_into_view_if_needed(); el.screenshot(path=f'../scratch/g3/p5/{pre}-{vp}-{cls}.png')
        pg.context.close()
    br.close()
