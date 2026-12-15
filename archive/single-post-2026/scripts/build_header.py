#!/usr/bin/env python3
"""SinglePost 2026 — header bài (template 494683). Chạy từ todo/:
../.venv/bin/python ../scratch/sp2026/build_header.py
Figma: desktop 1470:45975 · tablet 1470:51912 · mobile 1470:50574 · tooltip kiểm duyệt 162:8742 · share-dropdown 924:35198
Dữ liệu động lấy theo cách V4 (275381): breadcrumb Rank Math, {post_title}, {author_*}, {post_date}, {post_modified},
[vnx_reading_time], [post-views], kk Star qua [esi kkstarratings ...] (giữ nguyên như V4).
"""
import sys, json
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing

A = 'http://localhost:3845/assets/'
SVG = {
    'chevron': A + 'aba584929b004e806599b5bf31428268e4813bbb.svg',
    'badge': A + '74aa7e2ea4de6e4c7f90ec306646fc815c66d9ec.svg',
    'badge_h': A + 'e8008464a647f4c910d264a600be9e0cd32af7c3.svg',
    'tip': A + '9e51117fc3622d957e12b2a2aba14240c06e985a.svg',
    'calendar': A + '3b9a52fa7f5d40d4ed952e484c4776237be49172.svg',
    'refresh': A + 'cc1a96053964335fcb29299784acca771e0656ed.svg',
    'timer': A + '9cdbe835100b284572608cf3d7ba743134303303.svg',
    'eye': A + 'e3e0bad8513c63ffcf4fbf0d5e379bb866b219f2.svg',
    'share': A + '7230972152aed4ace954f064e7dd0702dac47097.svg',
}
GRAVATAR = 'https://secure.gravatar.com/avatar/?s=48&d=mp'
NO_PAD = spacing(all_='0')

b = B()


def icon_img(parent, key, cls, size=16, alt=''):
    return b.el('image', parent, label=f'icon {key}', settings={
        'image': {'external': True, 'url': SVG[key], 'size': 'full'},
        'altText': alt, '_width': f'{size}px', '_height': f'{size}px',
        '_cssClasses': cls,
    })


sec = b.el('section', '0', label='Header bài viết', tag='div', settings={
    '_padding': spacing(top='32px', right='0', bottom='0', left='0'),
    '_padding:tablet_portrait': spacing(top='28px', right='0', bottom='0', left='0'),
    '_padding:mobile_portrait': spacing(top='24px', right='0', bottom='0', left='0'),
    '_cssClasses': 'sp26-head',
})
wrap = b.container(sec, label='Khung header', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD,
    '_alignItems': 'stretch', '_cssClasses': 'sp26-head__wrap',
})

# ── Breadcrumb (Rank Math, như V4 xgyrcd) — CSS ẩn mục cuối (tên bài) + đổi ">" thành chevron
b.el('shortcode', wrap, label='Breadcrumb (Rank Math)', settings={
    'shortcode': '[rank_math_breadcrumb]', '_cssClasses': 'sp26-breadcrumb'})

# ── H1 duy nhất của trang
b.heading(wrap, '{post_title}', tag='h1', label='Tiêu đề bài (H1)',
          settings={'_cssClasses': 'sp26-title'})

# ── Metadata (grid: desktop/tablet "a r"/"l s"; mobile "a a"/"l l"/"r s" + hộp nền)
meta = b.block(wrap, label='Metadata', extra={'_cssClasses': 'sp26-meta'})

# a — tác giả · chấm · đã kiểm duyệt
au = b.block(meta, direction='row', align='center', column_gap='12px', row_gap='4px',
             label='Tác giả + kiểm duyệt', extra={'_cssClasses': 'sp26-meta__author'})
who = b.block(au, direction='row', align='center', column_gap='12px', label='Tác giả',
              extra={'_cssClasses': 'sp26-author', '_width': 'auto'})
b.el('image', who, label='Avatar tác giả', settings={
    'image': {'useDynamicData': '{author_avatar}', 'size': 'thumbnail', 'url': GRAVATAR},
    'altText': '{author_name}',
    'link': {'type': 'external', 'url': '{author_archive_url}'},
    '_width': '24px', '_height': '24px', '_objectFit': 'cover',
    '_border': {'radius': {'top': '999px', 'right': '999px', 'bottom': '999px', 'left': '999px'}},
    '_cssClasses': 'sp26-author__avatar',
})
b.text(who, '<a href="{author_archive_url}">{author_name}</a>', label='Tên tác giả',
       settings={'_cssClasses': 'sp26-author__name'})
