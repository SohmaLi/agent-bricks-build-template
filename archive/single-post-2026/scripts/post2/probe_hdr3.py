import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,390,844); goto_settled(pg,URL)
    print(json.dumps(pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');
    const c=f.querySelector('tbody tr:nth-child(2) td:nth-child(5)');const h=f.querySelector('thead th:nth-child(4)');
    const sheets=[...document.styleSheets].filter(s=>{try{return [...s.cssRules].some(r=>r.cssText.includes('vnx-table--scroll'))}catch(e){return false}}).map(s=>s.href||'inline');
    const rules=[];for(const s of document.styleSheets){try{for(const r of s.cssRules){const walk=(r)=>{if(r.cssRules&&!r.selectorText){[...r.cssRules].forEach(walk);return}if(r.cssText&&r.cssText.includes('vnx-table--scroll')&&r.cssText.includes('background'))rules.push(r.cssText.slice(0,220))};walk(r)}}catch(e){}}
    return {cellBg:getComputedStyle(c).backgroundColor,cellImg:getComputedStyle(c).backgroundImage,hBg:getComputedStyle(h).backgroundColor,hClip:getComputedStyle(h).backgroundClip,sheets,rules}}'''),ensure_ascii=False,indent=1))
    pg.context.close(); br.close()
