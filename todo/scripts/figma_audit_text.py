import json,re,sys
sys.path.insert(0,'.');sys.path.insert(0,'/Users/truongduylinh/Documents/MCP/ANV_mcp/todo')
from common import FIG_NODES
from playwright.sync_api import sync_playwright
from scripts.lib.wp_login import new_wp_page, open_template, settle
R={'d':json.load(open('cache/root-7016-52340.json')),'t':json.load(open('cache/root-7016-53046.json')),'m':json.load(open('cache/root-7016-54879.json'))}
W={'d':1440,'t':768,'m':375}
norm=lambda x:re.sub(r'\s+',' ',x or '').strip().lower()
def f(n,i):
    if n["id"]==i:return n
    for c in n.get("children",[]):
        x=f(c,i)
        if x:return x
def figtexts(bp,key):
    sec=f(R[bp],FIG_NODES[key]['dtm'.index(bp)]);A=sec["absoluteBoundingBox"];out=[]
    def w(n,v=True):
        v=v and n.get("visible",True)
        if v and n["type"]=="TEXT" and len(norm(n["characters"]))>=3:
            B=n["absoluteBoundingBox"];s=n["style"];c=(n.get("fills") or [{}])[0].get("color")
            out.append(dict(t=norm(n["characters"]),fs=s.get("fontSize"),fw=s.get("fontWeight"),lh=s.get("lineHeightPx"),ls=round(s.get("letterSpacing",0),2),
              col=c and '#%02x%02x%02x'%tuple(round(c[k]*255) for k in 'rgb'),x=round(B['x']-A['x']-(A['width']-W[bp])/2),y=round(B['y']-A['y']),w=round(B['width']),h=round(B['height'])))
        for c in n.get("children",[]):w(c,v)
    w(sec);return out
JS="""()=>{const sec=document.querySelector('#brx-content > *');const S=sec.getBoundingClientRect();const out=[];
const walker=document.createTreeWalker(sec,NodeFilter.SHOW_TEXT);const seen=new Set();let n;
while(n=walker.nextNode()){if(!n.textContent.trim())continue;const e=n.parentElement;const blk=e.closest('p,h1,h2,h3,h4,h5,h6,span.count,.brxe-button,button,a,li,div')||e;
let el=e;while(el.parentElement&&getComputedStyle(el).display==='inline')el=el.parentElement;if(seen.has(el))continue;seen.add(el);const c=getComputedStyle(el);if(c.display==='none'||c.visibility==='hidden')continue;
const b=el.getBoundingClientRect();if(b.width===0)continue;const r=document.createRange();r.selectNodeContents(el);const rb=r.getBoundingClientRect();
out.push({t:(el.innerText||'').replace(/\\s+/g,' ').trim().toLowerCase(),fs:parseFloat(c.fontSize),fw:parseInt(c.fontWeight),lh:c.lineHeight==='normal'?null:parseFloat(c.lineHeight),ls:parseFloat(c.letterSpacing)||0,col:c.color,x:Math.round(rb.left-S.left),y:Math.round(rb.top-S.top),w:Math.round(rb.width),h:Math.round(rb.height)})}
return out}"""
def hexc(c):
    m=re.findall(r'[\d.]+',c);return '#%02x%02x%02x'%tuple(int(float(x)) for x in m[:3])
def dist(a,b):
    if not a or not b:return 0
    return sum(abs(int(a[i:i+2],16)-int(b[i:i+2],16)) for i in(1,3,5))
tm=json.load(open('template-map.json'));keys=sys.argv[2:] or sorted(k for k in tm if k.startswith('s'))
tot={}
with sync_playwright() as p:
    br=p.chromium.launch()
    for bp in sys.argv[1]:
        pg=new_wp_page(br,W[bp],900)
        for key in keys:
            open_template(pg,tm[key]);settle(pg);pg.wait_for_timeout(2500)
            dom=pg.evaluate(JS);ft=figtexts(bp,key);bad=[];miss=0
            used=set()
            for t in ft:
                k=t['t'][:28];cand=[(i,d) for i,d in enumerate(dom) if i not in used and (d['t'].startswith(k) or k.startswith(d['t'][:28]) and len(d['t'])>=8)]
                if not cand:miss+=1;continue
                i,d=min(cand,key=lambda z:abs(z[1]['y']-t['y']));used.add(i)
                pr=[]
                if t['fs'] and abs(d['fs']-t['fs'])>0.6:pr.append(f"size {d['fs']}≠{t['fs']}")
                if t['fw'] and abs(d['fw']-t['fw'])>100:pr.append(f"weight {d['fw']}≠{t['fw']}")
                if t['lh'] and d['lh'] and abs(d['lh']-t['lh'])>1.5:pr.append(f"lh {d['lh']}≠{t['lh']}")
                if dist(hexc(d['col']),t['col'])>40:pr.append(f"color {hexc(d['col'])}≠{t['col']}")
                if abs(d['y']-t['y'])>8:pr.append(f"y {d['y']}≠{t['y']}")
                if abs(d['x']-t['x'])>10 and abs((d['x']+d['w']/2)-(t['x']+t['w']/2))>10:pr.append(f"x {d['x']}≠{t['x']}")
                if abs(d['w']-t['w'])>max(14,t['w']*0.08) and d['h']==t['h']:pr.append(f"w {d['w']}≠{t['w']}")
                if pr:bad.append((t['t'][:30],pr))
            print(f"{bp} {key}: figma {len(ft)} text, no-match {miss}, mismatch {len(bad)}")
            for t,pr in bad[:int(__import__('os').environ.get('N','8'))]:print('    ',t,'|',', '.join(pr))
    br.close()