b.block(au, display='block', label='Chấm', extra={'_cssClasses': 'sp26-meta__dot'})

rv = b.block(au, direction='row', align='center', column_gap='8px', label='Đã kiểm duyệt (hover: tooltip)',
             extra={'_cssClasses': 'sp26-reviewed', '_width': 'auto',
                    '_attributes': [{'id': rid(), 'name': 'tabindex', 'value': '0'}]})
b.text(rv, 'Đã kiểm duyệt nội dung', label='Đã kiểm duyệt', settings={'_cssClasses': 'sp26-reviewed__text'})
icon_img(rv, 'badge', 'sp26-reviewed__icon')
icon_img(rv, 'badge_h', 'sp26-reviewed__icon sp26-reviewed__icon--hover')
tip = b.block(rv, direction='column', align='center', label='Tooltip quy trình',
              extra={'_cssClasses': 'sp26-tip', '_attributes': [{'id': rid(), 'name': 'role', 'value': 'tooltip'}]})
b.text(tip, 'Các chuyên gia của chúng tôi đã xem xét bài viết này để đảm bảo đáp ứng tiêu chuẩn cao nhất '
            'về thông tin và hướng dẫn chính xác. Tìm hiểu thêm về '
            '<a href="{site_url}/quy-trinh-san-xuat-noi-dung-tai-vietnix/">Quy trình sản xuất nội dung</a>'
            ' của chúng tôi.', label='Nội dung tooltip', settings={'_cssClasses': 'sp26-tip__box'})
icon_img(tip, 'tip', 'sp26-tip__arrow', size=16)

# r — kk Star (giữ nguyên shortcode V4)
rt = b.block(meta, direction='row', align='center', label='Đánh giá kk Star',
             extra={'_cssClasses': 'sp26-meta__rating', '_width': 'auto'})
# Bài đã publish: ESI như V4 (cache riêng). Bài nháp/preview: ESI trả rỗng → dùng shortcode thường.
b.el('shortcode', rt, label='kk Star — bài đã publish (ESI như V4)', settings={
    'shortcode': '[esi kkstarratings cache="private" ttl="3"]\n',
    '_conditions': [[{'id': 'kkpub1', 'key': 'post_status', 'compare': '==', 'value': 'publish'}]]})
b.el('shortcode', rt, label='kk Star — bài chưa publish (nháp/preview, không ESI)', settings={
    'shortcode': '[kkstarratings]\n',
    '_conditions': [[{'id': 'kkdrf1', 'key': 'post_status', 'compare': '!=', 'value': 'publish'}]]})

# l — ngày đăng | cập nhật | thời gian đọc | lượt xem
lst = b.block(meta, direction='row', align='center', label='Ngày / đọc / lượt xem',
              extra={'_cssClasses': 'sp26-meta__list', '_flexWrap': 'wrap'})
ITEMS = [
    ('calendar', 'text', '<span class="sp26-lbl">Ngày đăng: </span>{post_date}', 'Ngày đăng'),
    ('refresh', 'text', '<span class="sp26-lbl">Cập nhật: </span>{post_modified}', 'Cập nhật'),
    ('timer', 'shortcode', '[vnx_reading_time rule="220"]phút[/vnx_reading_time]<span class="sp26-lbl"> đọc</span>', 'Thời gian đọc'),
    ('eye', 'shortcode', '[post-views]<span class="sp26-lbl"> Lượt xem</span>', 'Lượt xem'),
]
for key, kind, val, lbl in ITEMS:
    it = b.block(lst, direction='row', align='center', label=lbl,
                 extra={'_cssClasses': 'sp26-meta__item', '_width': 'auto', '_flexWrap': 'nowrap'})
    icon_img(it, key, 'sp26-meta__icon')
    if kind == 'text':
        b.text(it, val, label=lbl, settings={'_cssClasses': 'sp26-meta__val'})
    else:
        b.el('shortcode', it, label=lbl, settings={'shortcode': val, '_cssClasses': 'sp26-meta__val'})

# s — chia sẻ (desktop: "Chia sẻ" + 3 icon; ≤991: nút share mở menu — J7)
sh = b.block(meta, direction='row', align='center', justify='flex-end', column_gap='12px',
             label='Chia sẻ', extra={'_cssClasses': 'sp26-share', '_width': 'auto', '_flexWrap': 'nowrap'})
