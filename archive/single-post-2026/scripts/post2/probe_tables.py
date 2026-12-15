import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=494721&preview=true'
JS='''()=>{const card=document.querySelector('figure.vnx-table--card');
const tb=card.getBoundingClientRect();
const fixed=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return (s.position==='sticky'||s.position==='fixed')&&e.offsetParent!==null||s.position==='fixed'}).map(e=>{const b=e.getBoundingClientRect(),s=getComputedStyle(e);return {c:(e.id?'#'+e.id+' ':'')+String(e.className).slice(0,60),pos:s.position,top:s.top,bt:Math.round(b.top),bb:Math.round(b.bottom),h:Math.round(b.height),vis:s.visibility,disp:s.display}}).filter(x=>x.h>0&&x.bb>0&&x.bt<200);
const chain=[];let e=card;while(e&&e!==document.documentElement){const s=getComputedStyle(e);if(s.overflowX!=='visible'||s.overflowY!=='visible'||s.contain!=='none')chain.push({c:(e.id?'#'+e.id+' ':'')+String(e.className).slice(0,50),ox:s.overflowX,oy:s.overflowY,ct:s.contain});e=e.parentElement}
return {cardTop:tb.top+scrollY,cardH:tb.height,artW:document.querySelector('.sp26-article').getBoundingClientRect().width,fixed,chain}}'''
with sync_playwright() as p:
    br=p.chromium.launch(); out={}
    for vp,(w,h) in {'m390':(390,844),'d1440':(1440,900)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,URL)
        r=pg.evaluate(JS); pg.evaluate(f'window.scrollTo(0,{r["cardTop"]+150})'); settle(pg); pg.wait_for_timeout(400)
        out[vp]=pg.evaluate(JS)
        pg.context.close()
    br.close()
print(json.dumps(out,ensure_ascii=False,indent=1))
