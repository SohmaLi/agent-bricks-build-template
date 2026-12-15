"""Kiểm bài mới 494721 ở 3 viewport: template render đủ, H1, TOC, related, popup Đánh giá, lỗi JS, ảnh, localhost:3845, full-page shot."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
PID = sys.argv[1] if len(sys.argv) > 1 else '492486'
URL = f'{BASE}/?p={PID}&preview=true'
OUT = '../scratch/sp2026/post2/'
VP = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (390, 844)}
if len(sys.argv) > 2: VP = {k: VP[k] for k in sys.argv[2].split(',')}
JS = """() => { const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
 const art=q('.sp26-article');
 return {
  parts: Object.fromEntries(['.sp26-page','.sp26-head','.sp26-body','.sp26-side','.sp26-rel','.sp26-rate','.sp26-thx','.sp26-toc','.sp26-next','.sp26-article','.sp26-eval','.sp26-abox','.sp26-comments'].map(s=>[s,qa(s).length])),
  v4: !!q('#vnx_post_content'),
  h1: qa('h1').map(e=>e.textContent.trim().slice(0,60)),
  title: (q('.sp26-title')||{}).textContent?.trim().slice(0,60),
  breadcrumb: (q('.sp26-breadcrumb')||{}).textContent?.replace(/\\s+/g,' ').trim(),
  toc: qa('.sp26-toc__list a').map(a=>a.textContent.trim().slice(0,40)),
  related: qa('.sp26-rcard').length,
  imgs: qa('.sp26-article img').map(i=>[i.naturalWidth>0, i.currentSrc.split('/').pop().slice(0,40)]),
  blocks: { kp: qa('.sp26-article .gbrx-cdlsdz').length, kpMore: qa('.sp26-kp-more').length, tips: qa('.sp26-article .gbrx-ibntmx').length,
    snippet: qa('.sp26-article .wp-block-vnx-featured-snippet').length, compare: qa('.sp26-article [class*=compare]').length,
    table: qa('.sp26-article table').length, faq: qa('.sp26-article .rank-math-list-item, .sp26-article .rank-math-faq-item').length,
    embed: qa('.sp26-article iframe, .sp26-article .wp-block-embed').length, code: qa('.sp26-article pre').length, copy: qa('.sp26-copy').length,
    nvx: qa('.sp26-article [class*=blockquote], .sp26-article [class*=nvx]').length },
  emptyBlocks: qa('.sp26-article > *').filter(e=>e.offsetHeight===0 && !/^(SCRIPT|STYLE|BR)$/.test(e.tagName)).map(e=>e.tagName+'.'+e.className.slice(0,40)),
  localhost: document.documentElement.innerHTML.includes('localhost:3845'),
  sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
  height: document.documentElement.scrollHeight,
  sp26Top: [...new Set(qa('[class*=sp26-]').map(e=>[...e.classList].find(c=>c.startsWith('sp26-'))))].filter(c=>!c.includes('__')).slice(0,40),
  popups: qa('.brx-popup').map(p=>p.getAttribute('data-popup-id')+':'+p.className.slice(0,60)),
  brokenImgs: qa('.sp26-article img').filter(i=>!i.naturalWidth).map(i=>(i.getAttribute('src')||'')+'|'+(i.getAttribute('data-src')||'')+'|'+i.closest('[class]').className.slice(0,40)),
  failed: performance.getEntriesByType('resource').filter(r=>r.responseStatus>=400||r.transferSize===0&&r.decodedBodySize===0&&r.duration<1).map(r=>r.name.slice(0,90)).slice(0,10),
 }; }"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k, (w, h) in VP.items():
        pg = new_wp_page(br, w, h); errs = []
        pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)[:200]))
        pg.on('console', lambda m, errs=errs: m.type == 'error' and errs.append('console: ' + m.text[:120] + ' @ ' + str(m.location.get('url',''))[:90]))
        goto_settled(pg, URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        r = pg.evaluate(JS)
        # mở popup Đánh giá bằng cách bấm 1 mức
        it = pg.locator('.sp26-eval__item').first
        if it.count():
            it.scroll_into_view_if_needed(); it.click(); settle(pg)
            r['popupRateOpen'] = pg.evaluate("() => { const b=document.querySelector('.brxe-popup-492484'); return !!b && !b.classList.contains('hide') && getComputedStyle(b).display!=='none'; }")
            pg.keyboard.press('Escape'); settle(pg)
        r['errors'] = errs
        pg.screenshot(path=f'{OUT}full-{PID}-{k}.png', full_page=True)
        res[k] = r; pg.context.close()
    br.close()
json.dump(res, open(OUT + f'verify-{PID}.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
