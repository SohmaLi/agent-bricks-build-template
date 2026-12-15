"""GB block 492504 "SinglePost - 2026 - Quảng cáo dịch vụ" — Figma 'VNX Blockquote / Quảng cáo dịch vụ'
(desktop 1470:46165 852px, mobile 1470:50629 343px). 1 template, biên tập viên nhập tiêu đề/nội dung/nút/icon trong editor.
CSS: mọi selector `#brxe-ROOT #brxe-EL` (2,0,0) + !important để thắng CSS bài của body template
(`#brxe-<body> .sp26-article :is(p,li) a…` 1,2,2 !important) và single_post_v2.css (§34b.2)."""
import json, re
R, H, I, T, B, X, N = 'qcroot', 'qchead', 'qcicon', 'qctitl', 'qcbody', 'qctext', 'qcbtn1'
import os as _o, sys as _s; _s.path.insert(0, _o.path.dirname(_o.path.dirname(_o.path.abspath(__file__)))); import sp26site
_m = json.load(open(sp26site.MEDIA)).get('sp26-promo-icon.png') or {'id': 492502, 'url': 'https://stag.vietnix.dev/wp-content/uploads/2026/12/sp26-promo-icon.png'}
ICON = {'id': _m['id'], 'filename': 'sp26-promo-icon.png', 'size': 'full', 'url': _m['url']}
TXT = ('<p>Nếu Shared Hosting là giải pháp bạn đang tìm kiếm vì chi phí hợp lý và phù hợp cho các website nhỏ, '
       'hãy tham khảo ngay dịch vụ <a href="#">Web Hosting</a> tại Vietnix.</p>')

def imp(css):
    return re.sub(r'\{([^{}]*)\}', lambda m: '{' + ';'.join(
        d if d.endswith('!important') else d + '!important' for d in (x.strip() for x in m.group(1).split(';')) if d) + '}', css)

S = lambda e: f'#brxe-{R} #brxe-{e}'
CSS = f'''
#brxe-{R}{{display:flex;flex-direction:column;align-items:stretch;width:100%;max-width:100%;margin:0;padding:24px 0 0;border:0;background:none;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
{S(H)}{{display:flex;flex-direction:row;align-items:center;gap:8px;width:100%;margin:0;padding:4px 20px 24px;border:0;border-radius:16px 16px 0 0;background:#dbeafe}}
{S(I)}{{display:block;flex:none;width:29px;height:24px;max-width:none;margin:0;padding:0;border:0;border-radius:0;object-fit:contain}}
{S(T)}{{margin:0;padding:0;font-size:16px;line-height:26px;font-weight:700;letter-spacing:0;color:#0071e5;text-align:left}}
{S(B)}{{position:relative;display:flex;flex-direction:column;align-items:flex-end;gap:12px;width:100%;margin:-20px 0 0;padding:20px;border:1px solid #93c5fd;border-radius:12px;background:linear-gradient(90deg,#fff 0%,#f0f9ff 100%)}}
{S(X)}{{align-self:stretch;width:100%;margin:0;padding:0;font-size:18px;line-height:28px;font-weight:400;letter-spacing:0;color:#1f2937;text-align:left}}
{S(X)} :is(p,li,span){{margin:0;padding:0;font-size:inherit;line-height:inherit;font-weight:inherit;color:inherit;text-align:left;letter-spacing:0}}
{S(X)} p+p{{margin-top:12px}}
{S(X)} a{{color:#0071e5;text-decoration:underline;text-underline-position:from-font}}
{S(X)} a:hover{{color:#005bb8}}
{S(X)} :is(b,strong){{font-weight:600}}
{S(N)}{{display:inline-flex;align-items:center;justify-content:center;gap:8px;width:auto;min-width:0;height:auto;margin:0;padding:8px 16px;border:0;border-radius:9999px;background:#007cfc;color:#fff;font-size:16px;line-height:24px;font-weight:500;letter-spacing:0;text-decoration:none;white-space:nowrap;box-shadow:none;transition:background-color .15s}}
{S(N)}:hover{{background:#0066d6;color:#fff}}
'''
MOB = f'''
#brxe-{R}{{padding-top:20px}}
{S(H)}{{gap:4px;padding:6px 16px 24px;border-radius:12px 12px 0 0}}
{S(B)}{{gap:8px;padding:16px;border-radius:8px}}
{S(X)}{{font-size:16px;line-height:24px}}
{S(N)}{{padding:8px 12px;font-size:15px;line-height:22px}}
'''
els = [
    {'id': R, 'name': 'block', 'parent': '0', 'children': [H, B], 'label': 'Quảng cáo dịch vụ',
     'settings': {'_cssCustom': imp(CSS).strip(), '_cssCustom:mobile_landscape': imp(MOB).strip()}},
    {'id': H, 'name': 'block', 'parent': R, 'children': [I, T], 'label': 'Tiêu đề', 'settings': {}},
    {'id': I, 'name': 'image', 'parent': H, 'children': [], 'label': 'Icon',
     'settings': {'image': ICON, 'caption': 'none', 'altText': '', '_gb_enable_native_editor': True,
                  '_gb_native_editor_label': 'Icon', '_gb_native_editor_group': 'Quảng cáo dịch vụ'}},
    {'id': T, 'name': 'heading', 'parent': H, 'children': [], 'label': 'Tên dịch vụ',
     'settings': {'text': 'Dịch vụ Hosting', 'tag': 'custom', 'customTag': 'p', '_gb_allowed_formats': ['bold']}},
    {'id': B, 'name': 'block', 'parent': R, 'children': [X, N], 'label': 'Nội dung', 'settings': {}},
    {'id': X, 'name': 'text', 'parent': B, 'children': [], 'label': 'Mô tả',
     'settings': {'text': TXT, '_gb_allowed_formats': ['bold', 'italic', 'link']}},
    {'id': N, 'name': 'button', 'parent': B, 'children': [], 'label': 'Nút',
     'settings': {'text': 'Liên hệ ngay!', 'link': {'type': 'external', 'url': '#'}, '_cssClasses': 'btn_tawk'}},
]
json.dump(els, open('bricks-json/sp26-gb-promo.json', 'w'), ensure_ascii=False, indent=2)
print('wrote', len(els))
