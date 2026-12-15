import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
O='../scratch/sp2026/post2/'
with sync_playwright() as p:
    br=p.chromium.launch()
    for pid in (494681, 494721):
        pg=new_wp_page(br,1440,1000)
        pg.goto(f'https://stag.vietnix.dev/wp-admin/post.php?post={pid}&action=edit', wait_until='domcontentloaded')
        try: pg.wait_for_selector('iframe[name=editor-canvas]', timeout=30000); fr=pg.frame(name='editor-canvas')
        except Exception: fr=pg.main_frame
        # đóng popup chào mừng nếu có
        for b in pg.locator('button[aria-label="Close"]').all()[:2]:
            try: b.click(timeout=1000)
            except Exception: pass
        fr.wait_for_selector('[data-type="default/gutenb-singlepost-2026-box-trich-dan"]', timeout=60000)
        pg.wait_for_timeout(6000)
        info=fr.evaluate('''()=>{const b=document.querySelector('[data-type="default/gutenb-singlepost-2026-box-trich-dan"]');b.scrollIntoView({block:'start'});
          const svg=b.querySelector('svg');const links=[...document.querySelectorAll('link[rel=stylesheet]')].map(l=>l.href.split('?')[0].split('/').slice(-3).join('/'));
          const styles=[...document.querySelectorAll('style')].map(s=>(s.id||'')+':'+s.textContent.length);
          return {h:b.getBoundingClientRect().height,svg:svg&&[svg.getBoundingClientRect().width,svg.getAttribute('class')],html:b.innerHTML.slice(0,1500),links,styles}}''')
        pg.wait_for_timeout(1500)
        pg.screenshot(path=f'{O}editor-{pid}.png')
        json.dump(info,open(f'{O}editor-{pid}.json','w'),ensure_ascii=False,indent=1)
        print(pid, info['h'], info['svg'], len(info['links']))
        pg.context.close()
    br.close()
