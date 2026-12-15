import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
url = f'{BASE}/?post_type=bricks_template&p=494683'
WRAP = {'desktop': (1440, 1152), 'tablet': (768, 720), 'mobile': (375, 343)}
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k, (w, cw) in WRAP.items():
        pg = new_wp_page(br, w, 900)
        goto_settled(pg, url)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important} .sp26-head{max-width:%dpx;margin:0 auto!important}' % cw)
        pg.evaluate("() => { const l=document.querySelector('.sp26-meta .kksr-legend'); if(l) l.textContent='4.9/5 - (187 bình chọn)'; }")
        settle(pg)
        meta = pg.locator('.sp26-meta')
        meta.screenshot(path=f'../scratch/g3/header-meta-{k}.png')
        # hover tooltip
        pg.hover('.sp26-reviewed__text')
        pg.wait_for_timeout(250)
        box = pg.locator('.sp26-tip').bounding_box()
        res[k] = {'tip': box, 'tipVisible': pg.evaluate("() => getComputedStyle(document.querySelector('.sp26-tip')).visibility")}
        clip = {'x': max(0, box['x'] - 20), 'y': max(0, box['y'] - 10), 'width': min(w - max(0, box['x'] - 20), box['width'] + 60), 'height': box['height'] + 70}
        pg.screenshot(path=f'../scratch/g3/header-tip-{k}.png', clip=clip)
        pg.mouse.move(0, 0)
        if k != 'desktop':
            pg.click('.sp26-share__toggle')
            settle(pg)
            lb = pg.locator('.sp26-share__list').bounding_box()
            res[k]['menu'] = lb
            res[k]['expanded'] = pg.get_attribute('.sp26-share__toggle', 'aria-expanded')
            tb = pg.locator('.sp26-share__toggle').bounding_box()
            pg.screenshot(path=f'../scratch/g3/header-share-{k}.png', clip={'x': max(0, lb['x'] - 20), 'y': tb['y'] - 10, 'width': lb['width'] + 40, 'height': lb['height'] + tb['height'] + 30})
            pg.keyboard.press('Escape')
            res[k]['afterEsc'] = pg.evaluate("() => getComputedStyle(document.querySelector('.sp26-share__list')).display")
        pg.context.close()
    br.close()
print(json.dumps(res, indent=1))
