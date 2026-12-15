"""Đặt lại templateSettings cho 7 template dựng lại (2026-12-15): giống trạng thái cuối của bản cũ
(settings_before_494682/7/8.json), điều kiện + preview = bài mới. Chạy từ todo/."""
import sys, json
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
M = bx.MAP; POST = M['page']['page_id']; D = '../scratch/sp2026/post2/'
prev = {'templatePreviewType': 'single', 'templatePreviewPostId': str(POST)}
def old(n):
    s = json.load(open(D + f'settings_before_{n}.json'))
    for c in s.get('templateConditions', []): c['ids'] = [POST]
    s.update(prev); return s
S = {'shell': old(494682), 'popup-rate': old(494687), 'popup-thanks': old(494688),
     **{k: dict(prev) for k in ('header', 'body', 'sidebar', 'related')}}
with sync_playwright() as p:
    b = p.chromium.launch(); page = bx.builder_page(b, M['shell']['template_id'])
    for k, s in S.items(): print(k, M[k]['template_id'], bx.save_template_settings(page, M[k]['template_id'], s))
    b.close()
