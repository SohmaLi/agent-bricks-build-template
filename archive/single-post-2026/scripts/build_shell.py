#!/usr/bin/env python3
"""SinglePost 2026 — shell (template 494682). Chạy từ todo/:
../.venv/bin/python ../scratch/sp2026/build_shell.py
"""
import sys, json, copy
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing
from lib import bricks_mcp as m

MAP = json.load(open('plans/template_mapping.json'))
T = {k: str(v['template_id']) for k, v in MAP.items() if 'template_id' in v}

b = B()

# ── 1. Thanh tiến trình đọc (Figma 1514:50594) — sticky ngay dưới nav site
prog = b.el('section', '0', label='Tiến trình đọc', tag='div', settings={
    '_position': 'sticky', '_top': '121px', '_top:tablet_portrait': '65px',  # = chiều cao #brx-header site (đo 2026-12-14)
    '_zIndex': '10', '_padding': spacing(all_='0'), '_width': '100%',
    '_cssClasses': 'sp26-progress',
})
bar = b.el('post-reading-progress-bar', prog, label='Progress bar', settings={
    'contentSelector': '.sp26-article', 'barPosition': 'top',
    'barHeight': '4px',
    'barColor': {'raw': 'rgba(0, 124, 252, 0.75)'},
    'barBackgroundColor': {'hex': '#f3f4f6'},
    '_position': 'static',
})
b.set_css(bar, '%root%{display:block;width:100%;border:0;border-radius:0;appearance:none;-webkit-appearance:none}')

# ── 2. Khung trang (div, không phải <section> để không lồng section của template con)
page = b.el('section', '0', label='Trang bài viết', tag='div', settings={
    # bottom 40 = phần thanh hỗ trợ (hotline/ticket/live chat) của footer site đè lên trang (margin âm 40, đo 2026-12-14)
    '_padding': spacing(top='0', right='0', bottom='40px', left='0'), '_cssClasses': 'sp26-page',
})
wrap = b.container(page, label='Khung 1200', settings={
    '_widthMax': '1200px',
    '_padding': spacing(top='0', right='24px', bottom='0', left='24px'),
    '_padding:tablet_portrait': spacing(top='0', right='24px', bottom='0', left='24px'),
    '_padding:mobile_portrait': spacing(top='0', right='16px', bottom='0', left='16px'),
    '_alignItems': 'stretch', '_cssClasses': 'sp26-page__wrap',
})
b.el('template', wrap, label='Header bài', settings={'template': T['header']})
lay = b.block(wrap, direction='row', align='stretch', label='Lưới 2 cột',
              extra={'_width': '100%', '_flexWrap': 'nowrap', '_cssClasses': 'sp26-layout'})
b.set_css(lay, '%root%{display:flex;flex-direction:row;flex-wrap:nowrap;align-items:stretch}')
lay_tab = ('%root%{flex-direction:column}'
           '%root% > .sp26-layout__aside{order:-1;flex:none;width:auto;max-width:none;position:sticky;top:77px;z-index:5;'
           'margin-left:-24px;margin-right:-24px;padding-left:24px;padding-right:24px;background:#fff;transition:box-shadow .15s}'
           '%root% > .sp26-layout__aside.is-stuck{box-shadow:0 -12px 0 #fff,0 4px 1px rgba(0,0,0,.02),0 4px 2px rgba(0,0,0,.05)}'
           '%root% > .sp26-layout__main{max-width:none}').replace('%root%', '#brxe-' + lay)
b._by_id[lay]['settings']['_cssCustom:tablet_portrait'] = lay_tab
# Figma 881:38264: dải NỘI DUNG full-width (wrap mobile pad 16)
b._by_id[lay]['settings']['_cssCustom:mobile_portrait'] = ('%root% > .sp26-layout__aside{margin-left:-16px;margin-right:-16px;padding-left:16px;padding-right:16px}').replace('%root%', '#brxe-' + lay)
# class post_content: script tracking V4 (click_position) nhận vùng nội dung bằng class này
b.el('template', lay, label='Nội dung bài', settings={
    'template': T['body'], '_cssClasses': 'sp26-layout__main post_content'})
side = b.el('template', lay, label='Sidebar (TOC + bài tiếp theo)', settings={
    'template': T['sidebar'], '_cssClasses': 'sp26-layout__aside'})
