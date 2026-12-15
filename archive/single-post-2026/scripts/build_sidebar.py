#!/usr/bin/env python3
"""SinglePost 2026 — sidebar (template 494685): mục lục + thẻ bài tiếp theo. Chạy từ todo/:
../.venv/bin/python ../scratch/sp2026/build_sidebar.py
Figma: sidebar 1470:46307 · TOC 1489:41127 (header 1470:71032, item 1470:71046) · card 1470:46347 · mobile TOC 1470:50614
Hành vi theo demo designer (scratch/sp2026/p0/dlcss/site.css): cột phải = vùng TOC (flex 1, TOC sticky,
max-height theo viewport, cuộn trong) + card bài tiếp theo ở đáy cột. ≤991: hộp "NỘI DUNG" thu gọn (sticky do shell),
card ẩn. TOC = element post-toc của Bricks (tocbot) đọc heading h2/h3 trong .sp26-article (body).
Lưu ý tocbot: chỉ init khi nav đang hiển thị → thu gọn bằng max-height, KHÔNG display:none.
"""
import sys, json, os
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing

A = 'http://localhost:3845/assets/'
SVG = {
    'x': A + 'a7518e24bceba5108e46bbb878b5eb18d3331e33.svg',        # nút đóng card (14)
    'chev': A + '1572e382adcff74fa076291cbd9bd190651cc062.svg',     # chevron mục có con (16)
    'list': A + 'a69f2738ab86233b58a951491d200bd9f2ae6a7c.svg',     # tabler:list (20, ≤991)
    'chev_m': A + '201a8dc4651d307389c6569c5b816224d34e7a64.svg',   # chevron hộp mobile (16)
}
NO_PAD = spacing(all_='0')
b = B()


def icon_img(parent, key, cls, size, alt=''):
    return b.el('image', parent, label=f'icon {key}', settings={
        'image': {'external': True, 'url': SVG[key], 'size': 'full'},
        'altText': alt, '_width': f'{size}px', '_height': f'{size}px', '_cssClasses': cls,
    })


sec = b.el('section', '0', label='Sidebar bài viết', tag='div', settings={
    '_padding': NO_PAD, '_cssClasses': 'sp26-side'})
wrap = b.container(sec, label='Khung sidebar', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD,
    '_alignItems': 'stretch', '_cssClasses': 'sp26-side__wrap'})

# ── Vùng TOC (desktop: chiếm hết chiều cao cột, TOC sticky bên trong)
reg = b.block(wrap, display='block', label='Vùng mục lục', extra={'_cssClasses': 'sp26-side__toc'})
toc = b.block(reg, direction='column', align='stretch', label='Mục lục (sticky)',
              extra={'_cssClasses': 'sp26-toc', '_flexWrap': 'nowrap'})
head = b.block(toc, direction='row', align='center', column_gap='8px', label='Đầu mục lục (≤991: nút thu/mở)',
               tag='custom', extra={
                   'customTag': 'button', '_cssClasses': 'sp26-toc__head', '_flexWrap': 'nowrap',
                   '_attributes': [{'id': rid(), 'name': 'type', 'value': 'button'},
                                   {'id': rid(), 'name': 'aria-expanded', 'value': 'false'},
                                   {'id': rid(), 'name': 'aria-controls', 'value': 'sp26-toc-body'}]})
icon_img(head, 'list', 'sp26-toc__icon', 20)
b.text(head, 'NỘI DUNG', label='Tiêu đề mục lục', settings={'_cssClasses': 'sp26-toc__title', 'tag': 'span'})
icon_img(head, 'chev_m', 'sp26-toc__chev', 16)
body = b.block(toc, display='block', label='Danh sách (cuộn trong)', extra={
    '_cssClasses': 'sp26-toc__body', '_cssId': 'sp26-toc-body'})
b.el('post-toc', body, label='Mục lục (tocbot, h2/h3 trong .sp26-article)', settings={
    'contentSelector': '.sp26-article', 'headingSelectors': 'h2, h3',
    'collapseInactive': True, 'headingsOffset': '150',
    '_width': '100%', '_cssClasses': 'sp26-toc__list',
})

