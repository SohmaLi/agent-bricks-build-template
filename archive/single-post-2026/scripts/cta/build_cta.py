"""GB block 492512 "SinglePost - 2026 - Banner CTA" — Figma component set Banner 86:38670 (2026-12-15).

1 template, 3 variant GutenBricks (`_gb_enable_variant`, biên tập viên chọn trong editor; attribute `_gb_current_variant`):
  the_xanh   Type=2 Theme=Default 86:38674 — thẻ nền gradient xanh, chữ trắng, nút cam (variant mặc định = phần tử đầu tiên)
  the_sang   Type=2 Theme=Light 1367:38302 — thẻ nền sáng, chữ xanh đậm, nút xanh
  banner_anh Type=1 82:8705 / 1367:38300 — ảnh banner ngang 750×79 bọc link (ảnh tông Default/Light đều là ảnh)
Figma không có bản mobile → ≤767 tự suy: thẻ xếp dọc (ảnh trên, nội dung dưới), cỡ chữ theo thang mobile của bài.
CSS: `#brxe-ROOT :is(#brxe-A,#brxe-B)` (2,0,0) + !important để thắng CSS bài (#brxe-<body> .sp26-article … 1,2,2 !important).
Breakpoint: `_cssCustom:mobile_landscape` = ≤767 trên site này (mobile_portrait = ≤478)."""
import json, re, os, sys

R = 'ctroot'
C1, O1, T1, L1, B1, I1 = 'ctcrd1', 'ctcon1', 'cttit1', 'ctlst1', 'ctbtn1', 'ctimg1'
C2, O2, T2, L2, B2, I2 = 'ctcrd2', 'ctcon2', 'cttit2', 'ctlst2', 'ctbtn2', 'ctimg2'
N3, I3 = 'ctbnr3', 'ctimg3'
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import sp26site
M = json.load(open(sp26site.MEDIA))
img = lambda k: {'id': M[k]['id'], 'filename': k, 'size': 'full', 'url': M[k]['url']}

TITLE = 'Tối ưu website ổn định và an toàn hơn với WordPress Hosting'
LIST = ('<ul><li>Cải thiện trải nghiệm người dùng và thứ hạng tìm kiếm</li>'
        '<li>Hiệu suất ổn định, yên tâm phát triển nội dung và kinh doanh</li>'
        '<li>Quà tặng theme và plugin bản quyền</li></ul>')
BTN = 'Tăng tốc website ngay →'
GROUP = 'Banner CTA'


def imp(css):
    return re.sub(r'\{([^{}]*)\}', lambda m: '{' + ';'.join(
        d if d.endswith('!important') else d + '!important' for d in (x.strip() for x in m.group(1).split(';')) if d) + '}', css)


def any_(*ids):
    return f'#brxe-{R} :is(' + ','.join(f'#brxe-{i}' for i in ids) + ')'


CARD, CON, TIT, LST, BT, IMG = any_(C1, C2), any_(O1, O2), any_(T1, T2), any_(L1, L2), any_(B1, B2), any_(I1, I2)
S = lambda e: f'#brxe-{R} #brxe-{e}'
CSS = f'''
#brxe-{R}{{display:block;width:100%;max-width:100%;margin:0;padding:20px 0 12px;border:0;background:none;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
{CARD}{{display:flex;flex-direction:row;align-items:center;gap:32px;width:100%;max-width:100%;margin:0;padding:20px;border:0;border-radius:12px;background:linear-gradient(90deg,#007cfc 0%,#0064cc 100%);overflow:hidden}}
{CON}{{display:flex;flex-direction:column;align-items:flex-start;gap:16px;flex:1 1 0;width:auto;min-width:0;margin:0;padding:0}}
{TIT}{{margin:0;padding:0;font-size:20px;line-height:26px;font-weight:600;letter-spacing:-.02px;color:#fff;text-align:left}}
{LST}{{width:100%;margin:0;padding:0;font-size:18px;line-height:28px;font-weight:400;letter-spacing:-.14px;color:#fff;text-align:left}}
{LST} :is(ul,ol){{margin:0;padding:0 0 0 27px;list-style-position:outside}}
{LST} ul{{list-style-type:disc}}
{LST} ol{{list-style-type:decimal}}
{LST} :is(li,p,span){{margin:0;padding:0;font-size:inherit;line-height:inherit;font-weight:inherit;letter-spacing:inherit;color:inherit;text-align:left;background:none}}
{LST} li::before{{content:none;display:none}}
{LST} li::marker{{color:inherit}}
{LST} p+p{{margin-top:8px}}
{LST} a{{color:inherit;text-decoration:underline;text-underline-position:from-font}}
{LST} :is(b,strong){{font-weight:600}}
{BT}{{display:inline-flex;align-items:center;justify-content:center;gap:8px;width:auto;min-width:0;height:auto;margin:0;padding:8px 12px;border:0;border-radius:8px;background:linear-gradient(100deg,#ff8600 0%,#ffb300 100%);color:#fff;font-size:16px;line-height:24px;font-weight:500;letter-spacing:0;text-decoration:none;white-space:nowrap;box-shadow:none;transition:filter .15s}}
{BT}:hover{{filter:brightness(1.06);color:#fff}}
{IMG}{{display:block;flex:0 1 300px;width:300px;max-width:100%;min-width:0;height:auto;margin:0;padding:0;border:0;border-radius:0;object-fit:contain}}
{S(C2)}{{background:linear-gradient(90deg,#f3f8ff 0%,#ddeeff 100%)}}
{S(T2)}{{color:#12376b}}
{S(L2)}{{color:#234362}}
{S(B2)}{{background:#007cfc}}
{S(B2)}:hover{{filter:none;background:#0066d6}}
{S(N3)}{{display:block;width:100%;max-width:100%;margin:0;padding:0;border:0;background:none;line-height:0;text-decoration:none}}
{S(I3)}{{display:block;width:100%;max-width:100%;height:auto;margin:0;padding:0;border:0;border-radius:0;transition:opacity .15s}}
{S(N3)}:hover #brxe-{I3}{{opacity:.92}}
'''
TAB = f'''
{CARD}{{gap:24px}}
{IMG}{{flex-basis:240px;width:240px}}
'''
MOB = f'''
#brxe-{R}{{padding:16px 0 8px}}
{CARD}{{flex-direction:column;align-items:stretch;gap:16px;padding:16px;border-radius:8px}}
{IMG}{{order:-1;flex:none;align-self:center;width:100%;max-width:240px}}
{CON}{{flex:none;gap:12px}}
{TIT}{{font-size:18px;line-height:24px;letter-spacing:-.018px}}
{LST}{{font-size:16px;line-height:24px;letter-spacing:0}}
{LST} :is(ul,ol){{padding-left:24px}}
{BT}{{padding:8px 12px;font-size:15px;line-height:22px}}
'''


