import sys, json
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
M = bx.MAP; POST = M['page']['page_id']
prev = {'templatePreviewType': 'single', 'templatePreviewPostId': str(POST)}
S = {
 'shell': {'templateConditions': [{'id': 'sp26c1', 'main': 'ids', 'ids': [POST]}], **prev},
 'header': prev, 'body': prev, 'sidebar': prev, 'related': prev,
 'popup-rate': {'templateConditions': [{'id': 'sp26c2', 'main': 'ids', 'ids': [POST]}], **prev},
 'popup-thanks': {'templateConditions': [{'id': 'sp26c3', 'main': 'ids', 'ids': [POST]}], **prev},
}
with sync_playwright() as p:
    b = p.chromium.launch()
    page = bx.builder_page(b, M['shell']['template_id'])
    print('nonce ok')
    for k, s in S.items():
        print(k, bx.save_template_settings(page, M[k]['template_id'], s))
    b.close()