b.text(sh, 'Chia sẻ', label='Nhãn chia sẻ', settings={'_cssClasses': 'sp26-share__label'})
tg = b.block(sh, display='flex', label='Nút mở menu chia sẻ (≤991)', tag='custom', extra={
    'customTag': 'button', '_cssClasses': 'sp26-share__toggle', '_width': 'auto',
    '_attributes': [{'id': rid(), 'name': 'type', 'value': 'button'},
                    {'id': rid(), 'name': 'aria-label', 'value': 'Chia sẻ bài viết'},
                    {'id': rid(), 'name': 'aria-expanded', 'value': 'false'}]})
icon_img(tg, 'share', 'sp26-share__icon')
TRANSP = {'hex': '#ff0000', 'rgb': 'rgba(255, 0, 0, 0)', 'hsl': 'hsla(0, 100%, 50%, 0)'}
b.el('post-sharing', sh, label='Nút chia sẻ (fb/X/LinkedIn)', settings={
    'items': [
        {'id': rid(), 'service': 'facebook', 'icon': {'library': 'fontawesomeBrands', 'icon': 'fab fa-facebook'},
         'color': {'hex': '#9ca3af'}, 'background': TRANSP},
        {'id': rid(), 'service': 'twitter', 'icon': {'library': 'fontawesomeBrands', 'icon': 'fab fa-x-twitter'},
         'color': {'hex': '#9ca3af'}, 'background': TRANSP},
        {'id': rid(), 'service': 'linkedin', 'icon': {'library': 'fontawesomeBrands', 'icon': 'fab fa-linkedin'},
         'color': {'hex': '#9ca3af'}, 'background': TRANSP},
    ],
    '_cssClasses': 'sp26-share__list',
})

# ── Divider (48 / 44 / 40, line #f1f5f9)
b.block(wrap, display='block', label='Divider', extra={'_cssClasses': 'sp26-head__divider'})

# ── J7: mở/đóng menu chia sẻ
J7 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Header: mở/đóng menu chia sẻ ở màn <=991px (Figma share-dropdown 924:35198).
   Bấm nút .sp26-share__toggle -> bật class is-open trên .sp26-share (CSS hiện menu).
   Bấm ra ngoài menu hoặc phím Esc -> đóng. Event delegation trên document nên không phụ thuộc thời điểm DOM sẵn sàng. */
