import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
base = bm._get_config('WP_URL').rstrip('/')
URL = base + '/?p=492486&nocache=' + __import__('time').strftime('%H%M%S')
JS = r"""() => {
 const cs=(e,ps)=>{if(!e)return null;const c=getComputedStyle(e);const o={};ps.forEach(p=>o[p]=c.getPropertyValue(p));const r=e.getBoundingClientRect();o.box=[Math.round(r.x),Math.round(r.y+scrollY),Math.round(r.width),Math.round(r.height)];return o};
 const roots=[...document.querySelectorAll('[id^="brxe-ctroot"],[id^="b-ctroot"]')];
 const out={roots:roots.map(r=>{
   const kids=[...r.children].map(k=>k.id);
   const card=r.querySelector('[id*="ctcrd"]'), bnr=r.querySelector('[id*="ctbnr3"]');
   const q=s=>r.querySelector(`[id*="${s}"]`);
   const n=card?card.id.match(/ctcrd(\d)/)[1]:null;
   return {id:r.id,kids, root:cs(r,['padding-top','padding-bottom']),
     card:cs(card,['display','flex-direction','gap','padding-top','border-radius','background-image']),
     title:n&&cs(q('cttit'+n),['font-size','line-height','font-weight','color','margin-top']),
     list:n&&cs(q('ctlst'+n),['font-size','line-height','color']), ul:n&&cs(q('ctlst'+n)?.querySelector('ul'),['padding-left','list-style-type','margin-top']),
     li:n&&cs(q('ctlst'+n)?.querySelector('li'),['margin-top','padding-left','font-size']),
     btn:n&&cs(q('ctbtn'+n),['padding-top','padding-left','border-radius','background-image','background-color','color','font-size','line-height','font-weight','text-decoration-line']),
     btnHref:n&&q('ctbtn'+n)?.getAttribute('href'),
     img:cs(q(n?'ctimg'+n:'ctimg3'),['width','height','object-fit']), imgSrc:(q(n?'ctimg'+n:'ctimg3')||{}).currentSrc,
     bnr:bnr&&{tag:bnr.tagName,href:bnr.getAttribute('href'),...cs(bnr,['display','line-height'])}}}) };
 const lh=document.querySelector('[id^="brxe-lhroot"],[id^="b-lhroot"]');
 if(lh){const h=lh.querySelector('[id*="lhhead"]'),b=lh.querySelector('[id*="lhbody"]');
   out.contact={root:cs(lh,['padding-top']),head:cs(h,['font-size','line-height','font-weight','color','margin-bottom','tag']),headTag:h.tagName,
     body:cs(b,['font-size','line-height','color']),p:cs(b.querySelector('p'),['margin-top','margin-bottom','font-size','line-height']),
     a:cs(b.querySelector('a'),['color','text-decoration-line']),lines:[...b.querySelectorAll('p')].map(p=>p.innerText)};}
 const c=document.querySelector('.sp26-article p code');
 out.code=c&&cs(c,['font-family','font-size','line-height','padding-top','border-top-width','border-top-color','border-radius','background-color','color']);
 out.scrollW=[document.documentElement.scrollWidth,innerWidth];
 return out;}"""
res = {}
with sync_playwright() as p:
    b = p.chromium.launch()
    for vp, (w, h) in {'d1440': (1440, 900), 't768': (768, 1024), 'm390': (390, 844)}.items():
        page = new_wp_page(b, w, h); goto_settled(page, URL)
        res[vp] = page.evaluate(JS)
        for i, r in enumerate(res[vp]['roots']):
            el = page.locator('#' + r['id']); el.scroll_into_view_if_needed()
            el.screenshot(path=f'../scratch/sp2026/cta/{vp}-cta{i}.png')
        lh = page.locator('[id^="brxe-lhroot"],[id^="b-lhroot"]').first
        if lh.count(): lh.screenshot(path=f'../scratch/sp2026/cta/{vp}-contact.png')
        c = page.locator('.sp26-article p:has(code)').first
        if c.count(): c.screenshot(path=f'../scratch/sp2026/cta/{vp}-code.png')
        page.context.close()
    b.close()
json.dump(res, open('../scratch/sp2026/cta/probe.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False)[:6000])
