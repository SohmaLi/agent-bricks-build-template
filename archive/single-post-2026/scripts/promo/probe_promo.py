"""Đo GB promo trên bài 492486 ở 1440/768/390: computed style + bbox + ảnh từng hộp + TOC."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
OUT = sys.argv[1]
base = bm._get_config('WP_URL').rstrip('/')
VP = {'d1440': (1440, 900), 't768': (768, 1024), 'm390': (390, 844)}
JS = """() => {
  const cs=(e,ks)=>{if(!e)return null;const s=getComputedStyle(e),b=e.getBoundingClientRect();const o={w:Math.round(b.width*10)/10,h:Math.round(b.height*10)/10,x:Math.round(b.left)};ks.forEach(k=>o[k]=s[k]);return o};
  const roots=[...document.querySelectorAll('[class*="gbrx-qcroot"]')];
  return {n:roots.length, tocHasPromo:[...document.querySelectorAll('.sp26-toc a, [class*=toc] a')].some(a=>/Dịch vụ (VPS|Hosting|thuê)/.test(a.textContent)),
   boxes:roots.map(r=>{const q=s=>r.querySelector('[class*="gbrx-'+s+'"]');return {
    root:cs(r,['paddingTop','marginTop','marginBottom','fontFamily']),
    head:cs(q('qchead'),['gap','padding','borderRadius','backgroundColor']),
    icon:cs(q('qcicon'),['objectFit']), iconLoaded: q('qcicon') && (q('qcicon').tagName=='IMG'?q('qcicon').complete&&q('qcicon').naturalWidth>0:!!q('qcicon').querySelector('img')),
    title:cs(q('qctitl'),['fontSize','lineHeight','fontWeight','color','margin','tagName']), titleTag:q('qctitl')&&q('qctitl').tagName, titleText:q('qctitl')&&q('qctitl').textContent,
    body:cs(q('qcbody'),['gap','padding','borderTop','borderRadius','backgroundImage','alignItems','marginTop']),
    text:cs(q('qctext'),['fontSize','lineHeight','color']), p:cs(q('qctext')&&q('qctext').querySelector('p'),['margin','fontSize','lineHeight','color','fontWeight']),
    a:cs(q('qctext')&&q('qctext').querySelector('a'),['color','textDecorationLine','fontSize']),
    btn:cs(q('qcbtn1'),['padding','borderRadius','backgroundColor','color','fontSize','lineHeight','fontWeight','textDecorationLine']), btnHref:q('qcbtn1')&&q('qcbtn1').getAttribute('href'), btnText:q('qcbtn1')&&q('qcbtn1').textContent.trim()}})};
}"""
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for k, (w, h) in VP.items():
        pg = new_wp_page(b, w, h); goto_settled(pg, base + '/?p=492486')
        res[k] = pg.evaluate(JS)
        els = pg.query_selector_all('[class*="gbrx-qcroot"]')
        for i, e in enumerate(els[:4]):
            e.scroll_into_view_if_needed(); e.screenshot(path=f'{OUT}/{k}-promo{i}.png')
        pg.context.close()
    b.close()
json.dump(res, open(OUT + '/probe.json', 'w'), ensure_ascii=False, indent=1)
for k, v in res.items():
    print(k, 'n=', v['n'], 'tocHasPromo=', v['tocHasPromo'])
    print(' ', json.dumps(v['boxes'][2] if len(v['boxes']) > 2 else v['boxes'], ensure_ascii=False))
