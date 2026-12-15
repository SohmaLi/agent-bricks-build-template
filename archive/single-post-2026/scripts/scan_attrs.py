import sys, json, re, collections
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
base = _get_config('WP_URL').rstrip('/')
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = new_wp_page(browser, 1440, 900)
    goto_settled(page, base + '/wp-admin/edit.php')
    data = page.evaluate("""async () => {
      const nonce = await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
      const h={headers:{'X-WP-Nonce':nonce}};
      let all=[]; for (const pg of [1,2,3]) all=all.concat(await (await fetch('/wp-json/wp/v2/posts?context=edit&per_page=50&page='+pg+'&_fields=id,link,content',h)).json());
      const plugins = await (await fetch('/wp-json/wp/v2/plugins?_fields=plugin,name,status,version',h)).json();
      const types = await (await fetch('/wp-json/wp/v2/block-types?_fields=name,title,attributes',h)).json();
      return {all, plugins, types};
    }""")
    posts = data['all']
    print('== plugins active:')
    for pl in data['plugins']:
        if pl.get('status') == 'active': print('  ', pl['name'], pl['version'], pl['plugin'])
    print('== block types nvx/vnx:')
    for t in data['types']:
        if t['name'].split('/')[0] in ('nvx','vnx','loos-hcb','rank-math'):
            print('  ', t['name'], '|', t.get('title'), '| attrs:', list((t.get('attributes') or {}).keys())[:15])
    attrs = collections.defaultdict(collections.Counter)
    sample = {}
    for po in posts:
        raw = po['content']['raw']
        for m in re.finditer(r'<!-- wp:((?:nvx|vnx|core/block|block)[a-z0-9/_-]*)\s+(\{.*?\})\s*/?-->', raw):
            name, js = m.group(1), m.group(2)
            try: a = json.loads(js)
            except Exception: continue
            for k, v in a.items():
                if k in ('type','style','variant','blockType','ref','layout','color','theme','kind','icon'):
                    attrs[name][f'{k}={v}'] += 1
                else: attrs[name][k] += 1
            sample.setdefault(name, (po['link'], js[:300]))
    for n, c in attrs.items():
        print('==', n, dict(c.most_common(25)))
        print('   sample:', sample[n])
    # rendered HTML of a few nvx blocks via first post with them
    first = posts[0]['content']['raw'][:1500]
    print('== first post raw head:\n', first)
    page.context.close()
