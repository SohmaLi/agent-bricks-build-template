#!/usr/bin/env python3
"""SinglePost 2026 — Bài viết liên quan (template 494686). Chạy từ todo/:
../.venv/bin/python ../scratch/sp2026/build_related.py
Figma: desktop 1470:46348 · tablet 1470:52242 · mobile 1470:50922
Desktop/tablet: 3 card dọc (ảnh 200, meta, tiêu đề 2 dòng). Mobile ≤767: danh sách ngang (thumb 96×64, tiêu đề trước, meta có icon lịch).
Query như V4 275375 (cùng chuyên mục, bỏ bài hiện tại, orderby relevance) nhưng 3 bài thay 4.
Đặt trong khung .sp26-page của shell (đã có section bọc) → section này dùng tag div, không lồng <section>.
"""
import sys, json
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing

NO_PAD = spacing(all_='0')
b = B()

sec = b.el('section', '0', label='Bài viết liên quan', tag='div', settings={
    '_padding': NO_PAD, '_cssClasses': 'sp26-rel'})
wrap = b.container(sec, label='Khung bài liên quan', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD, '_alignItems': 'stretch', '_rowGap': '0'})
b.heading(wrap, 'Bài viết liên quan', tag='h2', label='Tiêu đề', settings={'_cssClasses': 'sp26-rel__title'})
b.block(wrap, display='block', label='Divider', extra={'_cssClasses': 'sp26-rel__divider'})
lst = b.block(wrap, display='grid', label='Danh sách 3 bài', extra={'_cssClasses': 'sp26-rel__list'})
card = b.block(lst, direction='column', align='stretch', label='Card bài (loop 3 bài cùng chuyên mục)', extra={
    '_cssClasses': 'sp26-rcard', '_flexWrap': 'nowrap', 'hasLoop': True, 'query': {
        'objectType': 'post', 'post_type': ['post'], 'posts_per_page': '3', 'orderby': 'relevance',
        'tax_query_advanced': [{'id': rid(), 'taxonomy': 'category', 'field': 'name',
                                'terms': '{post_terms_category}'}],
        'exclude_current_post': True, 'ignore_sticky_posts': True, 'disable_query_merge': True}})
b.el('image', card, label='Ảnh đại diện', settings={
    'image': {'useDynamicData': '{featured_image}', 'size': 'medium_large'},
    'altText': '{post_title}', 'link': {'type': 'external', 'url': '{post_url}'}, 'caption': 'none',
    '_cssClasses': 'sp26-rcard__thumb'})
body = b.block(card, direction='column', align='stretch', label='Nội dung card', extra={
    '_cssClasses': 'sp26-rcard__body', '_flexWrap': 'nowrap'})
b.el('shortcode', body, label='Ngày • thời gian đọc', settings={
    'shortcode': '<span class="sp26-rcard__date">{post_date:d/m/Y}</span><span class="sp26-rcard__dot" aria-hidden="true"></span>'
                 '<span class="sp26-rcard__read">[vnx_reading_time rule="220"]phút đọc[/vnx_reading_time]</span>',
    '_cssClasses': 'sp26-rcard__meta'})
b.heading(body, '<a href="{post_url}">{post_title}</a>', tag='h3', label='Tiêu đề bài',
          settings={'_cssClasses': 'sp26-rcard__title'})


def _uri(svg):
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'


IC_CAL = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M4.66667 1.16667V3.5M9.33333 1.16667V3.5M1.75 5.83333H12.25M2.91667 2.33333H11.0833C11.7277 2.33333 12.25 2.85567 12.25 3.5V11.6667C12.25 12.311 11.7277 12.8333 11.0833 12.8333H2.91667C2.27233 12.8333 1.75 12.311 1.75 11.6667V3.5C1.75 2.85567 2.27233 2.33333 2.91667 2.33333Z" stroke-width="1.16667" stroke-linecap="round" stroke-linejoin="round" stroke="#6B7280"/></svg>')

S = '#brxe-' + sec
css = '''
%S{width:100%;padding:48px 0}
%S .sp26-rel__title{margin:0;font-size:32px;line-height:38px;font-weight:600;letter-spacing:-.2px;color:#1f2937}
%S .sp26-rel__divider{width:100%;height:1px;margin:23.5px 0;background:#f1f5f9}
%S .sp26-rel__list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px;width:100%}
%S .sp26-rcard{min-width:0;row-gap:0}
%S .sp26-rcard__thumb{display:block;width:100%;height:200px;overflow:hidden;border-radius:8px;background:#f3f4f6}
%S .sp26-rcard__thumb img,%S img.sp26-rcard__thumb{display:block;width:100%;height:200px;object-fit:cover;border-radius:8px;transition:transform .3s}
%S .sp26-rcard:hover .sp26-rcard__thumb img,%S .sp26-rcard:hover img.sp26-rcard__thumb{transform:scale(1.03)}
%S .sp26-rcard__body{min-width:0;row-gap:0}
%S .sp26-rcard__meta{display:flex;align-items:center;gap:4px;padding-top:16px;font-size:14px;line-height:21px;font-weight:700;color:#727272;white-space:nowrap}
%S .sp26-rcard__dot{flex:none;width:5px;height:5px;border-radius:50%;background:#d9d9d9}
%S .sp26-rcard__title{margin:0;padding-top:6px;font-size:18px;line-height:24px;font-weight:600;letter-spacing:-.14px;color:#1f2937}
%S .sp26-rcard__title a{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;color:inherit;text-decoration:none}
%S .sp26-rcard__title a:hover{color:#0071e5}
'''
tab = '''
%S{padding:40px 0}
%S .sp26-rel__title{font-size:28px;line-height:34px}
%S .sp26-rel__divider{margin:21.5px 0}
%S .sp26-rcard__meta{font-weight:400;line-height:18px}
%S .sp26-rcard__title{font-size:17px}
'''
mob = '''
%S{padding:32px 0}
%S .sp26-rel__title{font-size:24px;line-height:30px}
%S .sp26-rel__divider{margin:19.5px 0}
%S .sp26-rel__list{grid-template-columns:minmax(0,1fr);gap:16px}
%S .sp26-rcard{flex-direction:row;align-items:flex-start;column-gap:12px}
%S .sp26-rcard__thumb,%S .sp26-rcard__thumb img,%S img.sp26-rcard__thumb{flex:none;width:96px;height:64px;border-radius:4px}
%S .sp26-rcard__body{flex:1 1 0}
%S .sp26-rcard__meta{order:2;padding-top:8px;font-size:12px;line-height:18px;letter-spacing:-.012px}
%S .sp26-rcard__meta::before{content:"";flex:none;width:14px;height:14px;background:%CAL center/14px no-repeat}
%S .sp26-rcard__dot{width:4px;height:4px}
%S .sp26-rcard__title{order:1;padding-top:0;font-size:14px;line-height:20px;letter-spacing:-.12px}
'''


def fill(c):
    return c.replace('%S', S).replace('%CAL', IC_CAL).strip()


st = b._by_id[sec]['settings']
st['_cssCustom'] = fill(css)
st['_cssCustom:tablet_portrait'] = fill(tab)
st['_cssCustom:mobile_landscape'] = fill(mob)

out = 'bricks-json/sp26-related.json'
json.dump(b.to_list(), open(out, 'w'), ensure_ascii=False, indent=2)
print('wrote', out, len(b.elements), 'elements')
