"""P0: subtype nvx/blockquote-block + chọn bài mẫu nhiều loại block."""
import sys, json, re, collections
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
base = _get_config('WP_URL').rstrip('/')
OUT = '../scratch/sp2026/'
WANT = ['nvx/blockquote-block','vnx/featured-snippet','nvx/compare-block','table','rank-math/faq-block',
        'loos-hcb/code-block','default/gutenb-singlepost-2026-box-trich-dan','default/gutenb-single-post-2025-key-points',
        'vnx/note-block','core/embed','embed','image','list','nvx/block-table-coupon']
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = new_wp_page(browser, 1440, 900)
    goto_settled(page, base + '/wp-admin/edit.php')
    data = page.evaluate("""async () => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      let all = [];
      for (const pg of [1,2,3,4,5,6]) {
        const r = await fetch('/wp-json/wp/v2/posts?context=edit&per_page=50&page='+pg+'&_fields=id,link,content,status,title', {headers:{'X-WP-Nonce':nonce}});
        if (!r.ok) break;
        const j = await r.json(); if (!j.length) break; all = all.concat(j);
      }
      return all;
    }""")
    page.context.close()
    print('posts', len(data))
    sub = collections.Counter(); sub_ex = {}
    score = []
    for po in data:
        raw = po['content']['raw']
        names = set()
        for m in re.finditer(r'<!-- wp:([a-z0-9/_-]+)(\s+(\{.*?\}))?\s*/?-->', raw):
            n = m.group(1); n = n if '/' in n else n; names.add(n)
            if n == 'nvx/blockquote-block' and m.group(3):
                try: a = json.loads(m.group(3))
                except Exception: a = {}
                d = a.get('data', {})
                key = json.dumps({k: v for k, v in d.items() if not k.startswith('_') and isinstance(v, str) and len(v) < 30}, ensure_ascii=False)
                sub[key] += 1; sub_ex.setdefault(key, po['link'])
        s = sum(1 for w in WANT if w in names)
        score.append((s, len(raw), po['id'], po['link'], po['status'], sorted(n for n in names if n in WANT)))
    print('== nvx/blockquote-block attrs (scalar ngắn)')
    for k, v in sub.most_common(30): print(v, k, sub_ex[k])
    score.sort(reverse=True)
    print('== top bài nhiều loại block')
    for s in score[:8]: print(s[0], s[2], s[3], s[4], s[5])
    json.dump({'sub': dict(sub), 'sub_ex': sub_ex, 'top': score[:8]}, open(OUT + 'p0_scan.json', 'w'), ensure_ascii=False, indent=1)
    browser.close()
