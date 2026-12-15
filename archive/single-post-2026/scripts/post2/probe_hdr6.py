import sys; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from PIL import Image
URL='https://stag.vietnix.dev/?p=494721&preview=true'
X='#brxe-aoadtf .sp26-article figure.vnx-table--scroll'
V=[('sl300','',300),('sl450','',450),('ovvis',X+' table{overflow:visible!important}',400),('tz',X+' tr>:first-child{transform:translateZ(0)}',400),('noshadow',X+' table{box-shadow:none!important}',400)]
O='../scratch/sp2026/post2/'
with sync_playwright() as p:
    br=p.chromium.launch(); files=[]
    pg=new_wp_page(br,390,844); goto_settled(pg,URL)
    pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
    for name, extra, sl in V:
        pg.evaluate("t=>{let s=document.getElementById('xprobe');if(!s){s=document.createElement('style');s.id='xprobe';document.head.appendChild(s)}s.textContent=t}", extra)
        pg.evaluate(f'''()=>{{const f=document.querySelector('figure.vnx-table--scroll');f.scrollLeft={sl};window.scrollTo(0,f.getBoundingClientRect().top+scrollY-170)}}''')
        settle(pg); pg.wait_for_timeout(500)
        fn=f'{O}v-{name}.png'; pg.locator('figure.vnx-table--scroll').screenshot(path=fn); files.append(fn)
    pg.context.close(); br.close()
ims=[Image.open(f).crop((0,0,358,200)) for f in files]
out=Image.new('RGB',(sum(i.width+8 for i in ims),200),'red'); x=0
for i in ims: out.paste(i,(x,0)); x+=i.width+8
out.save(O+'v-cmp.png')
