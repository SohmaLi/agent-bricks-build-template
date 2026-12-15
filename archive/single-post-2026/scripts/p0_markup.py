import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
base = _get_config('WP_URL').rstrip('/')
O = '../scratch/sp2026/p0/'
with sync_playwright() as p:
    b = p.chromium.launch()
    # demo (public)
    for vp, (w, h) in {'d': (1440, 900), 'm': (390, 844)}.items():
        ctx = b.new_context(viewport={'width': w, 'height': h}); pg = ctx.new_page()
        try:
            pg.goto('https://blog-vps-2026.kieutrantt08.chatgpt.site/', wait_until='networkidle', timeout=60000)
            pg.screenshot(path=O + f'demo-{vp}.png', full_page=True)
            if vp == 'd':
                info = pg.evaluate("""() => ({
                  title: document.title,
                  scripts: [...document.scripts].map(s=>s.src||s.textContent.slice(0,300)),
                  classes: [...new Set([...document.querySelectorAll('[class]')].flatMap(e=>[...e.classList]))].slice(0,300),
                  html: document.body.innerHTML.length})""")
                json.dump(info, open(O + 'demo-info.json', 'w'), ensure_ascii=False, indent=1)
                open(O + 'demo.html', 'w').write(pg.content())
        except Exception as e: print('demo err', e)
        ctx.close()
    # stag sample post
    page = new_wp_page(b, 1440, 900)
    goto_settled(page, base + '/hosting-tot-nhat/')
    res = page.evaluate("""() => {
      const pc = document.querySelector('.brxe-post-content');
      const out = {};
      const pick = (sel, n=2) => [...pc.querySelectorAll(sel)].slice(0,n).map(e=>e.outerHTML.slice(0,1500));
      out.pcClass = pc.className; out.pcId = pc.id;
      out.children = [...pc.children].map(c => c.tagName + '.' + [...c.classList].join('.') + (c.id?'#'+c.id:'')).slice(0,400);
      return out;
    }""")
    json.dump(res, open(O + 'sample-children.json', 'w'), ensure_ascii=False, indent=1)
    open(O + 'sample.html', 'w').write(page.evaluate("document.querySelector('.brxe-post-content').outerHTML"))
    page.screenshot(path=O + 'sample-v4.png', full_page=True)
    page.context.close(); b.close()