# Kích thước cột (class đặt trên template element → CSS ở element lưới)
b._by_id[lay]['settings']['_cssCustom'] += (
    '%root% > .sp26-layout__main{flex:1 1 0;min-width:0;max-width:852px}'
    '%root% > .sp26-layout__aside{flex:0 0 300px;width:300px;min-width:0;display:flex;flex-direction:column}'
).replace('%root%', '#brxe-' + lay)
b.el('template', wrap, label='Bài viết liên quan', settings={'template': T['related']})

# ── 3. Back-to-top dùng lại template cũ (chỉ tham chiếu, không sửa)
b.el('template', '0', label='BTT (template cũ 273122)', settings={'template': '273122'})

# ── 4. Tracking GTM — copy nguyên từ V4 275356 (xclokv + hdouim), đổi ID
v4 = {e['id']: e for e in m.get_template(275356)['elements']}
LABELS = {
    'xclokv': 'Tracking GTM (copy V4) — ẩn',
    'zdomgt': 'List category', 'siqxox': 'Thông tin bài cho dataLayer',
    'uvvwft': 'JS – Tracking: lưu nguồn tìm kiếm Blog (sessionStorage)',
    'sxudpr': 'JS – Tracking: post_detail_load (dataLayer) — các event khác do tool DataLayer Manager',
    'hdouim': 'JS – (copy V4) dời TOC trong Featured snippet + FAQ Rank Math thu/mở',
}

def clone(oid, parent):
    src = v4[oid]
    nid = rid()
    node = {'id': nid, 'name': src['name'], 'parent': parent, 'children': [],
            'settings': copy.deepcopy(src['settings'])}
    if oid in LABELS or src.get('label'):
        node['label'] = LABELS.get(oid, src.get('label'))
    b.elements.append(node)
    b._by_id[nid] = node
    if parent != '0':
        b._by_id[parent]['children'].append(nid)
    for c in src['children']:
        clone(c, nid)
    return nid

clone('xclokv', '0')
# 2026-12-14: template KHÔNG gắn JS tracking — mọi event dataLayer do tool DataLayer Manager (vietnix-center) đẩy.
#   Bỏ 2 code widget copy từ V4 (uvvwft sessionStorage, sxudpr post_detail_load/click_to_landing_page);
#   giữ khối ẩn .vnx_list_category/.vnx_information vì rule của tool đọc chuyên mục từ đó.
_drop = {e['id'] for e in b.elements if e['name'] == 'code' and e.get('label', '').startswith('JS – Tracking')}
for e in b.elements:
    e['children'] = [c for c in e['children'] if c not in _drop]
    if e.get('label', '').startswith('Tracking GTM'):
        e['label'] = 'Dữ liệu ẩn cho tool DataLayer Manager (chuyên mục + thông tin bài) — không có JS'
b.elements = [e for e in b.elements if e['id'] not in _drop]
for _i in _drop:
    b._by_id.pop(_i, None)
clone('hdouim', '0')

# ── 5. Ký lại queryEditor đã copy (chữ ký V4 tạo bằng salt site khác → stag báo Invalid signature,
#       loop "List category" rơi về query mặc định = mọi chuyên mục). Chữ ký stag lấy từ sig-stag.json
#       (ghi bởi sign_codes.py theo md5(code)); code chưa ký được thêm vào qcodes.json → chạy sign_codes.py rồi build lại.
import hashlib
import os, sp26site; SIG = json.load(open(sp26site.SIGF)) if os.path.exists(sp26site.SIGF) else {}
QF = '../scratch/sp2026/qcodes.json'
qcodes = json.load(open(QF))
missing = []
for e in b.elements:
    q = e['settings'].get('query') or {}
    if q.get('useQueryEditor') and q.get('queryEditor'):
        h = hashlib.md5(q['queryEditor'].encode()).hexdigest()
        if h in SIG:
            q.update(SIG[h])
        else:
            missing.append(e['id'])
            if q['queryEditor'] not in qcodes:
                qcodes.append(q['queryEditor'])
if missing:
    json.dump(qcodes, open(QF, 'w'), ensure_ascii=False, indent=1)
    print('⚠️ queryEditor chưa có chữ ký stag:', missing, '→ chạy sign_codes.py rồi build lại')

out = '../todo/bricks-json/sp26-shell.json' if False else 'bricks-json/sp26-shell.json'
json.dump(b.to_list(), open(out, 'w'), ensure_ascii=False, indent=2)
print('wrote', out, len(b.elements), 'elements')