# ── Card bài tiếp theo (query 1 bài mới nhất cùng chuyên mục, như cách V4 275375 lọc chuyên mục)
#    Tracking: class sidebar-related-post / .title / a.thumb / .cat = hook của script toàn site vnx-dl (next_post_click),
#    giống khối .sidebar-related-post của V4 (template 384122) — KHÔNG đổi tên các class này.
card = b.block(wrap, direction='column', align='stretch', row_gap='12px', label='Card bài tiếp theo (loop 1 bài)',
               extra={'_cssClasses': 'sp26-next sidebar-related-post', '_flexWrap': 'nowrap', 'hasLoop': True, 'query': {
                   'objectType': 'post', 'post_type': ['post'], 'posts_per_page': '1',
                   'orderby': 'date', 'order': 'DESC',
                   'tax_query_advanced': [{'id': rid(), 'taxonomy': 'category', 'field': 'name',
                                           'terms': '{post_terms_category}'}],
                   'exclude_current_post': True, 'ignore_sticky_posts': True, 'disable_query_merge': True}})
top = b.block(card, direction='row', align='center', justify='space-between', label='Nhãn + đóng',
              extra={'_cssClasses': 'sp26-next__top', '_flexWrap': 'nowrap'})
pill = b.block(top, direction='row', align='center', column_gap='8px', label='Nhãn',
               extra={'_cssClasses': 'sp26-next__pill', '_width': 'auto', '_flexWrap': 'nowrap'})
b.block(pill, display='block', label='Chấm', extra={'_cssClasses': 'sp26-next__dot'})
b.text(pill, 'Đọc bài viết tiếp theo', label='Nhãn', settings={'_cssClasses': 'sp26-next__kicker', 'tag': 'span'})
cl = b.block(top, display='flex', label='Nút đóng (J5)', tag='custom', extra={
    'customTag': 'button', '_cssClasses': 'sp26-next__close', '_width': 'auto',
    '_attributes': [{'id': rid(), 'name': 'type', 'value': 'button'},
                    {'id': rid(), 'name': 'aria-label', 'value': 'Đóng gợi ý bài tiếp theo'}]})
icon_img(cl, 'x', 'sp26-next__x', 14)
b.el('image', card, label='Ảnh đại diện', settings={
    'image': {'useDynamicData': '{featured_image}', 'size': 'medium_large'},
    'altText': '{post_title}', 'link': 'url', 'url': {'type': 'external', 'url': '{post_url}'}, 'caption': 'none',
    '_width': '100%', '_height': '124px', '_objectFit': 'cover', '_cssClasses': 'sp26-next__thumb thumb'})
cnt = b.block(card, direction='column', align='flex-start', row_gap='12px', label='Nội dung',
              extra={'_cssClasses': 'sp26-next__content', '_flexWrap': 'nowrap'})
b.text(cnt, '{post_terms_category:plain}', label='Chuyên mục', settings={'_cssClasses': 'sp26-next__tag cat', 'tag': 'span'})
b.text(cnt, '<a href="{post_url}">{post_title}</a>', label='Tiêu đề', settings={'_cssClasses': 'sp26-next__title title'})
b.el('shortcode', cnt, label='Ngày • thời gian đọc', settings={
    'shortcode': '<span class="sp26-next__date">{post_date}</span> • [vnx_reading_time rule="220"]phút đọc[/vnx_reading_time]',
    '_cssClasses': 'sp26-next__meta'})
b.text(card, '<a href="{post_url}">Đọc tiếp →</a>', label='Đọc tiếp', settings={'_cssClasses': 'sp26-next__more'})

# ── J1: mục lục — offset theo màn hình + thu/mở ≤991
J1 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Mục lục (element post-toc của Bricks / tocbot, Figma 1489:41127 & 1470:50614).
   Khoảng trừ khi cuộn tới heading đặt ở setting headingsOffset = 150px (header site 121/65 + thanh tiến trình 4
   + khoảng thở; ≤991 thêm dải mục lục dính 12+40+12) → heading không bị che.
   <=991: bấm "NỘI DUNG" (.sp26-toc__head) để mở/đóng danh sách; chọn 1 mục, bấm ra ngoài hoặc Esc thì đóng. */
