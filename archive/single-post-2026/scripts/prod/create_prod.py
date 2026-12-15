"""PROD vietnix.vn (2026-12-15): snapshot template cần bảo vệ + tạo 7 template SinglePost 2026 (không tạo bài, không điều kiện).
GB block tạo riêng bằng cta/create_gb_multi.py. Chạy từ todo/."""
import sys, json, hashlib
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
assert bm._get_config('WP_URL').rstrip('/') == 'https://vietnix.vn'
PROTECT = [275356, 275381, 275375, 365714, 365715, 480025, 407669, 273122, 384122, 474941, 275371]
snap = {}
for tid in PROTECT:
    t = bm.get_template(tid)
    snap[tid] = hashlib.sha1(json.dumps([t.get('elements'), t.get('page_settings')], sort_keys=True).encode()).hexdigest()
json.dump(snap, open('../scratch/sp2026/prod/protect_before.json', 'w'), indent=1)
print('snapshot', len(snap))
T = [('shell', 'content', 'Single Post'), ('header', 'section', 'Header'), ('body', 'section', 'Nội dung'),
     ('sidebar', 'section', 'Sidebar'), ('related', 'section', 'Bài viết liên quan'),
     ('popup-rate', 'popup', 'Popup Đánh giá'), ('popup-thanks', 'popup', 'Popup Cảm ơn')]
mapping = {}
for key, typ, name in T:
    r = bm.create_template(title=f'SinglePost - 2026 - {name}', template_type=typ)
    mapping[key] = {'template_id': r['template_id'], 'type': typ, 'json': f'bricks-json/sp26-{key}.json'}
    print(key, r['template_id'])
mapping['page'] = {'page_id': 133933, 'url': 'https://vietnix.vn/?p=133933',
                   'note': 'bài đã publish trên prod — CHỈ dùng làm preview template, không gắn điều kiện'}
json.dump(mapping, open('../scratch/sp2026/prod/mapping_new.json', 'w'), ensure_ascii=False, indent=1)
