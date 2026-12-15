"""Tra user/chuyên mục trên stag (chỉ đọc)."""
import sys, json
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
      const H = {headers: {'X-WP-Nonce': nonce}};
      const g = async u => (await fetch(u, H)).json();
      const out = {};
      out.users = (await g('/wp-json/wp/v2/users?per_page=100&context=edit')).map(u => [u.id, u.name, u.slug]);
      out.cats = (await g('/wp-json/wp/v2/categories?search=vps&per_page=50')).map(c => [c.id, c.name, c.slug, c.parent, c.count]);
      out.blog = (await g('/wp-json/wp/v2/categories?search=blog&per_page=20')).map(c => [c.id, c.name, c.slug, c.parent, c.count]);
      const p = await g('/wp-json/wp/v2/posts/494681?context=edit');
      out.p_keys = Object.keys(p); out.acf = p.acf; out.meta = p.meta;
      return out;
    }""")
    json.dump(r, open('../scratch/sp2026/post2/lookup.json', 'w'), ensure_ascii=False, indent=1)
    page.context.close(); b.close()
print(json.dumps(r, ensure_ascii=False)[:4000])
