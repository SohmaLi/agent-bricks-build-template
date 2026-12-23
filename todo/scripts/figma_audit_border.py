import json,sys,collections
sys.path.insert(0,'.');sys.path.insert(0,'/Users/truongduylinh/Documents/MCP/ANV_mcp/todo')
from common import FIG_NODES
from playwright.sync_api import sync_playwright
from scripts.lib.wp_login import new_wp_page, open_template, settle
R={'d':json.load(open('cache/root-7016-52340.json')),'t':json.load(open('cache/root-7016-53046.json')),'m':json.load(open('cache/root-7016-54879.json'))}
W={'d':1440,'t':768,'m':375}
def f(n,i):
    if n["id"]==i:return n
    for c in n.get("children",[]):
        x=f(c,i)
        if x:return x
def fig(bp,key):
    sec=f(R[bp],FIG_NODES[key]['dtm'.index(bp)]);rad=collections.Counter();bw=collections.Counter()
    def w(n,vis=True):
        vis=vis and n.get("visible",True)
        if vis and n["type"] in("FRAME","RECTANGLE","INSTANCE","COMPONENT"):
            r=n.get("cornerRadius")
            if r and n["absoluteBoundingBox"]["height"]>30 and n["absoluteBoundingBox"]["width"]>60 and r<100: rad[round(r)]+=1
            if n.get("strokes") and n["absoluteBoundingBox"]["height"]>30 and n["absoluteBoundingBox"]["width"]>60:
                iw=n.get("individualStrokeWeights")
                bw[tuple(round(iw[k],1) for k in('top','right','bottom','left')) if iw else round(n.get("strokeWeight",0),1)]+=1
        for c in n.get("children",[]):w(c,vis)
    w(sec);return rad,bw
tm=json.load(open('template-map.json'))
JS="""()=>{const rad={},bw={};document.querySelectorAll('#brx-content *').forEach(e=>{const b=e.getBoundingClientRect(),c=getComputedStyle(e);if(b.height<=30||b.width<=60||c.display==='none')return;
const hasBg=c.backgroundColor!=='rgba(0, 0, 0, 0)',t=[c.borderTopWidth,c.borderRightWidth,c.borderBottomWidth,c.borderLeftWidth].map(x=>parseFloat(x));
const r=Math.round(parseFloat(c.borderTopLeftRadius)||0);if(r>0&&r<100&&(hasBg||t.some(x=>x>0)))rad[r]=(rad[r]||0)+1;
if(t.some(x=>x>0)){const k=t.every(x=>x===t[0])?String(t[0]):t.join('/');bw[k]=(bw[k]||0)+1}});return [rad,bw]}"""
out={}
with sync_playwright() as p:
    br=p.chromium.launch()
    for bp in sys.argv[1] if len(sys.argv)>1 else 'dtm':
        pg=new_wp_page(br,W[bp],900)
        for key in sorted(tm):
            if not key.startswith('s'):continue
            open_template(pg,tm[key]);settle(pg)
            fr,fb=fig(bp,key);dr,db=pg.evaluate(JS)
            fr={k:v for k,v in fr.items()};
            miss=[k for k in fr if str(k) not in dr]
            print(bp,key,'FIG radius',dict(fr),'| DOM radius',dr,'| FIG stroke',{str(k):v for k,v in fb.items()},'| DOM border',db)
    br.close()
