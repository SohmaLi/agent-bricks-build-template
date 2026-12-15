"""P1: snapshot template cũ + tạo bài test nháp + 7 template mới + template_mapping.json"""
import sys, json, hashlib
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
base = bm._get_config('WP_URL').rstrip('/')
PROTECT = [275356, 275381, 275375, 365714, 365715, 480025, 407669, 273122, 384122, 474941, 275371]
snap = {}
for tid in PROTECT:
    t = bm.get_template(tid)
    snap[tid] = hashlib.sha1(json.dumps([t.get('elements'), t.get('page_settings')], sort_keys=True).encode()).hexdigest()
json.dump(snap, open('../scratch/sp2026/protect_before.json', 'w'), indent=1)
print('snapshot', snap)

with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    post = page.evaluate("""async () => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const H = {'X-WP-Nonce': nonce, 'Content-Type': 'application/json'};
      const src = await (await fetch('/wp-json/wp/v2/posts/133933?context=edit', {headers: H})).json();
      const body = {title: '[TEST SP2026] ' + src.title.raw, content: src.content.raw, excerpt: src.excerpt.raw,
        status: 'draft', categories: src.categories, tags: src.tags, author: src.author,
        featured_media: src.featured_media, slug: 'test-sp2026-hosting-tot-nhat'};
      const r = await fetch('/wp-json/wp/v2/posts', {method: 'POST', headers: H, body: JSON.stringify(body)});
      const j = await r.json(); return {status: r.status, id: j.id, link: j.link, author: j.author, cats: j.categories};
    }""")
    print('post', post)
    page.context.close(); b.close()

T = [('shell', 'content', 'Single Post'), ('header', 'section', 'Header'), ('body', 'section', 'Nội dung'),
     ('sidebar', 'section', 'Sidebar'), ('related', 'section', 'Bài viết liên quan'),
     ('popup-rate', 'popup', 'Popup Đánh giá'), ('popup-thanks', 'popup', 'Popup Cảm ơn')]
mapping = {}
for key, typ, name in T:
    r = bm.create_template(title=f'SinglePost - 2026 - {name}', template_type=typ)
    mapping[key] = {'template_id': r['template_id'], 'type': typ, 'json': f'bricks-json/sp26-{key}.json'}
    print(key, r['template_id'])
mapping['page'] = {'page_id': post['id'], 'url': post['link'], 'source_post': 133933}
json.dump(mapping, open('plans/template_mapping.json', 'w'), ensure_ascii=False, indent=1)
