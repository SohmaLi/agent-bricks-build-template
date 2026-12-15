import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=492486&preview=true'
SAMPLE='''(href)=>new Promise(res=>{const ys=[];const t0=performance.now();
  (function f(){ys.push(Math.round(scrollY));if(performance.now()-t0<1600)requestAnimationFrame(f);else{
   const el=document.getElementById(decodeURIComponent(href.slice(1)));
   res({n:ys.length,first:ys.slice(0,6),distinct:new Set(ys).size,end:ys[ys.length-1],headTop:Math.round(el.getBoundingClientRect().top),hash:location.hash,
        open:!!document.querySelector('.sp26-toc.is-open')})}})();})'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for vp,(w,h) in {'desktop':(1440,900),'mobile':(390,844)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,URL)
        links=pg.eval_on_selector_all('.sp26-toc a.toc-link.node-name--H2','ls=>ls.map(l=>l.getAttribute("href"))')
        for idx in (len(links)-1, 1):
            href=links[idx]
            if vp=='mobile':
                pg.click('.sp26-toc__head'); settle(pg)
            y0=pg.evaluate('scrollY')
            pg.click(f'.sp26-toc a.toc-link[href="{href}"]')
            r=pg.evaluate(SAMPLE, href); r['y0']=y0; r['href']=href[:30]
            print(vp, r)
        pg.context.close()
    br.close()
