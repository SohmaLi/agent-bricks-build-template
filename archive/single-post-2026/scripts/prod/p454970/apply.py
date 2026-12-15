"""PROD bài 454970 (nháp "Dev test Template Post"): nội dung mẫu như bài stag + giữ 4 block thử cũ ở cuối;
điều kiện hiển thị shell + 2 popup = CHỈ bài 454970; preview template = 454970. Chạy từ todo/."""
import sys, json
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
assert bx.BASE == 'https://vietnix.vn'
PID = 454970; D = '../scratch/sp2026/'
old = json.load(open(D + 'prod/p454970/post_before.json'))
assert old['id'] == PID and old['status'] == 'draft'
content = open(D + 'post2/content-vietnix.vn.html').read().rstrip() + '\n\n' + old['content']['raw'].strip()
M = bx.MAP
prev = {'templatePreviewType': 'single', 'templatePreviewPostId': str(PID)}
pad = lambda v: {'top': v, 'right': v, 'bottom': v, 'left': v}
frame = lambda w: {'popupContentWidth': w, 'popupContentPadding': pad('0px'), 'popupPadding': pad('16px'),
                   'popupBackground': {'color': {'rgb': 'rgba(0, 0, 0, 0.5)'}},
                   'popupContentBackground': {'color': {'rgb': 'rgba(255, 255, 255, 0)'}}}
cond = lambda cid: {'templateConditions': [{'id': cid, 'main': 'ids', 'ids': [PID]}]}
S = {'shell': {**cond('sp26c1'), **prev}, **{k: dict(prev) for k in ('header', 'body', 'sidebar', 'related')},
     'popup-rate': {**cond('sp26c2'), **prev, **frame('600px')}, 'popup-thanks': {**cond('sp26c3'), **prev, **frame('550px')}}
with sync_playwright() as p:
    b = p.chromium.launch(); page = bx.builder_page(b, M['shell']['template_id'])
    r = page.evaluate("""async ([pid, content]) => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const res = await fetch('/wp-json/wp/v2/posts/' + pid, {method: 'POST', headers: {'X-WP-Nonce': nonce, 'Content-Type': 'application/json'}, body: JSON.stringify({content})});
      const j = await res.json(); return {status: res.status, id: j.id, st: j.status, modified: j.modified, err: j.message};
    }""", [PID, content])
    print('post', r)
    for k, s in S.items(): print(k, M[k]['template_id'], bx.save_template_settings(page, M[k]['template_id'], s).get('success'))
    b.close()
