"""Tạo template gutenbricks_block (tiêu đề truyền qua argv) qua form wp-admin (bridge từ chối loại này — §34a.1)."""
import sys, re
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
TITLES = sys.argv[1:]
WP = _get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, 1440, 900)
    for TITLE in TITLES:
        pg.goto(WP + '/wp-admin/post-new.php?post_type=bricks_template', wait_until='domcontentloaded')
        opts = pg.eval_on_selector_all('#bricks_template_type option', 'os=>os.map(o=>[o.value,o.textContent.trim()])')
        print('options', opts)
        assert any(v == 'gutenbricks_block' for v, _ in opts)
        pg.fill('#title', TITLE)
        pg.select_option('#bricks_template_type', 'gutenbricks_block')
        pg.on('dialog', lambda d: d.accept())
        pg.evaluate("() => { window.onbeforeunload = null; if (window.jQuery) jQuery(window).off('beforeunload'); }")
        with pg.expect_navigation(timeout=60000):
          pg.evaluate('''() => { const f=document.querySelector('form#post'); const i=document.createElement('input');
            i.type='hidden'; i.name='publish'; i.value='Publish'; f.appendChild(i); f.submit(); }''')
        m = re.search(r'post=(\d+)', pg.url); print('url', pg.url, 'ID', m and m.group(1))
    br.close()
