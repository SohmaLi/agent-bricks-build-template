#!/usr/bin/env python3
"""SinglePost 2026 — body (template 494684): nội dung bài + kiểm duyệt/chia sẻ + đánh giá + tác giả + bình luận.
Chạy từ todo/:  ../.venv/bin/python ../scratch/sp2026/build_body.py
Figma desktop: body 1470:46017 · kiểm duyệt/Google News/chia sẻ 1470:46268 · Evaluate 1470:46303 · Author 1470:46304
Figma mobile : 1470:50885 · 1470:50919 · 1470:50920   (tablet: dùng bố cục desktop, khối kiểm duyệt cho phép xuống dòng)
CSS thân bài (§6 plan) làm ở P5 — file này chỉ dựng khung + các khối sau bài.
"""
import sys, json, os, copy
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing

A = 'http://localhost:3845/assets/'
SVG = {
    'check': A + '9eda85217ccad1fb1421488ac26ccf6f51c17a0a.svg',    # checkmark-circle 16 (nút đánh giá đang chọn)
    'a_fb': A + '994fd9fb4f68a05d6f52d7166953e613950fdc49.svg',     # social tác giả 24 #525666
    'a_x': A + 'ee683d96e1cd5212605c510b6321ddf5a7513514.svg',
    'a_li': A + 'bab28070bba69bec6c1f8b78b665f139559a5cf0.svg',
    'gnews': A + '2c0b7037dfb3b8f676ea207a20b967c81906a2ca.svg',    # logo Google News 18.19×17
    's_fb': A + 'b77665640a0824369077c96cb7abfc052bad812d.svg',     # chia sẻ cuối bài 32 #9ca3af
    's_x': A + 'fbc91756139984179d8920b02acf8dbe023afe74.svg',
    's_li': A + '906bb446a910e5edb5e6cbe58704203df8e11582.svg',
}
# Emoji 5 mức = bộ ảnh V4 (media 365972–365976, cùng bộ với Figma) — dùng lại, không rehost
EMOJI = [
    (1, 'Thất vọng', 365972, 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_1_start-1.png'),
    (2, 'Chưa hữu ích', 365973, 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_2-1.png'),
    (3, 'Bình thường', 365974, 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_3-1.png'),
    (4, 'Hữu ích', 365975, 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_4-1.png'),
    (5, 'Rất hữu ích', 365976, 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_5-1.png'),
]
MAP = json.load(open('plans/template_mapping.json'))
POPUP_RATE = str(MAP['popup-rate']['template_id'])   # SinglePost - 2026 - Popup đánh giá (P7)
GNEWS_URL = 'https://news.google.com/publications/CAAqBwgKMLGfqwswrqrDAw'   # như nút V4 ugsvfh
NO_PAD = spacing(all_='0')
b = B()


def img(parent, url, cls, w, h, alt='', label=None, extra=None):
    s = {'image': {'external': True, 'url': url, 'size': 'full'}, 'altText': alt,
         '_width': f'{w}px', '_height': f'{h}px', '_cssClasses': cls}
    if extra:
        s.update(extra)
    return b.el('image', parent, label=label or f'icon {cls}', settings=s)


def link_block(parent, url, cls, label, new_tab=True, rel='nofollow noopener', aria=None, direction='row', gap=None):
    lk = {'type': 'external', 'url': url}
    if new_tab:
        lk['newTab'] = True
    if rel:
        lk['rel'] = rel
    ex = {'_cssClasses': cls, 'link': lk, '_width': 'auto', '_flexWrap': 'nowrap'}
    if aria:
        ex['_attributes'] = [{'id': rid(), 'name': 'aria-label', 'value': aria}]
    return b.block(parent, direction=direction, align='center', column_gap=gap, label=label, tag='a', extra=ex)


sec = b.el('section', '0', label='Thân bài', tag='div', settings={'_padding': NO_PAD, '_cssClasses': 'sp26-body'})
wrap = b.container(sec, label='Khung thân bài', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD, '_alignItems': 'stretch', '_rowGap': '0'})
b.el('post-content', wrap, label='Nội dung bài (Gutenberg)', settings={'_width': '100%', '_cssClasses': 'sp26-article'})

# ── Đội ngũ kiểm duyệt + Theo dõi Google News + chia sẻ (1470:46268 / mobile 1470:50885)
rv = b.block(wrap, display='block', label='Kiểm duyệt + chia sẻ', extra={'_cssClasses': 'sp26-review'})
rvin = b.block(rv, direction='row', align='flex-end', label='Hàng kiểm duyệt', extra={'_cssClasses': 'sp26-review__in'})
team = b.block(rvin, direction='row', align='center', label='Đội ngũ kiểm duyệt', extra={
    '_cssClasses': 'sp26-review__team', '_flexWrap': 'wrap'})
b.text(team, 'Đội ngũ kiểm duyệt:', label='Nhãn kiểm duyệt', settings={'_cssClasses': 'sp26-review__label', 'tag': 'span'})
lst = b.block(team, direction='row', align='center', label='Danh sách người kiểm duyệt', extra={
    '_cssClasses': 'sp26-review__list', '_width': 'auto', '_flexWrap': 'wrap'})
# 3 loop user — query chép NGUYÊN VĂN từ template 474941 (SEO = user 38, ACF writer, ACF technical_author),
# chữ ký = wp_hash(code) PHỤ THUỘC SALT SITE: chữ ký trong 474941 tạo trên site khác → stag báo Invalid
# signature, loop rơi về query mặc định (mọi user). → ghi đè bằng chữ ký stag (ký qua bricks_generate_code_signature,
# lưu ở sig-stag.json theo md5(code)). Lên site khác phải ký lại. Field ACF trống → loop không ra gì.
import hashlib
import sp26site; SIG = json.load(open(sp26site.SIGF)) if os.path.exists(sp26site.SIGF) else {}
QCODES, MISSING = [], []
# Query ACF viết lại (khác 474941): đọc giá trị THÔ của field (format_value=false → user ID) và nhận cả
# int / mảng / WP_User — code gốc dùng $user['ID'] nên rỗng khi field trả về ID hoặc object.
ACF_TPL = '''// Người kiểm duyệt từ field ACF "%s" của bài (giá trị thô = user ID; nhận cả mảng/đối tượng)
$raw = get_field( '%s', (int) '{post_id}', false );
$raw = ( is_array( $raw ) && ! isset( $raw['ID'] ) ) ? $raw : [ $raw ];
$ids = [];
foreach ( $raw as $v ) {
  $id = is_object( $v ) ? (int) $v->ID : ( is_array( $v ) ? (int) ( $v['ID'] ?? 0 ) : (int) $v );
  if ( $id ) { $ids[] = $id; }
}
return [ 'include' => $ids ? $ids : [ 0 ] ];'''
ACF_Q = {'cknvuh': ACF_TPL % ('writer', 'writer'), 'cgxpzs': ACF_TPL % ('technical_author', 'technical_author')}
SRC = json.load(open('../scratch/sp2026/p4/t474941.json'))
SRC = SRC['elements'] if isinstance(SRC, dict) else SRC
SRCM = {e['id']: e for e in SRC}
for src_id, who in (('tgdidp', 'SEO (user 38)'), ('cknvuh', 'người viết (ACF writer)'), ('cgxpzs', 'kỹ thuật (ACF technical_author)')):
    q = copy.deepcopy(SRCM[src_id]['settings']['query'])
    if src_id in ACF_Q: q['queryEditor'] = ACF_Q[src_id]
    QCODES.append(q['queryEditor'])
    h = hashlib.md5(q['queryEditor'].encode()).hexdigest()
    if h in SIG: q.update(SIG[h])
    else: MISSING.append(src_id)
    it = b.block(lst, display='flex', align='center', label=f'Người kiểm duyệt — {who} (loop user)', tag='span', extra={
        '_cssClasses': 'sp26-reviewer', '_width': 'auto', 'hasLoop': True, 'query': q})
    b.text(it, '<a href="/nguoi-kiem-duyet/{wp_user_nicename}">{author_name}</a>', label='Tên',
           settings={'_cssClasses': 'sp26-reviewer__name', 'tag': 'span'})
    b.text(it, '{author_meta:vnx_user_position}', label='Tooltip chức danh',
           settings={'_cssClasses': 'sp26-reviewer__tip', 'tag': 'span'})

aside = b.block(rvin, direction='row', align='center', label='Google News + chia sẻ', extra={
    '_cssClasses': 'sp26-review__aside', '_width': 'auto', '_flexWrap': 'nowrap'})
gn = link_block(aside, GNEWS_URL, 'sp26-gnews', 'Theo dõi trên Google News', aria='Theo dõi Vietnix trên Google News')
b.text(gn, 'Theo dõi trên', label='Theo dõi trên', settings={'_cssClasses': 'sp26-gnews__pre', 'tag': 'span'})
img(gn, SVG['gnews'], 'sp26-gnews__logo', '18.19', 17, label='Logo Google News')
b.text(gn, 'Google News', label='Google News', settings={'_cssClasses': 'sp26-gnews__brand', 'tag': 'span'})
shb = b.block(aside, direction='row', align='center', label='Chia sẻ bài viết', extra={
    '_cssClasses': 'sp26-sharebar', '_width': 'auto', '_flexWrap': 'nowrap'})
for key, url, name in (('s_fb', 'https://www.facebook.com/sharer/sharer.php?u={post_url}', 'Facebook'),
                       ('s_x', 'https://x.com/intent/tweet?url={post_url}', 'X'),
                       ('s_li', 'https://www.linkedin.com/sharing/share-offsite/?url={post_url}', 'LinkedIn')):
    a = link_block(shb, url, 'sp26-sharebar__link', f'Chia sẻ {name}', aria=f'Chia sẻ lên {name}')
    img(a, SVG[key], 'sp26-sharebar__icon', 32, 32, label=f'icon {name}')

# ── Đánh giá mức độ hữu ích (1470:46303 / mobile 1470:50919) — bấm 1 mức → mở popup đánh giá (P7, J3 đồng bộ lựa chọn)
ev = b.block(wrap, display='block', label='Đánh giá bài viết', extra={'_cssClasses': 'sp26-eval'})
box = b.block(ev, direction='column', align='stretch', label='Hộp đánh giá', extra={
    '_cssClasses': 'sp26-eval__box', '_flexWrap': 'nowrap'})
b.text(box, 'Đánh giá mức độ hữu ích của bài viết', label='Tiêu đề đánh giá',
       settings={'_cssClasses': 'sp26-eval__title', 'tag': 'p'})
el = b.block(box, direction='row', align='stretch', justify='center', label='5 mức đánh giá', extra={
    '_cssClasses': 'sp26-eval__list', '_attributes': [{'id': rid(), 'name': 'role', 'value': 'group'},
                                                      {'id': rid(), 'name': 'aria-label', 'value': 'Đánh giá mức độ hữu ích'}]})
for star, label, mid, url in EMOJI:
    btn = b.block(el, direction='column', align='center', justify='center', label=f'Mức {star} — {label}', tag='custom', extra={
        'customTag': 'button', '_cssClasses': 'sp26-eval__item', '_flexWrap': 'nowrap',
        '_attributes': [{'id': rid(), 'name': 'type', 'value': 'button'},
                        {'id': rid(), 'name': 'data-star', 'value': str(star)}],
        '_interactions': [{'id': rid(), 'trigger': 'click', 'action': 'show', 'target': 'popup', 'templateId': POPUP_RATE}]})
    b.el('image', btn, label=f'Emoji {star}', settings={
        'image': {'id': mid, 'filename': url.rsplit('/', 1)[1], 'size': 'full', 'full': url, 'url': url},
        'altText': '', '_width': '24px', '_height': '24px', '_cssClasses': 'sp26-eval__emoji'})
    b.text(btn, label, label='Nhãn', settings={'_cssClasses': 'sp26-eval__label', 'tag': 'span'})
    img(btn, SVG['check'], 'sp26-eval__check', 16, 16, label='Dấu chọn')

# ── Tác giả (1470:46304 / mobile 1470:50920) — dữ liệu y như V4 275381 (avatar/tên/chức danh/social/bio)
au = b.block(wrap, display='block', label='Tác giả', extra={'_cssClasses': 'sp26-abox'})
card = b.block(au, direction='column', align='stretch', label='Thẻ tác giả', extra={
    '_cssClasses': 'sp26-abox__card', '_flexWrap': 'nowrap'})
top = b.block(card, direction='row', align='center', justify='space-between', label='Hàng trên', extra={
    '_cssClasses': 'sp26-abox__top', '_flexWrap': 'nowrap'})
who = b.block(top, direction='row', align='center', label='Avatar + tên', extra={
    '_cssClasses': 'sp26-abox__who', '_width': 'auto', '_flexWrap': 'nowrap'})
b.el('image', who, label='Avatar tác giả', settings={
    'image': {'useDynamicData': '{author_avatar}', 'size': 'full'}, 'altText': '{author_name}',
    'link': 'url', 'url': {'type': 'external', 'url': '{author_archive_url}'},
    '_width': '58px', '_height': '58px', '_cssClasses': 'sp26-abox__avatar'})
info = b.block(who, direction='column', align='flex-start', label='Tên + chức danh', extra={
    '_cssClasses': 'sp26-abox__info', '_width': 'auto', '_flexWrap': 'nowrap'})
b.text(info, '<a href="{author_archive_url}">{author_name}</a>', label='Tên tác giả',
       settings={'_cssClasses': 'sp26-abox__name', 'tag': 'div'})
b.text(info, '{author_meta:vnx_user_position} tại <a href="{site_url}">Vietnix</a>', label='Chức danh (field vnx_user_position)',
       settings={'_cssClasses': 'sp26-abox__role', 'tag': 'div'})
soc = b.block(top, direction='row', align='center', label='Mạng xã hội tác giả', extra={
    '_cssClasses': 'sp26-abox__social', '_width': 'auto', '_flexWrap': 'nowrap'})
for key, meta, name in (('a_fb', 'facebook', 'Facebook'), ('a_x', 'twitter', 'X'), ('a_li', 'linkedin', 'LinkedIn')):
    a = link_block(soc, '{author_meta:%s}' % meta, 'sp26-abox__soc', f'{name} tác giả', aria=f'{name} của tác giả')
    img(a, SVG[key], 'sp26-abox__socicon', 24, 24, label=f'icon {name}')
b.text(card, '{author_bio}', label='Giới thiệu tác giả', settings={'_cssClasses': 'sp26-abox__bio', 'tag': 'div'})
b.text(card, '<a href="{author_archive_url}">Xem hồ sơ tác giả</a>', label='Xem hồ sơ tác giả',
       settings={'_cssClasses': 'sp26-abox__more', 'tag': 'div'})

# ── Bình luận: wpDiscuz qua post-comments — giữ như V4 (zgkuln), không thiết kế lại
cm = b.block(wrap, display='block', label='Bình luận', extra={'_cssClasses': 'sp26-comments'})
pcm = b.el('post-comments', cm, label='Bình luận (wpDiscuz, như V4)', settings={
    'title': True, 'avatar': True, 'formTitle': True, 'label': True,
    'submitButtonStyle': 'primary', 'source': 'wordpress'})

# ── J8: link mạng xã hội tác giả trống → "#"
J8 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Thẻ tác giả (Figma 1470:46304): link Facebook/X/LinkedIn lấy từ field tác giả
   (author_meta facebook/twitter/linkedin). Field trống → Bricks in href rỗng → đổi thành "#" và mở cùng tab. */
(function () {
  document.querySelectorAll('.sp26-abox__soc').forEach(function (a) {
    var h = (a.getAttribute('href') || '').trim();
    if (!h || h === location.href || /\/author\/?$/.test(h)) {
      a.setAttribute('href', '#');
      a.removeAttribute('target');
    }
  });
})();
</script>'''
b.el('code', '0', label='JS – Tác giả: link mạng xã hội trống → "#"', settings={
    'javascriptCode': J8, 'executeCode': True, '_display': 'none'})

# ── J6: Key points (GB .gbrx-cdlsdz) — rút gọn còn 2 mục + nút Xem thêm/Thu gọn
J6 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Khối "Những điểm chính" (GB block .gbrx-cdlsdz, Figma 1489:45403).
   Block GB cũ không có nút: nếu danh sách > 2 mục thì ẩn từ mục 3 và thêm nút "Xem thêm"/"Thu gọn" (aria-expanded).
   Không có JS → hiện đủ danh sách như cũ. CSS nút: .sp26-kp-more trong CSS section body. */
(function () {
  var SHOW = 2;
  document.querySelectorAll('.sp26-article .gbrx-cdlsdz .gbrx-kjwgyv').forEach(function (box, i) {
    var list = box.querySelector('ul,ol');
    if (!list || box.querySelector('.sp26-kp-more')) return;
    var items = Array.prototype.filter.call(list.children, function (el) { return el.tagName === 'LI'; });
    if (items.length <= SHOW) return;
    var extra = items.slice(SHOW);
    var id = 'sp26-kp-list-' + i;
    list.id = list.id || id;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sp26-kp-more';
    btn.setAttribute('aria-controls', list.id);
    function set(open) {
      extra.forEach(function (li) { li.classList.toggle('sp26-kp-hide', !open); });
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.textContent = open ? 'Thu gọn' : 'Xem thêm';
    }
    btn.addEventListener('click', function () { set(btn.getAttribute('aria-expanded') !== 'true'); });
    set(false);
    box.appendChild(btn);
  });
})();
</script>'''
b.el('code', '0', label='JS – Key points: Xem thêm/Thu gọn (ẩn từ mục 3)', settings={
    'javascriptCode': J6, 'executeCode': True, '_display': 'none'})

# ── J9: Khối code (pre.wp-block-code) — thêm nút "Copy" theo Figma highlight-code-block 841:35776
J9 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Khối code Gutenberg (pre.wp-block-code) trong bài: chèn nút "Copy" (Figma 841:35776).
   Bấm → chép nội dung <code> vào clipboard, đổi chữ thành "Đã chép" 2 giây. Trình duyệt không hỗ trợ clipboard → không hiện nút.
   CSS nút: .sp26-copy trong CSS section body. */
(function () {
  if (!navigator.clipboard) return;
  document.querySelectorAll('.sp26-article pre.wp-block-code').forEach(function (pre) {
    if (pre.querySelector('.sp26-copy')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'sp26-copy';
    btn.textContent = 'Copy';
    btn.setAttribute('aria-label', 'Sao chép đoạn code');
    btn.addEventListener('click', function () {
      var src = pre.querySelector('code') || pre;
      navigator.clipboard.writeText(src.innerText).then(function () {
        btn.textContent = 'Đã chép'; btn.classList.add('is-copied');
        setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove('is-copied'); }, 2000);
      });
    });
    pre.classList.add('sp26-has-copy');
    pre.appendChild(btn);
  });
})();
</script>'''
b.el('code', '0', label='JS – Khối code: nút Copy', settings={
    'javascriptCode': J9, 'executeCode': True, '_display': 'none'})

J10 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Bảng giá dạng thẻ (block Table có class "vnx-table--card", Figma 393:28868 / mobile 881:31058).
   Gắn data-label (tên cột) + data-unit (chữ trong ngoặc ngắn ≤6 ký tự của tiêu đề cột, vd "RAM (GB)" → "GB") cho từng ô
   → CSS mobile (≤767, article_css.py G10X_MOB) hiện "RAM: 4 GB". Không JS → thẻ vẫn hiện, chỉ thiếu nhãn. */
(function () {
  document.querySelectorAll('.sp26-article figure.wp-block-table.vnx-table--card').forEach(function (fig) {
    var head = fig.querySelector('thead tr') || fig.querySelector('tr');
    if (!head) return;
    var cols = [].map.call(head.children, function (c) {
      var t = c.textContent.replace(/\s+/g, ' ').trim();
      var m = t.match(/^(.*?)\s*\(([^()]{1,6})\)$/);
      return m ? { label: m[1], unit: m[2] } : { label: t.replace(/\s*\([^()]*\)$/, ''), unit: '' };
    });
    fig.querySelectorAll('tbody tr').forEach(function (tr) {
      [].forEach.call(tr.children, function (td, i) {
        if (!cols[i]) return;
        td.setAttribute('data-label', cols[i].label);
        if (cols[i].unit) td.setAttribute('data-unit', cols[i].unit);
      });
    });
  });
})();
</script>'''
b.el('code', '0', label='JS – Bảng giá dạng thẻ: nhãn cột cho mobile', settings={
    'javascriptCode': J10, 'executeCode': True, '_display': 'none'})

# ── CSS (scope theo id section)
S = '#brxe-' + sec
css = '''
%S .sp26-article .ftwp-in-post,%S .sp26-article #ftwp-container{display:none!important}
%S .sp26-review{width:100%;padding-top:32px}
%S .sp26-review__in{width:100%;column-gap:12px;row-gap:12px;padding-top:13px;border-top:1px solid #f1f5f9}
%S .sp26-review__team{flex:1 1 0;min-width:0;gap:6px}
%S .sp26-review__label{font-size:14px;line-height:21px;color:#1f2937;white-space:nowrap}
%S .sp26-review__list{column-gap:8px;row-gap:0}
%S .sp26-reviewer{position:relative;padding:4px 0}
%S .sp26-reviewer__name a{font-size:14px;line-height:21px;font-weight:500;color:#6b7280;text-decoration:underline;white-space:nowrap}
%S .sp26-reviewer:hover .sp26-reviewer__name a,%S .sp26-reviewer__name a:focus-visible{color:#1f2937}
%S .sp26-reviewer__tip{position:absolute;left:50%;bottom:calc(100% + 4px);z-index:5;max-width:none;padding:8px 12px;border-radius:8px;background:#fff;font-size:13px;line-height:20px;font-weight:500;letter-spacing:-.013px;color:#1f2937;white-space:nowrap;filter:drop-shadow(0 12px 8px rgba(10,13,18,.08)) drop-shadow(0 4px 3px rgba(10,13,18,.03));transform:translateX(-50%);opacity:0;visibility:hidden;pointer-events:none;transition:opacity .15s}
%S .sp26-reviewer__tip::after{content:"";position:absolute;left:50%;top:100%;margin-left:-8px;border:8px solid transparent;border-top:6px solid #fff;border-bottom:0}
%S .sp26-reviewer:hover .sp26-reviewer__tip,%S .sp26-reviewer:focus-within .sp26-reviewer__tip{opacity:1;visibility:visible}
%S .sp26-reviewer__tip:empty{display:none}
%S .sp26-review__aside{column-gap:12px}
%S .sp26-gnews{column-gap:10px;padding:6px 12px;border-radius:999px;background:#f9fafb;text-decoration:none}
%S .sp26-gnews__pre{font-size:14px;line-height:21px;color:#6b7280;white-space:nowrap}
%S .sp26-gnews__logo{flex:none}
%S .sp26-gnews__brand{font-size:14px;line-height:21px;font-weight:600;color:#0071e5;white-space:nowrap}
%S .sp26-gnews:hover .sp26-gnews__brand{text-decoration:underline}
%S .sp26-sharebar{column-gap:8px}
%S .sp26-sharebar__link{display:flex;flex:none;width:32px;height:32px;transition:opacity .15s}
%S .sp26-sharebar__link:hover{opacity:.7}
%S .sp26-eval{width:100%;padding:44px 0 8px}
%S .sp26-eval__box{row-gap:20px;padding:20px;border-radius:8px;background:#eff6ff}
%S .sp26-eval__title{width:100%;margin:0;font-size:16px;line-height:24px;font-weight:600;color:#1f2937;text-align:center}
%S .sp26-eval__list{width:100%;column-gap:12px;row-gap:12px;flex-wrap:nowrap}
%S .sp26-eval__item{position:relative;flex:1 1 0;min-width:0;row-gap:4px;margin:0;padding:8px 16px;border:0;border-radius:8px;background:#fff;color:inherit;font:inherit;cursor:pointer;transition:box-shadow .15s}
%S .sp26-eval__item:hover{box-shadow:inset 0 0 0 1px #93c5fd}
%S .sp26-eval__item.is-active{box-shadow:inset 0 0 0 1.5px #007cfc}
%S .sp26-eval__item:focus-visible{outline:2px solid #007cfc;outline-offset:2px}
%S .sp26-eval__emoji{flex:none;object-fit:contain}
%S .sp26-eval__label{font-size:14px;line-height:21px;color:#4b5563;text-align:center}
%S .sp26-eval__check{position:absolute;top:2.5px;right:2.5px;display:none}
%S .sp26-eval__item.is-active .sp26-eval__check{display:block}
%S .sp26-abox{width:100%;padding:24px 0 12px}
%S .sp26-abox__card{padding:20px 24px;border:1px solid #93c5fd;border-radius:12px;background:#fff}
%S .sp26-abox__top{width:100%;column-gap:12px}
%S .sp26-abox__who{min-width:0;column-gap:12px}
%S .sp26-abox__avatar{flex:none;display:block;border-radius:50%;overflow:hidden;background:linear-gradient(180deg,#e1e7f7,#d1d6e1)}
%S .sp26-abox__avatar{width:58px;height:58px}
%S .sp26-abox__avatar img,%S img.sp26-abox__avatar{display:block;width:58px;height:58px;max-width:none;object-fit:cover;border-radius:50%;overflow:hidden}
%S .sp26-abox__info{min-width:0;row-gap:4px}
%S .sp26-abox__name{font-size:20px;line-height:26px;font-weight:600;letter-spacing:-.02px;color:#1f2937}
%S .sp26-abox__name a{color:inherit;text-decoration:none}
%S .sp26-abox__name a:hover{color:#0071e5}
%S .sp26-abox__role{font-size:14px;line-height:20px;font-weight:500;color:#6b7280}
%S .sp26-abox__role a{color:inherit;text-decoration:none}
%S .sp26-abox__social{flex:none;column-gap:12px}
%S .sp26-abox__soc{display:flex;flex:none;width:24px;height:24px;transition:opacity .15s}
%S .sp26-abox__soc:hover{opacity:.7}
%S .sp26-abox__bio{width:100%;padding-top:16px;font-size:16px;line-height:24px;color:#4b5563;text-align:justify}
%S .sp26-abox__more{font-size:14px;line-height:20px;font-weight:500}
%S .sp26-abox__more a{color:#0071e5;text-decoration:underline;text-underline-position:from-font}
%S .sp26-comments{width:100%;padding-top:24px}
%S .sp26-comments #comments{margin:0 auto!important}
%S .sp26-comments #wpd-post-rating{display:none}
'''
tab = '''
%S .sp26-review__in{flex-wrap:wrap}
%S .sp26-review__team{flex:1 1 auto}
'''
mob = '''
%S .sp26-review{padding-top:24px}
%S .sp26-review__in{flex-direction:column;align-items:stretch;row-gap:16px;padding-top:17px}
%S .sp26-review__team{flex:none;column-gap:6px;row-gap:2px}
%S .sp26-review__label{font-size:13px;line-height:18px}
%S .sp26-review__aside{width:100%;column-gap:8px}
%S .sp26-gnews{flex:1 1 0;min-width:0;padding:6px 8px}
%S .sp26-gnews__pre,%S .sp26-gnews__brand{font-size:13px;line-height:18px}
%S .sp26-sharebar{column-gap:4px}
%S .sp26-eval{padding:24px 0 8px}
%S .sp26-eval__box{padding:20px 16px}
%S .sp26-eval__title{font-size:15px;line-height:22px}
%S .sp26-eval__list{flex-wrap:wrap}
%S .sp26-eval__item{flex:none;width:90px;padding:8px 0}
%S .sp26-eval__label{font-size:13px;line-height:18px}
%S .sp26-abox{padding:20px 0 8px}
%S .sp26-abox__card{padding:16px 20px;border-radius:8px}
%S .sp26-abox__top{column-gap:8px}
%S .sp26-abox__who{column-gap:8px}
%S .sp26-abox__info{row-gap:2px}
%S .sp26-abox__name{font-size:17px;line-height:22px;letter-spacing:-.017px}
%S .sp26-abox__role{font-size:13px;line-height:20px}
%S .sp26-abox__social{column-gap:8px}
%S .sp26-abox__bio{padding-top:12px;font-size:15px;line-height:22px}
%S .sp26-abox__more{font-size:13px;line-height:18px}
'''


def fill(c):
    return c.replace('%S', S).strip()


# CSS thân bài Gutenberg (P5, plan §6) — tách file riêng
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import article_css as AC
css += AC.CSS
tab += AC.TAB
mob += AC.MOB

st = b._by_id[sec]['settings']
st['_cssCustom'] = fill(css)
st['_cssCustom:tablet_portrait'] = fill(tab)
st['_cssCustom:mobile_landscape'] = fill(mob)

out = 'bricks-json/sp26-body.json'
json.dump(QCODES, open('../scratch/sp2026/qcodes.json', 'w'), ensure_ascii=False, indent=1)
if MISSING: sys.exit(f'Chưa có chữ ký stag cho {MISSING} → chạy sign_codes.py rồi build lại')
raw = json.dumps(b.to_list(), ensure_ascii=False, indent=2)
import sp26site; MAPF = sp26site.REHOST
if os.path.exists(MAPF):
    for k, v in json.load(open(MAPF)).items():
        raw = raw.replace(k, v)
open(out, 'w').write(raw)
print('wrote', out, len(b.elements), 'elements', '| còn localhost:', raw.count('localhost:3845'))
