import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page
from lib import bricks_mcp as bm
O='../scratch/sp2026/cta/'; base=bm._get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,1600,1000)
    pg.goto(base+'/wp-admin/post.php?post=492486&action=edit', wait_until='domcontentloaded')
    pg.wait_for_selector('[data-type="default/gutenb-singlepost-2026-banner-cta"]', timeout=90000); pg.wait_for_timeout(6000)
    # đóng hộp thoại welcome nếu có
    for s in ['button[aria-label="Close"]','button:has-text("Close")']:
        if pg.locator(s).first.is_visible(): pg.locator(s).first.click()
    out={}
    blocks=pg.locator('[data-type="default/gutenb-singlepost-2026-banner-cta"]')
    out['n_cta']=blocks.count(); out['n_contact']=pg.locator('[data-type="default/gutenb-singlepost-2026-thong-tin-lien-he"]').count()
    out['cta_h']=[round(blocks.nth(i).bounding_box()['height']) for i in range(blocks.count())]
    for i in range(blocks.count()):
        b=blocks.nth(i); b.scroll_into_view_if_needed(); b.click(position={'x':5,'y':5}); pg.wait_for_timeout(1500)
        side=pg.locator('.interface-complementary-area, .edit-post-sidebar').first
        out[f'side{i}']=side.inner_text()[:900] if side.count() else None
        b.screenshot(path=O+f'editor-cta{i}.png')
        if side.count(): side.screenshot(path=O+f'editor-side{i}.png')
    c=pg.locator('[data-type="default/gutenb-singlepost-2026-thong-tin-lien-he"]').first
    c.scroll_into_view_if_needed(); c.screenshot(path=O+'editor-contact.png')
    json.dump(out,open(O+'editor.json','w'),ensure_ascii=False,indent=1); print(json.dumps(out,ensure_ascii=False)[:3000])
    br.close()
