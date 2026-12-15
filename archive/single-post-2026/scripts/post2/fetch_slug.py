"""Lấy content.raw theo slug (chỉ đọc) — mẫu markup block."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
base = bm._get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    for slug in sys.argv[1:]:
        r = page.evaluate("""async (slug) => {
          const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
          const a = await (await fetch('/wp-json/wp/v2/posts?context=edit&slug='+slug, {headers: {'X-WP-Nonce': nonce}})).json();
          const j = a[0]; return {id: j.id, raw: j.content.raw, title: j.title.raw};
        }""", slug)
        json.dump(r, open(f'../scratch/sp2026/post2/raw_{slug}.json', 'w'), ensure_ascii=False, indent=1)
        print(slug, r['id'], len(r['raw']))
    page.context.close(); b.close()
