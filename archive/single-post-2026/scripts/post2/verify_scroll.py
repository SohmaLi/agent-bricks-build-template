import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
J='''()=>{const a=document.querySelector('.sp26-layout__aside'),t=document.querySelector('.sp26-toc'),h=document.querySelector('.sp26-head');const R=e=>{const b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top*10)/10,Math.round(b.width),Math.round(b.height*10)/10]};
return {sy:scrollY,aside:R(a),stuck:a.classList.contains('is-stuck'),sh:getComputedStyle(a).boxShadow.slice(0,40),toc:R(t),headBottom:Math.round(h.getBoundingClientRect().bottom),ftwp:!!document.querySelector('#ftwp-trigger')&&getComputedStyle(document.querySelector('#ftwp-container')).display,sw:document.documentElement.scrollWidth,vw:innerWidth}}'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for pid in sys.argv[1:]:
      for vp,(w,h) in {'d1440':(1440,900),'t768':(768,1024),'m390':(390,844)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,f'https://stag.vietnix.dev/?p={pid}&preview=true')
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        for y in (0,3000):
            pg.evaluate(f'window.scrollTo(0,{y})'); settle(pg); pg.wait_for_timeout(250)
            print(pid,vp,y,pg.evaluate(J))
            if vp!='d1440': pg.screenshot(path=f'../scratch/sp2026/post2/scroll2-{pid}-{vp}-{y}.png', clip={'x':0,'y':0 if y else 330,'width':w,'height':200})
        if vp=='m390':
            pg.click('.sp26-toc__head'); settle(pg); pg.wait_for_timeout(350)
            pg.screenshot(path=f'../scratch/sp2026/post2/scroll2-{pid}-open.png', clip={'x':0,'y':0,'width':w,'height':520})
            pg.click('.sp26-toc .toc-link >> nth=3'); settle(pg); pg.wait_for_timeout(900)
            print(pid,'after link', pg.evaluate("()=>{const id=decodeURIComponent(location.hash.slice(1));const el=id&&document.getElementById(id);return [id, el&&Math.round(el.getBoundingClientRect().top), document.querySelector('.sp26-toc').classList.contains('is-open')]}"))
        pg.context.close()
    br.close()
