"""Quét markup Gutenberg của bài viết trên site (block + className) để chốt CSS thân bài."""
import sys, json, re, collections
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
base = _get_config('WP_URL').rstrip('/')
OUT = '../scratch/sp2026/'
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = new_wp_page(browser, 1440, 900)
    goto_settled(page, base + '/wp-admin/edit.php')
    data = page.evaluate("""async () => {
      const nonce = (window.wpApiSettings && wpApiSettings.nonce) || await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      let all = [];
      for (const pg of [1,2,3]) {
        const r = await fetch('/wp-json/wp/v2/posts?context=edit&per_page=50&page='+pg+'&_fields=id,link,content,categories', {headers:{'X-WP-Nonce':nonce}});
        if (!r.ok) return {err: r.status, nonce: !!nonce, got: all.length, data: all};
        all = all.concat(await r.json());
      }
      return {data: all};
    }""")
    if 'err' in data: print('ERR', data['err'], data['nonce'], data['got'])
    posts = data['data']
    blocks = collections.Counter(); cls = collections.Counter(); per_post = collections.Counter()
    gb_examples = {}
    for po in posts:
        raw = po['content']['raw']
        seen = set()
        for m in re.finditer(r'<!-- wp:([a-z0-9/_-]+)(\s+(\{.*?\}))?\s*/?-->', raw):
            name = m.group(1); blocks[name] += 1; seen.add(name)
            if m.group(3):
                for c in re.findall(r'"className":"([^"]+)"', m.group(3)):
                    for t in c.split(): cls[name + ' .' + t] += 1
            if name.startswith('default/gutenb') and name not in gb_examples: gb_examples[name] = po['link']
        for n in seen: per_post[n] += 1
        for t in re.findall(r'class="([^"]+)"', raw):
            for c in t.split():
                if not c.startswith('wp-') and not c.startswith('has-'): cls['html .' + c] += 1
    print('posts scanned:', len(posts))
    print('== blocks (count / so bài có)')
    for k, v in blocks.most_common(60): print(f'{v:6} {per_post[k]:4}  {k}')
    print('== className / class tuỳ biến (top 70)')
    for k, v in cls.most_common(70): print(f'{v:6}  {k}')
    json.dump({'gb_examples': gb_examples}, open(OUT + 'scan_gb_examples.json', 'w'), ensure_ascii=False, indent=1)
    page.context.close()
