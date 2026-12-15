import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,390,844); goto_settled(pg,URL)
    pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
    pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170);f.scrollLeft=400}''')
    settle(pg); pg.wait_for_timeout(300)
    print(pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');const th=f.querySelectorAll('thead th');const y=th[0].getBoundingClientRect().top+20;
    const e=document.elementFromPoint(190,y);return {y, at:e.tagName+' '+e.innerText.slice(0,20), bg:getComputedStyle(e).backgroundColor, ths:[...th].slice(0,4).map(t=>[t.innerText,Math.round(t.getBoundingClientRect().left),Math.round(t.getBoundingClientRect().width),getComputedStyle(t).backgroundColor])}}'''))
    pg.screenshot(path='../scratch/sp2026/post2/tbl-m390-scroll-stuck.png', clip={'x':0,'y':0,'width':390,'height':700})
    pg.context.close(); br.close()
