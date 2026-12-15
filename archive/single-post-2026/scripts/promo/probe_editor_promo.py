"""Mở editor bài 492486 (KHÔNG lưu): đo style của GB promo trong editor, kiểm các ô contenteditable, chụp ảnh."""
import sys, json; sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page
from lib import bricks_mcp as bm
O = sys.argv[1]; base = bm._get_config('WP_URL').rstrip('/')
T = 'default/gutenb-singlepost-2026-quang-cao-dich-vu'
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, 1440, 1000)
    pg.goto(base + '/wp-admin/post.php?post=492486&action=edit', wait_until='domcontentloaded')
    pg.wait_for_selector(f'[data-type="{T}"]', timeout=90000); pg.wait_for_timeout(6000)
    for sel in ['button[aria-label="Close"]', '.components-modal__header button']:
        try: pg.click(sel, timeout=1500)
        except Exception: pass
    info = pg.evaluate('''(T)=>{const bs=[...document.querySelectorAll('[data-type="'+T+'"]')];
      const cs=(e,ks)=>{if(!e)return null;const s=getComputedStyle(e),b=e.getBoundingClientRect();const o={w:Math.round(b.width),h:Math.round(b.height)};ks.forEach(k=>o[k]=s[k]);return o};
      const b=bs[2]; const q=s=>b.querySelector('[class*="gbrx-'+s+'"]');
      return {n:bs.length, blockW:Math.round(b.getBoundingClientRect().width),
        head:cs(q('qchead'),['backgroundColor','padding','borderRadius']), title:cs(q('qctitl'),['color','fontSize','fontWeight']),
        body:cs(q('qcbody'),['borderTop','padding','marginTop']), text:cs(q('qctext'),['fontSize','color']),
        btn:cs(q('qcbtn1'),['backgroundColor','color','borderRadius','padding']),
        editable:['qctitl','qctext','qcbtn1'].map(s=>{const e=q(s);return [s, !!(e&&(e.isContentEditable||e.querySelector('[contenteditable=true]')))]}),
        titleText:q('qctitl')&&q('qctitl').textContent, btnText:q('qcbtn1')&&q('qcbtn1').textContent.trim()}}''', T)
    blk = pg.query_selector_all(f'[data-type="{T}"]')[2]; blk.scroll_into_view_if_needed(); pg.wait_for_timeout(800)
    blk.screenshot(path=O + '/editor-promo.png')
    # chọn block → xem sidebar có ô sửa link nút / icon không
    blk.click(position={'x': 30, 'y': 30}); pg.wait_for_timeout(1500)
    side = pg.evaluate('''()=>{const s=document.querySelector('.interface-complementary-area, .block-editor-block-inspector');return s?s.innerText.slice(0,600):null}''')
    info['sidebar'] = side
    pg.screenshot(path=O + '/editor-promo-selected.png')
    json.dump(info, open(O + '/editor.json', 'w'), ensure_ascii=False, indent=1); print(json.dumps(info, ensure_ascii=False, indent=1))
    pg.on('dialog', lambda d: d.accept()); br.close()
