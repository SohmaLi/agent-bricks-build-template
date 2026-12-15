"""Ghi lại content.html vào bài 494721 (chỉ bài này)."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib import bricks_mcp as bm
PID = json.load(open('../scratch/sp2026/post2/post.json'))['id']; assert PID == 494721
base = bm._get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    b = p.chromium.launch(); page = new_wp_page(b, 1280, 800)
    goto_settled(page, base + '/wp-admin/edit.php')
    r = page.evaluate("""async ([pid, content]) => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const res = await fetch('/wp-json/wp/v2/posts/' + pid, {method: 'POST', headers: {'X-WP-Nonce': nonce, 'Content-Type': 'application/json'}, body: JSON.stringify({content})});
      const j = await res.json(); return {status: res.status, id: j.id, modified: j.modified, err: j.message};
    }""", [PID, open('../scratch/sp2026/post2/content.html').read()])
    b.close()
print(r)
