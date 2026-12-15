"""PROD bài 454970 (nháp): chèn Example Block (nvx basic example) trước khối "Lưu ý" (warning) và vnx/note-block ngay sau nó.
Backup: post_before_exnote.json. Chạy từ todo/."""
import sys, json, re
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
D = '../scratch/sp2026/prod/p454970/'
old = json.load(open(D + 'post_before_exnote.json'))
assert old['id'] == 454970 and old['status'] == 'draft'
raw = old['content']['raw']
assert 'example_block' not in raw and '"basic_block_basic_block_type":"example"' not in raw and 'wp:vnx/note-block' not in raw

def ser(o):
    s = json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    return s.replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026').replace('--', '\\u002d\\u002d')

LI = '<li>Là doanh nghiệp được thành lập và đang hoạt động hợp pháp tại Việt Nam.</li>'
EX_HTML = ('<ol><li><strong>Dạng mơ hồ – Hiệu quả kém:</strong> “Hãy chuẩn hóa danh sách thông tin khách hàng này.”</li>'
           '<li><strong>Dạng cụ thể – Hiệu quả cao:</strong> “Tôi cần chuẩn hóa dữ liệu khách hàng để nạp vào hệ thống CRM. Hãy thực hiện theo các bước sau:'
           '<ul>' + LI * 4 + '</ul></li></ol>')
ex = {'name': 'nvx/blockquote-block', 'data': {
    'block_type': 'basic', '_block_type': 'field_66c6a3442e795',
    'basic_block_basic_block_type': 'example', '_basic_block_basic_block_type': 'field_66c6a4842e799',
    'basic_block_example_group_icon': '', '_basic_block_example_group_icon': 'field_66c6abf827e35',
    'basic_block_example_group_content': EX_HTML, '_basic_block_example_group_content': 'field_66c6ac2b27e36',
    'basic_block_example_group': '', '_basic_block_example_group': 'field_66c6abcb27e33',
    'basic_block': '', '_basic_block': 'field_66c6a43b2e798'}, 'mode': 'preview'}
EX = '<!-- wp:nvx/blockquote-block ' + ser(ex) + ' /-->\n\n'
NOTE = ('\n\n<!-- wp:vnx/note-block -->\n<div class="wp-block-vnx-note-block"><p>Khi thực hiện các thao tác trên VPS, bạn cần lưu ý một số điểm quan trọng sau:</p>'
        '<ul><li>Luôn backup dữ liệu trước khi thay đổi cấu hình hệ thống.</li><li>Không chạy các lệnh với quyền root nếu không cần thiết.</li>'
        '<li>Kiểm tra kỹ cú pháp lệnh trước khi thực thi để tránh lỗi không mong muốn.</li></ul></div>\n<!-- /wp:vnx/note-block -->')
m = re.search(r'<!-- wp:nvx/blockquote-block \{[^\n]*?"basic_block_basic_block_type":"warning".*? /-->', raw)
assert m and raw.count('"basic_block_basic_block_type":"warning"') == 1
new = raw[:m.start()] + EX + raw[m.start():m.end()] + NOTE + raw[m.end():]
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, 1280, 900); goto_settled(pg, 'https://vietnix.vn/wp-admin/')
    r = pg.evaluate("""async c=>{const n=await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const res=await fetch('/wp-json/wp/v2/posts/454970',{method:'POST',headers:{'X-WP-Nonce':n,'Content-Type':'application/json'},body:JSON.stringify({content:c})});
      const j=await res.json();return {status:res.status,st:j.status,len:(j.content&&j.content.raw||'').length,err:j.message}}""", new)
    print(r); br.close()
