import sys; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
with sync_playwright() as p:
    br=p.chromium.launch()
    for name, extra in [('wheel',''),('noclip','#brxe-aoadtf .sp26-article figure.vnx-table--scroll table{overflow:visible!important}')]:
        pg=new_wp_page(br,390,844); goto_settled(pg,URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}'+extra)
        pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170)}''')
        settle(pg); pg.mouse.move(250,400); pg.mouse.wheel(400,0); pg.wait_for_timeout(800)
        print(name, pg.evaluate("document.querySelector('figure.vnx-table--scroll').scrollLeft"))
        pg.screenshot(path=f'../scratch/sp2026/post2/tbl-m390-scroll-{name}.png', clip={'x':0,'y':120,'width':390,'height':330})
        pg.context.close()
    br.close()
