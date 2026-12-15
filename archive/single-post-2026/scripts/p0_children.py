import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    pg.set_content(open('../scratch/sp2026/p0/sample.html').read())
    r = pg.evaluate("""() => { const root = document.querySelector('#ftwp-postcontent'); const c = {}, ex = {};
      for (const ch of root.children) { const k = ch.tagName.toLowerCase() + '.' + [...ch.classList].join('.');
        c[k] = (c[k]||0)+1; if(!ex[k]) ex[k] = ch.outerHTML.slice(0, 900); }
      return {c, ex}; }""")
    for k, v in sorted(r['c'].items(), key=lambda x: -x[1]): print(v, k)
    print('-----')
    for k, v in r['ex'].items():
        if not k.split('.')[0] in ('p', 'h2', 'h3', 'h4', 'ul', 'ol'): print('###', k, '\n', v, '\n')
    b.close()
