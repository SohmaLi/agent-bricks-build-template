import sys, json; sys.path.insert(0,'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page
from lib import bricks_mcp as bm
O='../scratch/sp2026/cta/'; base=bm._get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    br=p.chromium.launch(); pg=new_wp_page(br,1600,1000)
    pg.goto(base+'/wp-admin/post.php?post=492486&action=edit', wait_until='domcontentloaded')
    pg.wait_for_selector('[data-type="default/gutenb-singlepost-2026-banner-cta"]', timeout=90000); pg.wait_for_timeout(6000)
    for s in ['button[aria-label="Close"]']:
        if pg.locator(s).first.is_visible(): pg.locator(s).first.click()
    b=pg.locator('[data-type="default/gutenb-singlepost-2026-banner-cta"]').nth(1); b.scroll_into_view_if_needed(); b.click(position={'x':5,'y':5}); pg.wait_for_timeout(1500)
    side=pg.locator('.interface-complementary-area').first
    side.locator('button:has-text("Variants")').click(); pg.wait_for_timeout(800)
    side.locator('button:has-text("Banner CTA")').last.click(); pg.wait_for_timeout(800)
    print(side.inner_text()[:1500])
    print(side.evaluate("s=>[...s.querySelectorAll('select')].map(x=>({v:x.value,o:[...x.options].map(o=>o.value+'='+o.text)}))"))
    print(side.evaluate("s=>[...s.querySelectorAll('[aria-checked=true],[aria-pressed=true],.is-selected,.is-active')].map(e=>e.innerText.slice(0,40))"))
    side.screenshot(path=O+'editor-side-var.png')
    br.close()
