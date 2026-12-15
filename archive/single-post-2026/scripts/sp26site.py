"""Chọn file phụ thuộc site theo WP_URL trong .env (2026-12-15). stag giữ tên file cũ, site khác: <tên>-<host>.json.
- REHOST: map URL Figma cache → URL media của site   - MEDIA: ảnh CTA/promo (id+url)   - SIGF: chữ ký queryEditor (salt riêng từng site)"""
import os, sys
from urllib.parse import urlparse
D = os.path.dirname(os.path.abspath(__file__))
_T = os.path.join(D, '..', '..', 'todo', 'scripts')
if _T not in sys.path: sys.path.insert(0, _T)
from lib.bricks_mcp import _get_config
HOST = urlparse(_get_config('WP_URL')).hostname
STAG = HOST == 'stag.vietnix.dev'
REHOST = os.path.join(D, 'rehost-map.json' if STAG else f'rehost-map-{HOST}.json')
MEDIA = os.path.join(D, 'cta', 'media.json') if STAG else os.path.join(D, f'media-{HOST}.json')
SIGF = os.path.join(D, 'sig-stag.json' if STAG else f'sig-{HOST}.json')
