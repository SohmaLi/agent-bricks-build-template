import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
sel, props = sys.argv[1], sys.argv[2].split(',')
w = int(sys.argv[3]) if len(sys.argv) > 3 else 375
with sync_playwright() as p:
    br = p.chromium.launch(); pg = new_wp_page(br, w, 900)
    goto_settled(pg, f'{BASE}/?post_type=bricks_template&p=494683')
    print(json.dumps(pg.evaluate("""([sel, props]) => { const el=document.querySelector(sel); const out=[];
      for (const sh of document.styleSheets) { let rules; try { rules = sh.cssRules } catch(e) { continue }
        const walk = (rs, media) => { for (const r of rs) { if (r.cssRules && r.media) { if (window.matchMedia(r.media.mediaText).matches) walk(r.cssRules, r.media.mediaText); continue }
          if (r.cssRules && !r.selectorText) { walk(r.cssRules, media); continue }
          if (r.selectorText && el.matches(r.selectorText)) { const d = props.filter(p => r.style.getPropertyValue(p)).map(p => p+':'+r.style.getPropertyValue(p)+(r.style.getPropertyPriority(p)?'!':'')); if (d.length) out.push([(sh.href||'inline').split('/').pop(), media||'', r.selectorText.slice(0,90), d.join('; ')]) } } };
        walk(rules, '') }
      const cs = getComputedStyle(el); return {rules: out, computed: props.map(p => p+'='+cs.getPropertyValue(p))} }""", [sel, props]), ensure_ascii=False, indent=1))
    br.close()
