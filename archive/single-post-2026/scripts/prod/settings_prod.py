"""PROD: templateSettings cho 7 template — CHỈ preview (bài 133933 đã publish) + khung popup. KHÔNG điều kiện hiển thị. Chạy từ todo/."""
import sys
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
assert bx.BASE == 'https://vietnix.vn'
M = bx.MAP; POST = M['page']['page_id']
prev = {'templatePreviewType': 'single', 'templatePreviewPostId': str(POST)}
pad = lambda v: {'top': v, 'right': v, 'bottom': v, 'left': v}
frame = lambda w: {'popupContentWidth': w, 'popupContentPadding': pad('0px'), 'popupPadding': pad('16px'),
                   'popupBackground': {'color': {'rgb': 'rgba(0, 0, 0, 0.5)'}},
                   'popupContentBackground': {'color': {'rgb': 'rgba(255, 255, 255, 0)'}}}
S = {**{k: dict(prev) for k in ('shell', 'header', 'body', 'sidebar', 'related')},
     'popup-rate': {**prev, **frame('600px')}, 'popup-thanks': {**prev, **frame('550px')}}
with sync_playwright() as p:
    b = p.chromium.launch(); page = bx.builder_page(b, M['shell']['template_id'])
    for k, s in S.items():
        assert 'templateConditions' not in s
        print(k, M[k]['template_id'], bx.save_template_settings(page, M[k]['template_id'], s))
    b.close()
