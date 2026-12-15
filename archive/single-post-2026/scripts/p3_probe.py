import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
url = f'{BASE}/?p=494681&preview=true'
G = '../scratch/g3/'
M = """() => { const q=s=>document.querySelector(s); const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)]};
 return {toc:r(q('.sp26-toc')), head:r(q('.sp26-toc__head')), body:r(q('.sp26-toc__body')), links:document.querySelectorAll('.sp26-toc .toc-link').length,
  active:(q('.sp26-toc .is-active-link')||{}).textContent, next:r(q('.sp26-next')), nextTxt:q('.sp26-next')?q('.sp26-next').innerText.slice(0,200):null,
  aside:r(q('.sp26-layout__aside')), side:r(q('.sp26-side')), sw:document.documentElement.scrollWidth, vw:innerWidth,
  offset:(q('.sp26-toc .brxe-post-toc')||{dataset:{}}).dataset.headingsOffset, scrollY:Math.round(scrollY)} }"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k, (w, h) in {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}.items():
        pg = new_wp_page(br, w, h)
        goto_settled(pg, url)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        d = {'load': pg.evaluate(M)}
        if k == 'desktop':
            pg.evaluate("window.scrollTo(0, 2500)"); settle(pg); pg.wait_for_timeout(400)
            d['scrolled'] = pg.evaluate(M)
            pg.screenshot(path=G + 'sidebar-desktop-scrolled.png')
            # click 4th TOC link
            pg.locator('.sp26-toc .toc-link').nth(3).click(); pg.wait_for_timeout(900)
            d['afterClick'] = pg.evaluate("""() => { const a=document.querySelectorAll('.sp26-toc .toc-link')[3]; const h=document.getElementById(a.getAttribute('href').slice(1)); return {href:a.getAttribute('href'), headTop:Math.round(h.getBoundingClientRect().top), active:(document.querySelector('.sp26-toc .is-active-link')||{}).textContent} }""")
            pg.evaluate("window.scrollTo(0, document.querySelector('.sp26-next').getBoundingClientRect().top + scrollY - 300)"); settle(pg); pg.wait_for_timeout(300)
            d['atCard'] = pg.evaluate(M)
            pg.screenshot(path=G + 'sidebar-desktop-card.png')
        else:
            pg.evaluate("window.scrollTo(0, 1500)"); settle(pg); pg.wait_for_timeout(300)
            d['scrolled'] = pg.evaluate(M)
            pg.screenshot(path=G + f'sidebar-{k}-sticky.png')
            pg.click('.sp26-toc__head'); pg.wait_for_timeout(400)
            d['opened'] = pg.evaluate(M)
            pg.screenshot(path=G + f'sidebar-{k}-open.png')
            pg.locator('.sp26-toc .toc-link').nth(2).click(); pg.wait_for_timeout(900)
            d['afterClick'] = pg.evaluate("""() => { const a=document.querySelectorAll('.sp26-toc .toc-link')[2]; const h=document.getElementById(a.getAttribute('href').slice(1)); return {headTop:Math.round(h.getBoundingClientRect().top), tocBottom:Math.round(document.querySelector('.sp26-toc').getBoundingClientRect().bottom), open:document.querySelector('.sp26-toc').classList.contains('is-open')} }""")
        res[k] = d
        pg.context.close()
    br.close()
print(json.dumps(res, ensure_ascii=False, indent=1))
