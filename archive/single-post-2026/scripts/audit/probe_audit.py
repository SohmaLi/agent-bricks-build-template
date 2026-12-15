import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
URL = f'{BASE}/?p=492486&preview=true'
STATIC = """() => {
 const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
 const vis=e=>!!e && e.getClientRects().length>0 && getComputedStyle(e).visibility!=='hidden';
 const art=q('.sp26-article');
 return {
  h1: qa('h1').length,
  progress: !!q('.sp26-progress progress, .sp26-progress .brxe-post-reading-progress-bar, .sp26-progress'),
  breadcrumb: vis(q('.sp26-breadcrumb')),
  share_toggle: vis(q('.sp26-share__toggle')), share_links: qa('.sp26-share__list a').length,
  reviewed_badge: vis(q('.sp26-reviewed')), reviewer_tip: !!q('.sp26-tip'),
  meta_author: (q('.sp26-meta__author')||{}).textContent?.trim().slice(0,40),
  kk_header: (q('.sp26-meta__rating')||{}).innerHTML?.length,
  toc_items: qa('.sp26-toc li, .sp26-toc .tocbot-link, .sp26-toc a').length,
  toc_lvl2: qa('.sp26-toc li li, .sp26-toc .toc-list .toc-list a').length,
  next_card: vis(q('.sp26-next')), next_title: (q('.sp26-next__title')||{}).textContent?.trim().slice(0,50),
  sapo_first_p: art && art.querySelector('p') ? getComputedStyle(art.querySelector('p')).fontSize : null,
  h2: art?.querySelectorAll('h2').length, h3: art?.querySelectorAll('h3').length,
  ol: art?.querySelectorAll('ol').length, nested_ul: art?.querySelectorAll('li ul, li ol').length,
  img: art?.querySelectorAll('figure.wp-block-image img').length, figcaption: art?.querySelectorAll('figcaption').length,
  tables: art?.querySelectorAll('table').length,
  keypoints: qa('.sp26-article [class*=key-points], .sp26-article [class*=gbrx]').length,
  bq_warning: qa('.sp26-article [class*=warning]').length, bq_urls: qa('.sp26-article [class*=url]').length,
  featured: qa('.sp26-article [class*=featured]').length,
  compare: qa('.sp26-article [class*=compare]').length,
  faq: qa('.sp26-article .rank-math-faq-item, .sp26-article #rank-math-faq').length,
  code_block: qa('.sp26-article pre').length, inline_code: qa('.sp26-article p code, .sp26-article li code').length,
  copy_btn: qa('.sp26-article [class*=copy]').length,
  video: qa('.sp26-article iframe, .sp26-article .wp-block-embed').length,
  gb_cta: qa('.sp26-article [class*=brxe-] a[href="#"]').length,
  tag: vis(q('.sp26-body .brxe-post-taxonomy, .sp26-tags')),
  eval_items: qa('.sp26-eval__item').length,
  abox: vis(q('.sp26-abox')), abox_role: (q('.sp26-abox__role')||{}).textContent?.trim().slice(0,40), abox_soc: qa('.sp26-abox__soc a, .sp26-abox__social a').length,
  review: vis(q('.sp26-review')), gnews: vis(q('.sp26-gnews')),
  comments: !!q('#wpdcom, .wpdiscuz_top_clearing, #comments'),
  related_cards: qa('.sp26-rcard').length,
  btt: !!q('.sp26-btt, [class*=back-to-top], .brxe-back-to-top'),
  popups: qa('.brx-popup').map(p=>p.dataset.popupId+(p.classList.contains('hide')?':hide':':open')),
  sw: document.documentElement.scrollWidth,
 };}"""
out = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for vp,(w,h) in {'d':(1440,900),'m':(390,844)}.items():
        pg = new_wp_page(br, w, h); goto_settled(pg, URL)
        r = pg.evaluate(STATIC)
        # progress + TOC active after scroll
        pg.evaluate("window.scrollTo(0, document.body.scrollHeight*0.4)"); settle(pg)
        r['after_scroll'] = pg.evaluate("""() => ({
          prog: (()=>{const e=document.querySelector('.sp26-progress progress'); return e? e.value : (document.querySelector('.sp26-progress [style*=width]')||{}).style?.width})(),
          toc_active: [...document.querySelectorAll('.sp26-toc .is-active-link, .sp26-toc .is-active-li, .sp26-toc .active')].map(e=>e.textContent.trim().slice(0,30)).slice(0,2)})""")
        if vp=='d':
            # share dropdown
            pg.evaluate("window.scrollTo(0,0)"); settle(pg)
            try:
                pg.click('.sp26-share__toggle'); settle(pg)
                r['share_open'] = pg.evaluate("()=>{const l=document.querySelector('.sp26-share__list');return l&&getComputedStyle(l).display!=='none'&&getComputedStyle(l).visibility!=='hidden'&&getComputedStyle(l).opacity!=='0'}")
                pg.keyboard.press('Escape'); pg.mouse.click(5,5); settle(pg)
            except Exception as e: r['share_open']='ERR '+str(e)[:80]
            # popup: open, focus trap, Esc, backdrop
            try:
                it = pg.locator('.sp26-eval__item').first; it.scroll_into_view_if_needed(); it.click(); settle(pg)
                pop = "document.querySelector('.brx-popup:not(.hide)')"
                r['popup_open'] = pg.evaluate(f"()=>{{const p={pop};return p?p.dataset.popupId:null}}")
                inside=[]
                for i in range(12):
                    pg.keyboard.press('Tab')
                    inside.append(pg.evaluate(f"()=>{{const p={pop};return !!p && p.contains(document.activeElement)}}"))
                r['focus_trap_tabs_inside'] = f"{sum(inside)}/12"
                pg.keyboard.press('Escape'); settle(pg)
                r['esc_closes'] = pg.evaluate(f"()=>!{pop}")
                it.click(); settle(pg)
                pg.mouse.click(10, 450); settle(pg)
                r['backdrop_closes'] = pg.evaluate(f"()=>!{pop}")
            except Exception as e: r['popup']='ERR '+str(e)[:120]
            # next-card hover & reviewer hover
            try:
                pg.hover('.sp26-reviewed'); settle(pg)
                r['reviewer_tip_on_hover'] = pg.evaluate("()=>{const t=document.querySelector('.sp26-tip');return t?getComputedStyle(t).opacity+'/'+getComputedStyle(t).visibility:null}")
            except Exception as e: r['reviewer_hover']='ERR '+str(e)[:80]
        out[vp]=r; pg.context.close()
    br.close()
print(json.dumps(out, ensure_ascii=False, indent=1))
