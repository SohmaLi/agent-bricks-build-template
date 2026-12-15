import sys, json, re; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
EV=['next_post_click','click_contact','ai_overview_click','click_btn_copy','landing_block_click','scroll_depth','sidebar_click','click_traffic','post_detail_load','click_to_landing_page','sidebart1','vnx-btn-conversion']
with sync_playwright() as p:
    br=p.chromium.launch()
    for k,u in {'V4':'https://stag.vietnix.dev/?p=399984','NEW':'https://stag.vietnix.dev/?p=494721&preview=true'}.items():
        pg=new_wp_page(br,1440,900); goto_settled(pg,u)
        html=pg.content()
        srcs=pg.eval_on_selector_all('script[src]','s=>s.map(x=>x.src)')
        found={}
        for e in EV:
            for m in re.finditer(re.escape(e), html):
                ctx=html[max(0,m.start()-200):m.start()+60]
                sid=re.findall(r'<script[^>]*id="([^"]+)"', html[:m.start()])[-1:] 
                found.setdefault(e,[]).append(('inline', sid, re.sub(r'\s+',' ',ctx)[-160:]))
        for s in srcs:
            if 'stag.vietnix.dev' not in s: continue
            try: body=pg.request.get(s).text()
            except Exception: continue
            for e in EV:
                if e in body: found.setdefault(e,[]).append(('file', s.split('?')[0][-90:]))
        print('=====',k)
        for e in EV:
            v=found.get(e)
            print(' ',e, '->', 'KHÔNG CÓ' if not v else [x[:2] if x[0]=='file' else (x[0],x[1]) for x in v][:4])
        if k=='V4': json.dump(found, open('../scratch/sp2026/post2/gtm_src_v4.json','w'), ensure_ascii=False, indent=1)
        pg.context.close()
    br.close()
