"""Lấy content.raw của bài 494681 (bản copy 133933) để làm mẫu markup block."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
base = bm._get_config('WP_URL').rstrip('/')
ids = [int(x) for x in sys.argv[1:]] or [494681]
with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    for pid in ids:
        r = page.evaluate("""async (pid) => {
          const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
          const j = await (await fetch('/wp-json/wp/v2/posts/'+pid+'?context=edit', {headers: {'X-WP-Nonce': nonce}})).json();
          return {raw: j.content && j.content.raw, cats: j.categories, tags: j.tags, author: j.author, fm: j.featured_media, meta: j.meta, acf: j.acf, title: j.title && j.title.raw};
        }""", pid)
        json.dump(r, open(f'../scratch/sp2026/post2/raw_{pid}.json', 'w'), ensure_ascii=False, indent=1)
        print(pid, r['title'], len(r['raw'] or ''), r['cats'], r['author'], r['fm'])
    page.context.close(); b.close()
