import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
URLS={'new 494721':'https://stag.vietnix.dev/?p=494721&preview=true','V4 399984':'https://stag.vietnix.dev/?p=399984'}
JS='''()=>{
 window.addEventListener('click',e=>{if(e.target.closest('a'))e.preventDefault()},true);
 const dl=(window.dataLayer||[]).filter(x=>x&&x.event==='post_detail_load').map(x=>({...x}));
 const info=document.querySelector('.vnx_list_category .vnx_information');
 const res={hasDL:!!window.dataLayer, gtm:!!document.querySelector('script[src*="googletagmanager"]')||!!(window.google_tag_manager),
   load:dl, cats:[...document.querySelectorAll('.vnx_list_category .class-exl')].map(e=>e.textContent.trim()),
   infoAttrs: info?Object.fromEntries([...info.attributes].filter(a=>a.name.startsWith('data-')).map(a=>[a.name,a.value])):null,
   searchLoc: sessionStorage.getItem('vnx_search_location'), clicks:[]};
 const pos={};
 for(const a of document.querySelectorAll('a[href]')){
   let u;try{u=new URL(a.href)}catch(e){continue}
   if(u.origin!==location.origin)continue;
   const p=u.pathname.endsWith('/')?u.pathname:u.pathname+'/';
   if(!/^\\/(vps|vps-nvme|nvme-hosting|business-hosting|dang-ky-ten-mien|s3-object-storage|thue-may-chu|)\\/$/.test(p))continue;
   const where=a.closest('#brx-header')?'H':a.closest('#brx-footer')?'F':a.closest('.post_content')?'C':'S';
   if(pos[where])continue; pos[where]=1;
   const n=window.dataLayer.length; a.click();
   const ev=window.dataLayer.slice(n).filter(x=>x.event==='click_to_landing_page')[0];
   res.clicks.push({where, href:a.getAttribute('href'), ev:ev&&ev.click_position});
 }
 return res}'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for k,u in URLS.items():
        pg=new_wp_page(br,1440,900); goto_settled(pg,u)
        print(k, json.dumps(pg.evaluate(JS), ensure_ascii=False, indent=1))
        pg.context.close()
    br.close()
