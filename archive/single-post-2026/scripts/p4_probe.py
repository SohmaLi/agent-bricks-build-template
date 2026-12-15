"""P4 probe — body sau bài: kiểm duyệt/chia sẻ, đánh giá, tác giả, bình luận. Chạy từ todo/."""
import sys, json
sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
from lib.wp_login import new_wp_page, goto_settled, settle
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
url = sys.argv[1] if len(sys.argv) > 1 else f'{BASE}/?p=494681&preview=true'
G = '../scratch/g3/'
M = r"""() => { const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
 const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [Math.round(b.x),Math.round(b.y+scrollY),Math.round(b.width),Math.round(b.height)]};
 const cs=(e,...p)=>{if(!e)return null;const c=getComputedStyle(e);return p.map(k=>c[k]).join(' | ')};
 return {
  sw:document.documentElement.scrollWidth, vw:innerWidth,
  review:r(q('.sp26-review')), reviewIn:r(q('.sp26-review__in')), team:r(q('.sp26-review__team')), aside:r(q('.sp26-review__aside')),
  reviewers:qa('.sp26-reviewer').map(e=>({box:r(e), name:(e.querySelector('a')||{}).textContent, href:(e.querySelector('a')||{href:null}).href, tip:(e.querySelector('.sp26-reviewer__tip')||{}).textContent})),
  label:cs(q('.sp26-review__label'),'fontSize','lineHeight','color'),
  rname:cs(q('.sp26-reviewer__name a'),'fontSize','fontWeight','color','textDecorationLine'),
  gnews:r(q('.sp26-gnews')), gnewsCs:cs(q('.sp26-gnews'),'padding','backgroundColor','borderRadius'), gnewsHref:(q('.sp26-gnews')||{}).href,
  share:qa('.sp26-sharebar__link').map(a=>[r(a), a.href]),
  eval:r(q('.sp26-eval')), evalBox:r(q('.sp26-eval__box')), evalBoxCs:cs(q('.sp26-eval__box'),'padding','backgroundColor','borderRadius'),
  evalTitle:cs(q('.sp26-eval__title'),'fontSize','lineHeight','fontWeight','color','textAlign'),
  items:qa('.sp26-eval__item').map(e=>({box:r(e), tag:e.tagName, star:e.dataset.star, emoji:r(e.querySelector('img')), label:e.innerText.trim(), check:cs(e.querySelector('.sp26-eval__check'),'display')})),
  itemCs:cs(q('.sp26-eval__item'),'padding','backgroundColor','borderRadius','borderTopWidth'),
  labelCs:cs(q('.sp26-eval__label'),'fontSize','lineHeight','color'),
  author:r(q('.sp26-abox')), card:r(q('.sp26-abox__card')), cardCs:cs(q('.sp26-abox__card'),'padding','borderTopColor','borderTopWidth','borderRadius'),
  avatar:r(q('.sp26-abox__avatar img')||q('img.sp26-abox__avatar')), avatarSrc:((q('.sp26-abox__avatar img')||q('img.sp26-abox__avatar'))||{}).src,
  name:[(q('.sp26-abox__name')||{}).innerText, cs(q('.sp26-abox__name'),'fontSize','lineHeight','fontWeight','color')],
  role:[(q('.sp26-abox__role')||{}).innerText, cs(q('.sp26-abox__role'),'fontSize','lineHeight','fontWeight','color')],
  social:qa('.sp26-abox__soc').map(a=>[r(a), a.getAttribute('href'), a.target]),
  bio:[r(q('.sp26-abox__bio')), ((q('.sp26-abox__bio')||{}).innerText||'').slice(0,80), cs(q('.sp26-abox__bio'),'fontSize','lineHeight','color','textAlign','paddingTop')],
  more:[r(q('.sp26-abox__more')), (q('.sp26-abox__more a')||{}).href],
  comments:r(q('.sp26-comments')), wpdiscuz:!!q('#wpdcom'), commentsH:r(q('#comments')),
 } }"""
res = {}
with sync_playwright() as p:
    br = p.chromium.launch()
    for k, (w, h) in {'desktop': (1440, 900), 'tablet': (768, 1024), 'mobile': (375, 812)}.items():
        pg = new_wp_page(br, w, h)
        goto_settled(pg, url)
        pg.add_style_tag(content='#wpadminbar{display:none!important} html{margin-top:0!important}')
        d = pg.evaluate(M)
        # chụp từng khối (cuộn tới, ẩn header sticky để không che)
        pg.add_style_tag(content='#brx-header{visibility:hidden!important} .sp26-layout__aside{visibility:hidden!important}')
        for sel, name in (('.sp26-review', 'review'), ('.sp26-eval', 'eval'), ('.sp26-abox', 'author')):
            loc = pg.locator(sel).first
            if loc.count():
                loc.scroll_into_view_if_needed(); settle(pg)
                loc.screenshot(path=G + f'body-{name}-{k}.png')
        # hover tooltip người kiểm duyệt đầu tiên
        rv = pg.locator('.sp26-reviewer').first
        if rv.count():
            rv.hover(); pg.wait_for_timeout(250)
            d['tipBox'] = pg.evaluate("() => { const t=document.querySelector('.sp26-reviewer__tip'); const b=t.getBoundingClientRect(); return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height), getComputedStyle(t).opacity] }")
            pg.locator('.sp26-review').first.screenshot(path=G + f'body-review-hover-{k}.png')
        pg.locator('.sp26-comments').first.scroll_into_view_if_needed(); settle(pg)
        pg.screenshot(path=G + f'body-comments-{k}.png')
        res[k] = d
        pg.context.close()
    br.close()
json.dump(res, open('../scratch/sp2026/p4_probe.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False)[:200])
