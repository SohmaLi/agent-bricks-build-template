import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
JS='''()=>{window.addEventListener('click',e=>{if(e.target.closest('a'))e.preventDefault()},true);
 const out={};
 for(const [k,sel] of Object.entries({article:'.sp26-article',sidebar:'.sp26-toc',related:'.sp26-related, [class*=related]'})){
   const host=document.querySelector(sel); if(!host){out[k]='no host';continue}
   const a=document.createElement('a');a.href='/vps-nvme/';a.textContent='t';host.appendChild(a);
   const n=dataLayer.length;a.click();const ev=dataLayer.slice(n).find(x=>x.event==='click_to_landing_page');
   out[k]=ev?ev.click_position:'NO EVENT';a.remove();}
 const m=document.querySelector('.sp26-layout__main');out.mainCls=m&&m.className;return out}'''
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,1440,900); goto_settled(pg,'https://stag.vietnix.dev/?p=494721&preview=true')
    print(pg.evaluate(JS)); br.close()
