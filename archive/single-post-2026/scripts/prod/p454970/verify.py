"""Kiểm tra bài 454970 (preview) trên PROD — 1440 / 390. Chỉ đọc."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
U = 'https://vietnix.vn/?p=454970&preview=true'; O = '../scratch/sp2026/prod/p454970/'
JS = """() => { const q=s=>document.querySelectorAll(s);
 return {shell:!!document.querySelector('.sp26-page__wrap'), h1:q('h1').length, toc:q('.sp26-toc a, [class*=toc] a').length,
  cats:q('.vnx_list_category .class-exl').length, reviewers:q('.vnx_information').length,
  tables:q('.sp26-article table').length, promo:q('#brxe-qcroot, [id^=brxe-qcroot]').length,
  gb:[...q('[class*=gutenb], [data-gb-block], .gb-block')].length,
  gbRoots:['qcroot','ctroot','ccroot'].map(i=>q('[id*='+i+']').length),
  popups:[...q('.brx-popup')].map(p=>p.dataset.popupId),
  faq:q('.rank-math-list-item, .rank-math-faq-item').length, code:q('pre.wp-block-code').length,
  embeds:q('iframe[src*=youtube], .wp-block-embed').length,
  broken:[...q('img')].filter(i=>i.complete&&i.naturalWidth===0&&i.offsetParent&&!/gravatar/.test(i.src)).map(i=>i.src.slice(-50)),
  sw:document.documentElement.scrollWidth, vw:innerWidth}; }"""
errs = []
with sync_playwright() as p:
    br = p.chromium.launch()
    for vp, (w, h) in {'d1440': (1440, 900), 'm390': (390, 844)}.items():
        pg = new_wp_page(br, w, h); pg.on('pageerror', lambda e: errs.append(str(e)[:150]))
        goto_settled(pg, U); print(vp, json.dumps(pg.evaluate(JS), ensure_ascii=False))
        pg.screenshot(path=f'{O}{vp}-full.png', full_page=True); pg.context.close()
    br.close()
print('pageerrors', errs[:8])
