"""Tạo bài nháp mới từ content.html (Figma 1470:45971). Ghi post.json. Chạy 1 lần (dừng nếu post.json đã có)."""
import sys, json, os
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
OUT = '../scratch/sp2026/post2/'
assert not os.path.exists(OUT + 'post.json'), 'đã tạo bài rồi — sửa bằng update, không tạo trùng'
base = bm._get_config('WP_URL').rstrip('/')
body = {'title': 'VPS là gì? Lợi ích, ưu nhược điểm và nguyên lý hoạt động của máy chủ ảo Virtual Private Server',
        'content': open(OUT + 'content.html').read(),
        'excerpt': 'VPS là máy chủ ảo được tạo ra bằng cách phân chia tài nguyên từ một máy chủ vật lý thành nhiều môi trường độc lập, giúp người dùng toàn quyền quản lý và cài đặt như trên máy chủ riêng.',
        'status': 'draft', 'slug': 'test-sp2026-vps-la-gi', 'author': 5, 'categories': [2260],
        'featured_media': json.load(open(OUT + 'images.json'))['I1470:46022;796:26622']['id'], 'comment_status': 'open'}
with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    r = page.evaluate("""async (body) => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const res = await fetch('/wp-json/wp/v2/posts', {method: 'POST', headers: {'X-WP-Nonce': nonce, 'Content-Type': 'application/json'}, body: JSON.stringify(body)});
      const j = await res.json(); return {status: res.status, id: j.id, link: j.link, author: j.author, cats: j.categories, fm: j.featured_media, err: j.message};
    }""", body)
    page.context.close(); b.close()
print(r)
if r.get('id'): json.dump(r, open(OUT + 'post.json', 'w'), ensure_ascii=False, indent=1)
