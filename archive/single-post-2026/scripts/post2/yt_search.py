"""Tìm video YouTube đang dùng trong các bài Kiến thức VPS (chỉ đọc)."""
import sys, json, re
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
base = bm._get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    r = page.evaluate("""async () => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const out = [];
      for (let pg = 1; pg <= 3; pg++) {
        const res = await fetch('/wp-json/wp/v2/posts?context=edit&categories=2260&per_page=50&page='+pg+'&_fields=id,slug,content', {headers: {'X-WP-Nonce': nonce}});
        if (!res.ok) break; const a = await res.json();
        for (const x of a) { const m = x.content.raw.match(/<!-- wp:embed[^>]*youtube[\\s\\S]*?<!-- \\/wp:embed -->/g); if (m) out.push([x.id, x.slug, m.map(s => s.replace(/\\s+/g,' ').slice(0, 400))]); }
      }
      return out;
    }""")
    page.context.close(); b.close()
for x in r: print(x[0], x[1]); [print('   ', s) for s in x[2]]
