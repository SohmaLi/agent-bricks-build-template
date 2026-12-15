"""P5 — kiểm tra tương tác trên bài test 494681: FAQ toggle, Key points Xem thêm (J6). Chạy từ todo/."""
import sys
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
OUT = '../scratch/g3/p5/'
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, 1440, 900); goto_settled(pg, f'{BASE}/?p=494681&preview=true')
    q = pg.locator('.sp26-article .rank-math-question')
    st = lambda: pg.evaluate("""()=>[...document.querySelectorAll('.sp26-article .rank-math-list-item')].map(i=>[
        i.querySelector('.rank-math-question').classList.contains('faq-active'), getComputedStyle(i.querySelector('.rank-math-answer')).display,
        getComputedStyle(i.querySelector('.rank-math-question'),'::after').backgroundImage.includes('0071e5')])""")
    print('FAQ before', st())
    q.nth(1).click(); settle(pg); print('FAQ after click #2', st())
    pg.locator('.sp26-article .rank-math-block').screenshot(path=OUT + 'int-faq.png')
    kp = lambda: pg.evaluate("""()=>{const b=document.querySelector('.sp26-kp-more'); if(!b) return null;
        const li=[...b.parentElement.querySelectorAll('li')]; return [b.textContent,b.getAttribute('aria-expanded'),li.filter(l=>l.offsetParent).length,li.length]}""")
    print('KP before', kp())
    if kp(): pg.locator('.sp26-kp-more').first.click(); settle(pg); print('KP after', kp())
    pg.locator('.sp26-article .gbrx-cdlsdz').first.screenshot(path=OUT + 'int-kp.png')
    br.close()