(function () {
  var mq = window.matchMedia('(max-width: 991px)');
  if (window.sp26TocInit) return;
  window.sp26TocInit = true;
  function setOpen(toc, open) {
    toc.classList.toggle('is-open', open);
    var h = toc.querySelector('.sp26-toc__head');
    if (h) h.setAttribute('aria-expanded', open ? 'true' : 'false');
  }
  document.addEventListener('click', function (e) {
    if (!mq.matches) return;
    var head = e.target.closest('.sp26-toc__head');
    if (head) { var t = head.closest('.sp26-toc'); setOpen(t, !t.classList.contains('is-open')); return; }
    document.querySelectorAll('.sp26-toc.is-open').forEach(function (t) {
      if (!t.contains(e.target) || e.target.closest('.toc-link')) setOpen(t, false);
    });
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') document.querySelectorAll('.sp26-toc.is-open').forEach(function (t) { setOpen(t, false); });
  });
})();
/* Mục lục active đúng mục: tocbot xác định heading đang đọc bằng heading.offsetTop — giá trị này tính từ khối cha có position
   (#brx-content, Featured Snippet, Những điểm chính…) chứ không phải từ đầu trang → active nhảy sang mục khác.
   Ghi đè offsetTop của từng h2/h3 trong bài = vị trí thật trên trang (chỉ trong .sp26-article). */
(function () {
  if (window.sp26TocPosInit) return;
  window.sp26TocPosInit = true;
  function fix() {
    document.querySelectorAll('.sp26-article h2, .sp26-article h3').forEach(function (h) {
      if (h.sp26TopFixed) return;
      h.sp26TopFixed = true;
      Object.defineProperty(h, 'offsetTop', { configurable: true, get: function () {
        return Math.round(this.getBoundingClientRect().top + window.pageYOffset);
      } });
    });
  }
  fix();
  document.addEventListener('DOMContentLoaded', fix);
})();
/* Figma 881:38264: <=991 khi hộp mục lục đã dính dưới header → thêm class is-stuck cho .sp26-layout__aside
   (dải nền trắng phía trên + bóng đổ, CSS ở template shell). */
(function () {
  if (window.sp26StuckInit) return;
  window.sp26StuckInit = true;
  var mq = window.matchMedia('(max-width: 991px)'), raf = 0;
  function check() {
    raf = 0;
    var a = document.querySelector('.sp26-layout__aside');
    if (!a) return;
    var on = mq.matches && a.getBoundingClientRect().top <= parseFloat(getComputedStyle(a).top) + 0.5;
    a.classList.toggle('is-stuck', on);
  }
  function req() { if (!raf) raf = requestAnimationFrame(check); }
  window.addEventListener('scroll', req, { passive: true });
  window.addEventListener('resize', req);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', check); else check();
})();
/* Bấm mục lục → cuộn MƯỢT tới heading. tocbot của Bricks chỉ cuộn mượt khi bật Bricks Settings › Smooth scroll
   (toàn site, đang tắt) → nếu không thì nhảy tức thì. Thêm class no-smooth-scroll lúc bấm để tocbot bỏ qua, rồi tự cuộn:
   easeInOutCubic, mỗi khung hình đo lại vị trí heading (ảnh lazy-load làm trang dài ra vẫn dừng đúng chỗ),
   khoảng trừ = data-headings-offset (150) của post-toc; người dùng lăn chuột/vuốt thì dừng; tôn trọng reduced-motion. */
(function () {
  if (window.sp26TocSmooth) return;
  window.sp26TocSmooth = true;
  var raf = 0, stop = function () { if (raf) { cancelAnimationFrame(raf); raf = 0; } };
  ['wheel', 'touchstart', 'keydown'].forEach(function (ev) { window.addEventListener(ev, stop, { passive: true }); });
  function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.sp26-toc a[href^="#"]');
    if (!a || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var id = decodeURIComponent(a.hash.slice(1)), el = id && document.getElementById(id);
    if (!el) return;
    if (!a.classList.contains('no-smooth-scroll')) a.classList.add('no-smooth-scroll');
    e.preventDefault();
    var box = a.closest('[data-headings-offset]'), off = box ? parseInt(box.dataset.headingsOffset, 10) || 0 : 150;
    function dest() { return Math.max(0, Math.round(el.getBoundingClientRect().top + window.pageYOffset - off)); }
    if (history.pushState) history.pushState(null, '', '#' + id);
    stop();
    var from = window.pageYOffset, dist = Math.abs(dest() - from);
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || dist < 2) { window.scrollTo(0, dest()); return; }
    var dur = Math.min(900, Math.max(450, dist / 4)), t0 = 0;
    function step(now) {
      if (!t0) t0 = now;
      var p = Math.min(1, (now - t0) / dur);
      window.scrollTo(0, Math.round(from + (dest() - from) * ease(p)));
      raf = p < 1 ? requestAnimationFrame(step) : 0;
      if (!raf) setTimeout(function () { if (!raf && Math.abs(dest() - window.pageYOffset) > 2) window.scrollTo(0, dest()); }, 250);
    }
    raf = requestAnimationFrame(step);
  }, true);
})();
</script>'''
b.el('code', '0', label='JS – TOC ≤991: thu/mở mục lục + bóng dải mục lục khi dính (is-stuck)', settings={
    'javascriptCode': J1, 'executeCode': True, '_display': 'none'})

# ── J5: nút đóng card bài tiếp theo
J5 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Card "Đọc bài viết tiếp theo" (Figma 1470:46347): bấm nút X thì ẩn card,
   nhớ trong sessionStorage (khoá sp26NextClosed) để các bài khác cùng phiên không hiện lại. */
(function () {
  var KEY = 'sp26NextClosed';
  function hideAll() { document.querySelectorAll('.sp26-next').forEach(function (c) { c.hidden = true; }); }
  try { if (sessionStorage.getItem(KEY) === '1') hideAll(); } catch (e) {}
  if (window.sp26NextInit) return;
  window.sp26NextInit = true;
  document.addEventListener('click', function (e) {
    if (!e.target.closest('.sp26-next__close')) return;
    e.preventDefault();
    hideAll();
    try { sessionStorage.setItem(KEY, '1'); } catch (err) {}
  });
})();
</script>'''
b.el('code', '0', label='JS – Card bài tiếp theo: nút đóng (nhớ sessionStorage)', settings={
    'javascriptCode': J5, 'executeCode': True, '_display': 'none'})