(function () {
  if (window.sp26ShareInit) return;
  window.sp26ShareInit = true;
  function closeAll(keep) {
    document.querySelectorAll('.sp26-share.is-open').forEach(function (box) {
      if (box === keep) return;
      box.classList.remove('is-open');
      var t = box.querySelector('.sp26-share__toggle');
      if (t) t.setAttribute('aria-expanded', 'false');
    });
  }
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('.sp26-share__toggle');
    if (btn) {
      e.preventDefault();
      var box = btn.closest('.sp26-share');
      var open = !box.classList.contains('is-open');
      closeAll(box);
      box.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      return;
    }
    if (!e.target.closest('.sp26-share__list')) closeAll(null);
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(null); });
})();
</script>'''
b.el('code', '0', label='JS – Chia sẻ: mở/đóng menu chia sẻ (≤991)', settings={
    'javascriptCode': J7, 'executeCode': True, '_display': 'none'})

# ── CSS (scope theo id section)
S = '#brxe-' + sec
css = '''
%S .sp26-head__wrap{gap:0}
%S .sp26-breadcrumb .rank-math-breadcrumb p{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0;font-size:14px;line-height:20px;font-weight:500;color:#6b7280}
%S .sp26-breadcrumb a{color:#6b7280;text-decoration:none}
%S .sp26-breadcrumb a:hover{color:#0071e5}
%S .sp26-breadcrumb .separator{display:block;width:16px;height:16px;font-size:0;line-height:0;background:url(%CHEV) center/16px 16px no-repeat}
%S .sp26-breadcrumb .last,%S .sp26-breadcrumb .separator:has(+ .last){display:none}
%S .sp26-title{margin:0;padding:24px 0 16px;max-width:872px;font-size:36px;line-height:48px;font-weight:700;letter-spacing:-0.29px;color:#1f2937}
%S .sp26-meta{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:"a r" "l s";align-items:center;column-gap:16px;row-gap:8px;max-width:872px;padding-top:12px}
%S .sp26-meta__author{grid-area:a;flex-wrap:wrap;min-width:0}
%S .sp26-author__name{font-size:15px;line-height:22px;font-weight:600;color:#1f2937;white-space:nowrap}
%S .sp26-author__name a{color:inherit;text-decoration:none}
%S .sp26-author__name a:hover{color:#0071e5}
%S .sp26-author__avatar{flex:none;display:block;width:24px;height:24px;border-radius:50%;overflow:hidden}
%S .sp26-author__avatar img,%S img.sp26-author__avatar{display:block;width:24px;height:24px;max-width:none;object-fit:cover;border-radius:50%;overflow:hidden}
%S .sp26-meta__dot{width:5.37px;height:5.37px;border-radius:50%;background:#9ca3af;flex:none}
%S .sp26-reviewed{position:relative;cursor:help;outline:none;flex-wrap:nowrap}
%S .sp26-reviewed__text{font-size:14px;line-height:21px;color:#16a34a;white-space:nowrap;transition:color .15s}
%S .sp26-reviewed__icon{flex:none;display:block}
%S .sp26-reviewed__icon--hover{display:none}
%S .sp26-reviewed:hover .sp26-reviewed__text,%S .sp26-reviewed:focus-within .sp26-reviewed__text{color:#15803d}
%S .sp26-reviewed:hover .sp26-reviewed__icon,%S .sp26-reviewed:focus-within .sp26-reviewed__icon{display:none}
%S .sp26-reviewed:hover .sp26-reviewed__icon--hover,%S .sp26-reviewed:focus-within .sp26-reviewed__icon--hover{display:block}
%S .sp26-tip{position:absolute;bottom:20px;left:calc(50% - 35px);transform:translateX(-50%);width:334px;max-width:calc(100vw - 32px);z-index:30;filter:drop-shadow(0 12px 8px rgba(10,13,18,.08)) drop-shadow(0 4px 3px rgba(10,13,18,.03));opacity:0;visibility:hidden;pointer-events:none;transition:opacity .15s,visibility .15s}
%S .sp26-reviewed:hover .sp26-tip,%S .sp26-reviewed:focus-within .sp26-tip{opacity:1;visibility:visible;pointer-events:auto}
%S .sp26-tip__box{width:100%;background:#fff;border:1px solid #e2e8f0;border-radius:8px;padding:12px 16px;font-size:15px;line-height:22px;color:#1f2937;cursor:auto}
%S .sp26-tip__box a{color:#0071e5;text-decoration:underline}
%S .sp26-tip__arrow{display:block;width:16px;height:8.51px;margin-top:-2.51px;flex:none}
%S .sp26-meta__rating{grid-area:r;justify-self:end}
%S .sp26-meta__rating .brxe-shortcode{display:flex;align-items:center}
%S .sp26-meta__rating .kk-star-ratings{display:flex;align-items:center;gap:8px;margin:0}
%S .sp26-meta__rating .kksr-legend{margin:0;padding:0;font-size:14px!important;line-height:20px;color:#4b5563;white-space:nowrap;opacity:1}
%S .sp26-meta__list{grid-area:l;column-gap:12px;row-gap:4px;min-width:0}
%S .sp26-meta__item{column-gap:12px;font-size:14px;line-height:21px;color:#6b7280}
%S .sp26-meta__item:not(:last-child)::after{content:"";flex:none;width:1px;height:12px;background:rgba(31,41,55,.3)}
%S .sp26-meta__icon{display:none;flex:none}
%S .sp26-meta__val{font-size:inherit;line-height:inherit;color:inherit;white-space:nowrap}
%S .sp26-meta__val .post-views,%S .sp26-meta__val .post-views-count{display:inline;margin:0;padding:0;font:inherit;color:inherit}
%S .sp26-share{grid-area:s;position:relative}
%S .sp26-share__label{font-size:14px;line-height:21px;color:#6b7280;white-space:nowrap}
%S .sp26-share__toggle{display:none;align-items:center;justify-content:center;width:24px;height:24px;padding:0;margin:0;border:0;border-radius:4px;background:none;cursor:pointer}
%S .sp26-share__toggle img{display:block;width:16px;height:16px}
%S .sp26-share.is-open .sp26-share__toggle{background:#eff6ff}
%S .sp26-share__list{display:flex;flex-wrap:nowrap;align-items:center;gap:8px;margin:0;padding:0;list-style:none}
%S .sp26-share__list li{width:auto!important;height:auto!important;min-width:0;margin:0!important;padding:0;border:0;background:none!important}
%S .sp26-share__list a{display:flex;align-items:center;justify-content:center;width:24px;height:24px;padding:0;border-radius:0;color:#9ca3af!important;text-decoration:none;transition:color .15s}
%S .sp26-share__list a.twitter{width:18px}
%S .sp26-share__list a i{font-size:24px;line-height:1}
%S .sp26-share__list a.twitter i{font-size:18px}
%S .sp26-share__list a:hover{color:#0071e5!important}
%S .sp26-head__divider{width:100%;height:1px;margin:23.5px 0;background:#f1f5f9}
'''
tab = '''
%S .sp26-title{max-width:none;padding:22px 0 14px;font-size:32px;line-height:42px;font-weight:600}
%S .sp26-meta{max-width:none;padding-top:10px;row-gap:14px}
%S .sp26-meta__author{column-gap:10px}
%S .sp26-meta__list{column-gap:10px}
%S .sp26-meta__item{column-gap:10px;line-height:18px}
%S .sp26-share__label{display:none}
%S .sp26-share__toggle{display:flex}
%S .sp26-share__list{display:none;position:absolute;top:calc(100% + 8px);right:0;z-index:30;flex-direction:column;align-items:stretch;gap:0;width:200px;max-width:none;background:#fff;border-radius:8px;overflow:hidden;box-shadow:0 4px 6px -2px rgba(10,13,18,.03),0 12px 16px -4px rgba(10,13,18,.08)}
%S .sp26-share.is-open .sp26-share__list{display:flex}
%S .sp26-share.is-open{z-index:40}
%S .sp26-share__list li{width:100%!important}
%S .sp26-share__list a,%S .sp26-share__list a.twitter{width:100%;height:auto;justify-content:flex-start;gap:12px;padding:10px 14px;border-bottom:1px solid #e5e7eb;color:#525666!important}
%S .sp26-share__list li:last-child a{border-bottom:0}
%S .sp26-share__list a i,%S .sp26-share__list a.twitter i{width:24px;font-size:20px;text-align:center}
%S .sp26-share__list a .fa-facebook:before{content:"\\f39e"}
%S .sp26-share__list a .fa-linkedin:before{content:"\\f0e1"}
%S .sp26-share__list a::after{font-size:16px;line-height:24px;font-weight:500;color:#1f2937}
%S .sp26-share__list a.facebook::after{content:"Facebook"}
%S .sp26-share__list a.twitter::after{content:"X"}
%S .sp26-share__list a.linkedin::after{content:"LinkedIn"}
%S .sp26-share__list a:hover{background:#f9fafb}
%S .sp26-head__divider{margin:21.5px 0}
'''
mob = '''
%S .sp26-tip{left:auto;right:0;transform:none;width:min(334px,calc(100vw - 32px));align-items:flex-end}
%S .sp26-tip__arrow{margin-right:0}
%S .sp26-breadcrumb .rank-math-breadcrumb p{gap:4px;font-size:13px}
%S .sp26-title{padding:20px 0 12px;font-size:24px;line-height:34px}
%S .sp26-meta{grid-template-areas:"a a" "l l" "r s";padding-top:8px;row-gap:16px;column-gap:0}
%S .sp26-meta::before{content:"";grid-area:3/1/4/3;align-self:stretch;background:#f9fafb;border-radius:8px}
%S .sp26-meta__author{column-gap:8px}
%S .sp26-author{column-gap:8px}
%S .sp26-author__name{font-size:14px;line-height:20px}
%S .sp26-meta__list{column-gap:8px;row-gap:8px}
%S .sp26-meta__item{column-gap:4px;font-size:13px;line-height:18px}
%S .sp26-meta__item:not(:last-child)::after{margin-left:4px}
%S .sp26-meta__icon{display:block}
%S .sp26-lbl{display:none}
%S .sp26-meta__rating{position:relative;z-index:1;justify-self:start;padding:8px 0 8px 12px}
%S .sp26-meta__rating .kksr-legend{font-size:13px!important;line-height:18px}
%S .sp26-share{position:relative;z-index:2;padding-right:12px;align-self:center}
%S .sp26-head__divider{margin:19.5px 0}
'''
def fill(c):
    return c.replace('%S', S).replace('%CHEV', SVG['chevron']).strip()

st = b._by_id[sec]['settings']
st['_cssCustom'] = fill(css)
st['_cssCustom:tablet_portrait'] = fill(tab)
st['_cssCustom:mobile_portrait'] = fill(mob)

out = 'bricks-json/sp26-header.json'
raw = json.dumps(b.to_list(), ensure_ascii=False, indent=2)
# URL Figma đã rehost (rehost_assets.py --report) → thay luôn khi build lại
import os
import sp26site; MAPF = sp26site.REHOST
if os.path.exists(MAPF):
    for k, v in json.load(open(MAPF)).items():
        raw = raw.replace(k, v)
open(out, 'w').write(raw)
print('wrote', out, len(b.elements), 'elements')
