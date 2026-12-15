"""Kiểm 3 lỗi 2026-12-15: share dropdown bị TOC đè (390), chevron TOC (1440), khung bảng cuộn ngang (1440/390)."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL = 'https://stag.vietnix.dev/?p=492486'
OUT = '/private/tmp/claude-501/s/175116116447/scratchpad/fix3/'
TABLE_JS = '''() => { const f=document.querySelector('.sp26-article figure.vnx-table--scroll'); if(!f) return null;
  const cs=getComputedStyle(f), t=f.querySelector('table'), ts=getComputedStyle(t), r=f.getBoundingClientRect();
  return {figW:r.width, scrollW:f.scrollWidth, figBorder:cs.borderTopWidth+' '+cs.borderRightColor, figRadius:cs.borderRadius,
          tableBorder:ts.borderTopWidth, parentW:f.parentElement.getBoundingClientRect().width, top:r.top+scrollY}; }'''
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    # desktop
    pg = new_wp_page(br, 1440, 900); goto_settled(pg, URL)
    res['chev'] = pg.evaluate('''() => [...document.querySelectorAll('.sp26-toc__list .toc-list-item')].filter(li=>li.querySelector(':scope>.toc-list')).map(li=>{
        const a=li.querySelector(':scope>.toc-link'); const s=getComputedStyle(a,'::after'); return [s.backgroundImage.slice(-50), s.width, s.transform]; })''')
    res['imgs'] = pg.evaluate('''() => [...document.querySelectorAll('img[src$=".svg"]')].map(i=>[i.src.split('/').pop().slice(0,8), i.naturalWidth, i.complete]).filter(x=>!x[1])''')
    aside = pg.query_selector('.sp26-toc'); aside and aside.screenshot(path=OUT+'toc-1440.png')
    res['table1440'] = pg.evaluate(TABLE_JS)
    pg.evaluate("document.querySelector('.sp26-article figure.vnx-table--scroll').scrollIntoView({block:'center'})"); settle(pg)
    pg.query_selector('.sp26-article figure.vnx-table--scroll').screenshot(path=OUT+'table-1440.png')
    pg.context.close()
    # mobile
    pg = new_wp_page(br, 390, 844); goto_settled(pg, URL)
    pg.click('.sp26-share__toggle'); settle(pg)
    res['share390'] = pg.evaluate('''() => [...document.querySelectorAll('.sp26-share__list a')].map(a=>{const r=a.getBoundingClientRect();
        const e=document.elementFromPoint(r.left+r.width/2, r.top+r.height/2); return [a.className, Math.round(r.top), !!(e && a.contains(e)), e && (e.className||e.tagName).toString().slice(0,40)]; })''')
    pg.screenshot(path=OUT+'share-390.png', clip={'x':0,'y':0,'width':390,'height':620})
    res['table390'] = pg.evaluate(TABLE_JS)
    pg.evaluate("document.querySelector('.sp26-article figure.vnx-table--scroll').scrollIntoView({block:'center'})"); settle(pg)
    pg.query_selector('.sp26-article figure.vnx-table--scroll').screenshot(path=OUT+'table-390.png')
    pg.context.close(); br.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