# ── CSS (scope theo id section)
S = '#brxe-' + sec
css = '''
%S{flex:1 1 auto;align-items:stretch;padding-left:40px}
%S .sp26-side__wrap{flex:1 1 auto;display:flex;flex-direction:column;align-items:stretch;row-gap:0}
%S .sp26-side__toc{flex:1 0 auto;width:100%}
%S .sp26-toc{position:sticky;top:149px;width:100%;max-height:calc(100vh - 173px);display:flex;flex-direction:column}
%S .sp26-toc__head{display:flex;align-items:center;width:100%;margin:0;padding:0 0 12px;border:0;border-bottom:1px solid #e2e8f0;border-radius:0;background:none;color:#1f2937;font:inherit;text-align:left;cursor:default;pointer-events:none}
%S .sp26-toc__icon,%S .sp26-toc__chev{display:none}
%S .sp26-toc__title{font-size:18px;line-height:28px;font-weight:600;color:#1f2937;white-space:nowrap}
%S .sp26-toc__body{flex:1 1 auto;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding-top:24px}
%S .sp26-toc__list{width:100%;overflow:visible;position:static}
%S .sp26-toc__list .toc-list{margin:0;padding:0;list-style:none}
%S .sp26-toc__list .toc-link{position:relative;display:flex;align-items:flex-start;column-gap:4px;padding:6px 8px 6px 12px;border-left:2px solid #e2e8f0;font-size:14px;line-height:20px;font-weight:400;color:#1f2937;text-decoration:none;transition:color .2s,background-color .2s}
%S .sp26-toc__list .toc-link::before{display:none}
%S .sp26-toc__list .toc-list .toc-list .toc-link{padding-left:28px}
%S .sp26-toc__list .toc-link:hover{color:#0071e5}
%S .sp26-toc__list .toc-link.is-active-link{background:#eff6ff;border-left-color:#0071e5;color:#0071e5;font-weight:500}
%S .sp26-toc__list .toc-list .toc-list .toc-link.is-active-link{background:none}
%S .sp26-toc__list .toc-list-item:has(> .toc-list) > .toc-link::after{content:"";flex:none;width:16px;height:16px;margin:2px 0 0 auto;background:url("%CHEV") center/16px no-repeat;transform:rotate(-90deg);transition:transform .2s}
%S .sp26-toc__list .toc-list-item:has(> .toc-list:not(.is-collapsed)) > .toc-link::after{transform:none}
%S .sp26-next{flex:none;margin-top:16px;padding:16px;background:#fff;border:1px solid rgba(0,0,0,.03);border-radius:12px;box-shadow:0 4px 16px -4px rgba(0,0,0,.08);overflow:hidden}
%S .sp26-next[hidden]{display:none}
%S .sp26-next__top{width:100%}
%S .sp26-next__pill{padding:4px 12px;border-radius:999px;background:linear-gradient(90deg,rgba(0,124,252,.12) 3.25%,rgba(72,205,255,.12) 100%)}
%S .sp26-next__dot{flex:none;width:8px;height:8px;border-radius:50%;background:#007cfc}
%S .sp26-next__kicker{font-size:12px;line-height:normal;color:#007cfc;white-space:nowrap}
%S .sp26-next__close{flex:none;display:flex;align-items:center;justify-content:center;width:20px;height:20px;padding:0;border:0;border-radius:99px;background:#e8e8e8;cursor:pointer}
%S .sp26-next__close:hover{background:#d9d9d9}
%S .sp26-next__thumb{display:block;border-radius:8px;background:#e5e7eb}
%S .sp26-next__thumb img,%S img.sp26-next__thumb{width:100%;height:124px;object-fit:cover;border-radius:8px}
%S .sp26-next__content{width:100%}
%S .sp26-next__tag{display:inline-block;max-width:100%;padding:4px 12px;border:1px solid #bfdbfe;border-radius:999px;background:#dbeafe;font-size:13px;line-height:18px;font-weight:600;color:#0071e5;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
%S .sp26-next__title{width:100%;font-size:16px;line-height:24px;font-weight:600;color:#1f2937}
%S .sp26-next__title a{color:inherit;text-decoration:none;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
%S .sp26-next__title a:hover{color:#0071e5}
%S .sp26-next__meta{width:100%;font-size:15px;line-height:22px;color:#4b5563}
%S .sp26-next__date{letter-spacing:-.12px;line-height:21px}
%S .sp26-next__more{font-size:15px;line-height:22px}
%S .sp26-next__more a{color:#0071e5;text-decoration:none}
%S .sp26-next__more a:hover{text-decoration:underline}
/* Plugin Fixed TOC (ftwp) tự chèn nút mục lục nổi góc phải → trùng với mục lục 2026, Figma không có */
body #ftwp-container{display:none!important}
'''
tab = '''
%S{padding:0 0 12px;flex:none}
%S .sp26-side__toc{flex:none}
%S .sp26-toc{position:static;max-height:none;padding:9px 11px;background:#f9fafb;border:1px solid #f1f5f9;border-radius:8px}
%S .sp26-toc__head{column-gap:8px;padding:0;border:0;cursor:pointer;pointer-events:auto}
%S .sp26-toc__icon{display:block;flex:none}
%S .sp26-toc__chev{display:block;flex:none;margin-left:auto;transition:transform .2s}
%S .sp26-toc.is-open .sp26-toc__chev{transform:rotate(180deg)}
%S .sp26-toc__title{font-size:13px;line-height:20px;font-weight:700;color:#4b5563}
%S .sp26-toc__body{max-height:0;padding-top:0;overflow:hidden;transition:max-height .25s ease,padding-top .25s ease}
%S .sp26-toc.is-open .sp26-toc__body{max-height:min(60vh,480px);padding-top:12px;overflow-y:auto}
%S .sp26-next{display:none}
'''


