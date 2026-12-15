"""P5 — liệt kê CSS rule khớp phần tử có đặt property. python p5_rules.py <vp> "<sel>" prop1,prop2"""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
VPS = {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}
vp, sel, props = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
JS = r"""([sel,props]) => { const e=document.querySelector('.sp26-article '+sel); if(!e) return 'no el'; const out=[];
 const walk=(rules,src,mq)=>{ for(const r of rules){ try{
   if(r.cssRules && !r.selectorText){ const m=r.media?r.media.mediaText:(r.conditionText||''); if(r.media && !matchMedia(r.media.mediaText).matches) continue; walk(r.cssRules,src,m); continue;}
   if(r.selectorText && e.matches(r.selectorText)){ const hit=props.filter(p=>r.style.getPropertyValue(p)); if(hit.length) out.push([src.slice(-40),mq,r.selectorText.slice(0,160),hit.map(p=>p+':'+r.style.getPropertyValue(p)+(r.style.getPropertyPriority(p)?'!':'')).join('; ')]); }
 }catch(x){} } };
 for(const s of document.styleSheets){ try{ walk(s.cssRules,(s.href||'inline:'+(s.ownerNode&&s.ownerNode.id)),''); }catch(x){} }
 return out; }"""
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, *VPS[vp]); goto_settled(pg, f'{BASE}/?p=494681&preview=true')
    for r in pg.evaluate(JS, [sel, props]): print(r)
    br.close()
