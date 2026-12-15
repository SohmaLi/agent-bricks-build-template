import sys; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
X='#brxe-aoadtf .sp26-article figure.vnx-table--scroll'
with sync_playwright() as p:
    br=p.chromium.launch()
    for name, extra, sl in [('s0','',0),('nosticky',X+' tr>:first-child{position:static!important}',400),('nolayer',X+'{will-change:auto} '+X+' tr>:first-child{will-change:transform}',400)]:
        pg=new_wp_page(br,390,844); goto_settled(pg,URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}'+extra)
        pg.evaluate(f'''()=>{{const f=document.querySelector('figure.vnx-table--scroll');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170);f.scrollLeft={sl}}}''')
        settle(pg); pg.wait_for_timeout(500)
        pg.screenshot(path=f'../scratch/sp2026/post2/tbl-m390-scroll-{name}.png', clip={'x':0,'y':160,'width':390,'height':260})
        pg.context.close()
    br.close()
