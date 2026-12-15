import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
JS='''async()=>{window.addEventListener('click',e=>{if(e.target.closest('a'))e.preventDefault()},true);
 const out={detail:(dataLayer.find(x=>x.event==='post_detail_load')||{}).post_category||JSON.stringify(dataLayer.find(x=>x.event==='post_detail_load')||'NONE').slice(0,160)};
 const card=document.querySelector('.sidebar-related-post');
 out.thumbHref=card&&card.querySelector('a.thumb')&&card.querySelector('a.thumb').getAttribute('href');
 const fire=(el)=>{const n=dataLayer.length;el.click();return dataLayer.slice(n).filter(x=>x.event)};
 out.next={};
 for(const [k,sel] of Object.entries({image:'a.thumb',title:'.title a',more:'.sp26-next__more a',close:'.sp26-next__close'})){
   const el=card&&card.querySelector(sel); if(!el){out.next[k]='no el';continue}
   const ev=fire(el).find(x=>x.event==='next_post_click');
   out.next[k]=ev?[ev.click_element,ev.next_post_category,ev.current_post_category,ev.next_post_url,ev.destination_url].join(' | '):'—';}
 const z=document.createElement('a');z.href='https://zalo.me/123';document.querySelector('.sp26-article').appendChild(z);
 const ze=fire(z).find(x=>x.event==='click_contact');out.zalo=ze?JSON.stringify(ze):'NO';z.remove();
 const H=document.documentElement.scrollHeight;
 for(let y=0;y<=H;y+=400){window.scrollTo(0,y);await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));}
 out.scroll=dataLayer.filter(x=>x.event==='scroll_depth').map(x=>x.percent_scrolled+':'+x.current_post_category);
 return out}'''
with sync_playwright() as p:
    br=p.chromium.launch()
    for w,h in ((1440,900),(390,844)):
        pg=new_wp_page(br,w,h); goto_settled(pg,'https://stag.vietnix.dev/?p=492486&preview=true')
        print(w, json.dumps(pg.evaluate(JS),ensure_ascii=False,indent=1)); pg.context.close()
    br.close()
