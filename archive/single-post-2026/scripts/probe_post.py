import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
url = sys.argv[2] if len(sys.argv) > 2 else f'{BASE}/?p=494681&preview=true'
js = sys.argv[1] if len(sys.argv) > 1 else """() => ({
 shell: !!document.querySelector('.sp26-page'),
 v4: !!document.querySelector('#vnx_post_content'),
 progress: !!document.querySelector('.sp26-progress progress'),
 tracking: !!document.querySelector('.vnx_list_category .vnx_information'),
 cats: [...document.querySelectorAll('.vnx_list_category .class-exl')].map(e=>e.textContent.trim()),
 scripts: [...document.querySelectorAll('.brxe-code script, script')].filter(s=>/post_detail_load|vnx_search_location|rank-math-list/.test(s.textContent)).length,
 errors: [...document.querySelectorAll('.bricks-element-placeholder, .brx-placeholder')].map(e=>e.textContent.trim().slice(0,80)),
 h1: document.querySelectorAll('h1').length,
})"""
with sync_playwright() as p:
    br = p.chromium.launch()
    pg = new_wp_page(br, 1440, 900)
    goto_settled(pg, url)
    print(json.dumps(pg.evaluate(js), ensure_ascii=False, indent=1))
    br.close()
