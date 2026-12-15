import sys; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
with sync_playwright() as p:
    br=p.chromium.launch()
    for vp,(w,h) in {'m390':(390,844),'d1440':(1440,900)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        # cuộn ngang TRƯỚC, rồi mới cuộn dọc tới bảng → vùng bảng được vẽ mới hoàn toàn
        pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');f.scrollLeft=400;f.style.outline='0 solid transparent'}''')
        pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170)}''')
        settle(pg); pg.wait_for_timeout(800)
        loc=pg.locator('figure.vnx-table--scroll')
        loc.screenshot(path=f'../scratch/sp2026/post2/tbl-{vp}-scroll-stuck.png')
        pg.context.close()
    br.close()