def card(c, o, t, l, b, i, vname, vlabel, image):
    return [
        {'id': c, 'name': 'block', 'parent': R, 'children': [o, i], 'label': vlabel,
         'settings': {'_gb_enable_variant': True, '_gb_variant_name': vname, '_gb_variant_label': vlabel}},
        {'id': o, 'name': 'block', 'parent': c, 'children': [t, l, b], 'label': 'Nội dung', 'settings': {}},
        {'id': t, 'name': 'heading', 'parent': o, 'children': [], 'label': 'Tiêu đề',
         'settings': {'text': TITLE, 'tag': 'custom', 'customTag': 'p', '_gb_allowed_formats': ['bold']}},
        {'id': l, 'name': 'text', 'parent': o, 'children': [], 'label': 'Danh sách lợi ích',
         'settings': {'text': LIST, '_gb_allowed_formats': ['bold', 'italic', 'link']}},
        {'id': b, 'name': 'button', 'parent': o, 'children': [], 'label': 'Nút',
         'settings': {'text': BTN, 'link': {'type': 'external', 'url': '#'}}},
        {'id': i, 'name': 'image', 'parent': c, 'children': [], 'label': 'Ảnh minh hoạ',
         'settings': {'image': img(image), 'caption': 'none', '_gb_enable_native_editor': True,
                      '_gb_native_editor_label': f'Ảnh – {vlabel}', '_gb_native_editor_group': GROUP}},
    ]


els = [{'id': R, 'name': 'block', 'parent': '0', 'children': [C1, C2, N3], 'label': 'Banner CTA',
        'settings': {'_cssCustom': imp(CSS).strip(), '_cssCustom:tablet_portrait': imp(TAB).strip(),
                     '_cssCustom:mobile_landscape': imp(MOB).strip()}}]
els += card(C1, O1, T1, L1, B1, I1, 'the_xanh', 'Thẻ – nền xanh', 'sp26-cta-card.webp')
els += card(C2, O2, T2, L2, B2, I2, 'the_sang', 'Thẻ – nền sáng', 'sp26-cta-card-light.webp')
els += [
    {'id': N3, 'name': 'block', 'parent': R, 'children': [I3], 'label': 'Banner ảnh',
     'settings': {'tag': 'a', 'link': {'type': 'external', 'url': '#'},
                  '_gb_enable_variant': True, '_gb_variant_name': 'banner_anh', '_gb_variant_label': 'Banner ảnh'}},
    {'id': I3, 'name': 'image', 'parent': N3, 'children': [], 'label': 'Ảnh banner',
     'settings': {'image': img('sp26-cta-banner.webp'), 'caption': 'none', '_gb_enable_native_editor': True,
                  '_gb_native_editor_label': 'Ảnh banner (750×79)', '_gb_native_editor_group': GROUP}},
]
json.dump(els, open('bricks-json/sp26-gb-cta.json', 'w'), ensure_ascii=False, indent=2)
print('wrote', len(els))
