"""P7: ghi templateSettings cho 2 popup (giữ điều kiện + preview của P1, thêm khung popup). Chạy từ todo/."""
import sys, json
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
M = bx.MAP; POST = M['page']['page_id']
prev = {'templatePreviewType': 'single', 'templatePreviewPostId': str(POST)}
pad = lambda v: {'top': v, 'right': v, 'bottom': v, 'left': v}
frame = lambda w: {'popupContentWidth': w, 'popupContentPadding': pad('0px'), 'popupPadding': pad('16px'),
                   'popupBackground': {'color': {'rgb': 'rgba(0, 0, 0, 0.5)'}},
                   'popupContentBackground': {'color': {'rgb': 'rgba(255, 255, 255, 0)'}}}  # theme style tô trắng .brx-popup-content → che góc bo 16
S = {
 'popup-rate': {'templateConditions': [{'id': 'sp26c2', 'main': 'ids', 'ids': [POST]}], **prev, **frame('600px')},
 'popup-thanks': {'templateConditions': [{'id': 'sp26c3', 'main': 'ids', 'ids': [POST]}], **prev, **frame('550px')},
}
with sync_playwright() as p:
    b = p.chromium.launch()
    page = bx.builder_page(b, M['popup-rate']['template_id'])
    for k, s in S.items():
        print(k, bx.save_template_settings(page, M[k]['template_id'], s))
    b.close()
