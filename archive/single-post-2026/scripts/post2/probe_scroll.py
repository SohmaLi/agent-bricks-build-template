import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
JS='''()=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect(),s=getComputedStyle(e);return {cls:(e.id?'#'+e.id+' ':'')+String(e.className).slice(0,70),top:b.top,h:b.height,l:b.left,w:b.width,pos:s.position,stTop:s.top,bg:s.backgroundColor,pad:s.padding,bd:s.border,rad:s.borderRadius,sh:s.boxShadow,z:s.zIndex}};
const hd=document.querySelector('#brx-header'), hdIn=hd&&hd.firstElementChild;
const box=document.querySelector('.sp26-toc'); const head=document.querySelector('.sp26-toc__head');
const chain=[];let e=box;while(e&&e!==document.body){chain.push(r(e));e=e.parentElement}
return {sy:scrollY,header:r(hd),headerIn:r(hdIn),head:r(head),headTxt:head&&getComputedStyle(head.querySelector('h2,h3,h4,div,span')||head).fontSize,chain:chain.slice(0,6),prog:r(document.querySelector('.sp26-progress'))}}'''
with sync_playwright() as p:
    br=p.chromium.launch(); out={}
    for vp,(w,h) in {'m390':(390,844),'t768':(768,1024)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        for y in (0,3000):
            pg.evaluate(f'window.scrollTo(0,{y})'); settle(pg); pg.wait_for_timeout(300)
            out[f'{vp}@{y}']=pg.evaluate(JS)
            pg.screenshot(path=f'../scratch/sp2026/post2/scroll-{vp}-{y}.png', clip={'x':0,'y':0,'width':w,'height':220})
        pg.context.close()
    br.close()
json.dump(out,open('../scratch/sp2026/post2/probe_scroll.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1)[:9000])
