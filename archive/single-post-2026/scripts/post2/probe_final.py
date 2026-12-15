import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
with sync_playwright() as p:
    br=p.chromium.launch()
    for pid in (494721, 494681):
        pg=new_wp_page(br,390,844); goto_settled(pg,f'https://stag.vietnix.dev/?p={pid}&preview=true')
        print(pid, pg.evaluate('''()=>[...document.querySelectorAll('.sp26-article figure.wp-block-table')].map(f=>[f.className.replace('wp-block-table','').trim()||'default',getComputedStyle(f.querySelector('tbody tr')).display,getComputedStyle(f.querySelector('tbody td')).padding])'''))
        if pid==494721:
            pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
            pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--card');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-140)}'''); settle(pg)
            pg.locator('figure.vnx-table--card').screenshot(path='../scratch/sp2026/post2/tbl-m390-card.png')
        pg.context.close()
    br.close()