def fill(c):
    return c.replace('%S', S).replace('%CHEV', SVG['chev']).strip()


st = b._by_id[sec]['settings']
st['_cssCustom'] = fill(css)
st['_cssCustom:tablet_portrait'] = fill(tab)

out = 'bricks-json/sp26-sidebar.json'
raw = json.dumps(b.to_list(), ensure_ascii=False, indent=2)
import sp26site; MAPF = sp26site.REHOST
if os.path.exists(MAPF):
    for k, v in json.load(open(MAPF)).items():
        raw = raw.replace(k, v)
open(out, 'w').write(raw)
print('wrote', out, len(b.elements), 'elements')

# ── Body tối thiểu (P4/P5 sẽ dựng đầy đủ): post-content.sp26-article để TOC + progress bar có nội dung
bb = B()
bsec = bb.el('section', '0', label='Thân bài', tag='div', settings={'_padding': NO_PAD, '_cssClasses': 'sp26-body'})
bwrap = bb.container(bsec, label='Khung thân bài', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD, '_alignItems': 'stretch'})
pc = bb.el('post-content', bwrap, label='Nội dung bài (Gutenberg)', settings={
    '_width': '100%', '_cssClasses': 'sp26-article'})
bb._by_id[bsec]['settings']['_cssCustom'] = (
    '%S .sp26-article .ftwp-in-post,%S .sp26-article #ftwp-container{display:none!important}'
).replace('%S', '#brxe-' + bsec)
if not os.path.exists('bricks-json/sp26-body.json'):
    json.dump(bb.to_list(), open('bricks-json/sp26-body.json', 'w'), ensure_ascii=False, indent=2)
    print('wrote bricks-json/sp26-body.json (tối thiểu)', len(bb.elements))
