"""GB block 492514 "SinglePost - 2026 - Thông tin liên hệ" — Figma Paragraph desktop I1524:50940;82:8650 (852),
mobile 1470:50881 (343) trong bài mẫu 1470:45971 (2026-12-15).

Figma: nhãn "Thông tin liên hệ:" Inter 600 16/26, cách 16 (paragraphSpacing), rồi 4 dòng 400 16/26 liền nhau, màu #1f2937,
link không tô màu (chữ thường). Khung Paragraph có padding-top 16 (mobile 12 theo thang bài).
Breakpoint ≤767 = `_cssCustom:mobile_landscape` trên site này."""
import json, re

R, H, B = 'lhroot', 'lhhead', 'lhbody'
BODY = ('<p>Website: <a href="https://vietnix.vn/">https://vietnix.vn/</a></p>'
        '<p>Hotline: <a href="tel:18001093">1800 1093</a></p>'
        '<p>Email: <a href="mailto:sales@vietnix.vn">sales@vietnix.vn</a></p>'
        '<p>Địa chỉ: 265 Hồng Lạc, Phường Bảy Hiền, Thành Phố Hồ Chí Minh</p>')


def imp(css):
    return re.sub(r'\{([^{}]*)\}', lambda m: '{' + ';'.join(
        d if d.endswith('!important') else d + '!important' for d in (x.strip() for x in m.group(1).split(';')) if d) + '}', css)


S = lambda e: f'#brxe-{R} #brxe-{e}'
CSS = f'''
#brxe-{R}{{display:block;width:100%;max-width:100%;margin:0;padding:16px 0 0;border:0;background:none;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1f2937}}
{S(H)}{{margin:0 0 16px;padding:0;font-size:16px;line-height:26px;font-weight:600;letter-spacing:0;color:#1f2937;text-align:left}}
{S(B)}{{margin:0;padding:0;font-size:16px;line-height:26px;font-weight:400;letter-spacing:0;color:#1f2937;text-align:left}}
{S(B)} :is(p,li,span){{margin:0;padding:0;font-size:inherit;line-height:inherit;font-weight:inherit;letter-spacing:inherit;color:inherit;text-align:left;background:none;border:0}}
{S(B)} p::before{{content:none;display:none}}
{S(B)} a{{color:inherit;text-decoration:none;overflow-wrap:anywhere}}
{S(B)} a:hover{{color:#0071e5;text-decoration:underline;text-underline-position:from-font}}
{S(B)} :is(b,strong){{font-weight:600}}
'''
MOB = f'''
#brxe-{R}{{padding-top:12px}}
'''
els = [
    {'id': R, 'name': 'block', 'parent': '0', 'children': [H, B], 'label': 'Thông tin liên hệ',
     'settings': {'_cssCustom': imp(CSS).strip(), '_cssCustom:mobile_landscape': imp(MOB).strip()}},
    {'id': H, 'name': 'heading', 'parent': R, 'children': [], 'label': 'Nhãn',
     'settings': {'text': 'Thông tin liên hệ:', 'tag': 'custom', 'customTag': 'p', '_gb_allowed_formats': ['bold']}},
    {'id': B, 'name': 'text', 'parent': R, 'children': [], 'label': 'Website / Hotline / Email / Địa chỉ',
     'settings': {'text': BODY, '_gb_allowed_formats': ['bold', 'italic', 'link']}},
]
json.dump(els, open('bricks-json/sp26-gb-contact.json', 'w'), ensure_ascii=False, indent=2)
print('wrote', len(els))
