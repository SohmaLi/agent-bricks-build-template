import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
URL='https://stag.vietnix.dev/?p=492486&preview=true'
OUT='../scratch/sp2026/post2/'
MEAS='''(sel)=>{const f=document.querySelector(sel);const t=f.querySelector('table');const cs=e=>getComputedStyle(e);
const cell=(e)=>{if(!e)return null;const b=e.getBoundingClientRect(),s=cs(e);return {x:Math.round(b.left),y:Math.round(b.top),w:Math.round(b.width),h:Math.round(b.height),bg:s.backgroundColor,c:s.color,fw:s.fontWeight,fs:s.fontSize,ta:s.textAlign,pad:s.padding,disp:s.display,pos:s.position,txt:e.innerText.slice(0,40),before:getComputedStyle(e,'::before').content,after:getComputedStyle(e,'::after').content}};
const fb=f.getBoundingClientRect();
return {fig:{x:Math.round(fb.left),w:Math.round(fb.width),h:Math.round(fb.height),sw:f.scrollWidth,ov:cs(f).overflowX,pad:cs(f).padding},table:{w:Math.round(t.getBoundingClientRect().width),disp:cs(t).display,ov:cs(t).overflow,rad:cs(t).borderRadius,sh:cs(t).boxShadow.slice(0,30)},
th:[...f.querySelectorAll('thead th')].slice(0,3).map(cell).concat([cell(f.querySelector('thead th:last-child'))]),
r1:[...f.querySelectorAll('tbody tr:first-child td')].map(cell),r2first:cell(f.querySelector('tbody tr:nth-child(2) td')),tr1:cell(f.querySelector('tbody tr'))}}'''
res={}
with sync_playwright() as p:
    br=p.chromium.launch()
    for vp,(w,h) in {'d1440':(1440,900),'t768':(768,1024),'m390':(390,844)}.items():
        pg=new_wp_page(br,w,h); goto_settled(pg,URL)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        for k in ('card','compare','scroll'):
            sel=f'figure.vnx-table--{k}'
            pg.evaluate(f'''()=>{{const f=document.querySelector('{sel}');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170)}}''')
            settle(pg); pg.wait_for_timeout(300)
            m=pg.evaluate(MEAS,sel); res[f'{vp}-{k}']=m
            hh=min(h, m['fig']['h']+190)
            pg.screenshot(path=f'{OUT}tbl-{vp}-{k}.png', clip={'x':0,'y':0,'width':w,'height':hh})
        # sticky checks
        if vp=='m390':
            pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--card');window.scrollTo(0,f.getBoundingClientRect().top+scrollY+150)}''')
            settle(pg); pg.wait_for_timeout(300)
            res['m390-card-stuck']=pg.evaluate('''()=>{const th=document.querySelector('figure.vnx-table--card thead');const b=th.getBoundingClientRect();return {top:b.top,h:b.height}}''')
            pg.screenshot(path=f'{OUT}tbl-m390-card-stuck.png', clip={'x':0,'y':0,'width':w,'height':500})
        pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170);f.scrollLeft=400}''')
        settle(pg); pg.wait_for_timeout(300)
        res[f'{vp}-scroll-stuck']=pg.evaluate('''()=>{const f=document.querySelector('figure.vnx-table--scroll');const c=f.querySelector('tbody td');const c2=f.querySelector('tbody td:nth-child(2)');return {figL:f.getBoundingClientRect().left,c1L:c.getBoundingClientRect().left,c2L:c2.getBoundingClientRect().left,sl:f.scrollLeft}}''')
        m=res[f'{vp}-scroll']; pg.screenshot(path=f'{OUT}tbl-{vp}-scroll-stuck.png', clip={'x':0,'y':0,'width':w,'height':min(h,m['fig']['h']+190)})
        pg.context.close()
    br.close()
json.dump(res,open(OUT+'verify_tables.json','w'),ensure_ascii=False,indent=1)
for k,v in res.items():
    print('==',k); print(json.dumps(v,ensure_ascii=False)[:1800])
