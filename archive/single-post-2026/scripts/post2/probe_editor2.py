import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page
O='../scratch/sp2026/post2/'
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,1440,1000)
    bad=[]; cons=[]
    pg.on('response', lambda r: bad.append((r.status, r.url[:160])) if r.status>=400 else None)
    pg.on('console', lambda m: cons.append((m.type, m.text[:200])) if m.type in ('error','warning') else None)
    pg.goto('https://stag.vietnix.dev/wp-admin/post.php?post=494721&action=edit', wait_until='domcontentloaded')
    fr=pg.main_frame
    fr.wait_for_selector('[data-type^="default/gutenb"]', timeout=60000); pg.wait_for_timeout(8000)
    info=fr.evaluate('''()=>{
      const types={};document.querySelectorAll('[data-type^="default/gutenb"]').forEach(b=>{const t=b.dataset.type;if(types[t])return;
        const f=b.querySelector('[id^="b-"]');types[t]={h:Math.round(b.getBoundingClientRect().height),firstCls:f&&f.className,disp:f&&getComputedStyle(f).display,pad:f&&getComputedStyle(f).padding,bg:f&&getComputedStyle(f).backgroundColor}});
      const links=[...document.querySelectorAll('link[rel=stylesheet]')].map(l=>l.href);
      const st=[...document.querySelectorAll('style')].filter(s=>/gbrx|b-[a-z0-9]{6}_|brxe-/.test(s.textContent)).map(s=>(s.id||s.className||'?')+' '+s.textContent.length+' '+s.textContent.slice(0,160));
      return {types,links,st}}''')
    json.dump({'info':info,'bad':bad,'cons':cons},open(O+'editor2.json','w'),ensure_ascii=False,indent=1)
    br.close()
