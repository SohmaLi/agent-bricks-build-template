"""Hậu kiểm PROD: render template shell (preview bài 133933) + 2 popup + 3 GB, desktop 1440 / mobile 390. Chỉ đọc."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
M = json.load(open('plans/template_mapping.json')); B = 'https://vietnix.vn'
O = '../scratch/sp2026/prod/shots/'
JS = """() => { const q=s=>document.querySelectorAll(s);
  const imgs=[...q('img')].filter(i=>i.complete && i.naturalWidth===0 && i.offsetParent).map(i=>(i.currentSrc||i.src).slice(-60));
  return {h1:q('h1').length, h1t:(q('h1')[0]||{}).textContent?.trim().slice(0,60),
    tpl:[...q('[data-template-id], .brxe-template')].length,
    toc:q('.sp26-toc a, [class*=toc] a').length, cats:q('.vnx_list_category .class-exl').length,
    reviewers:q('.vnx_information').length, related:q('.sidebar-related-post').length,
    brokenImgs:imgs, sw:document.documentElement.scrollWidth, vw:innerWidth,
    invalidSig:document.body.innerHTML.includes('Invalid signature') || document.body.innerHTML.includes('signature')&&document.body.innerText.includes('signature')}; }"""
errs = []
with sync_playwright() as p:
    br = p.chromium.launch()
    for vp, (w, h) in {'d1440': (1440, 900), 'm390': (390, 844)}.items():
        pg = new_wp_page(br, w, h); pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
        for key in ('shell', 'popup-rate', 'popup-thanks', 'gb-promo', 'gb-cta', 'gb-contact'):
            tid = M[key]['template_id']
            goto_settled(pg, f'{B}/?post_type=bricks_template&p={tid}')
            if key == 'shell': print(vp, key, json.dumps(pg.evaluate(JS), ensure_ascii=False))
            else: print(vp, key, 'sw/vw', pg.evaluate('()=>[document.documentElement.scrollWidth, innerWidth, document.querySelectorAll("[id^=brxe-]").length]'))
            pg.screenshot(path=f'{O}{vp}-{key}.png', full_page=True)
        pg.context.close()
    br.close()
print('pageerrors', errs[:8])
