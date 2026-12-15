"""Upload ảnh SP2026 lên Media PROD (bridge upload_media). Ghi rehost-map-vietnix.vn.json + media-vietnix.vn.json. Chạy từ todo/."""
import sys, json, os, glob
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
assert bm._get_config('WP_URL').rstrip('/') == 'https://vietnix.vn'
D = '../scratch/sp2026/'
stag_map = json.load(open(D + 'rehost-map.json'))
loc = {os.path.basename(p): p for p in glob.glob(D + 'figrest/out/*') + glob.glob(D + 'p2/svg/*') + glob.glob(D + '**/*.svg', recursive=True)}
RF, MF = D + 'rehost-map-vietnix.vn.json', D + 'media-vietnix.vn.json'
rmap = json.load(open(RF)) if os.path.exists(RF) else {}
media = json.load(open(MF)) if os.path.exists(MF) else {}
for k, v in stag_map.items():
    if k in rmap: continue
    fn = os.path.basename(v); r = bm.upload_media(fn, open(loc[fn], 'rb').read())
    rmap[k] = r['url']; print(fn, r.get('attachment_id'), r['url'][-60:])
    json.dump(rmap, open(RF, 'w'), indent=1)
stag_media = json.load(open(D + 'cta/media-stag.json'))
extra = {**{fn: (D + 'cta/' + fn, m['w'], m['h']) for fn, m in stag_media.items()}, 'sp26-promo-icon.png': (D + 'promo/sp26-promo-icon.png', None, None)}
for fn, (path, w, h) in extra.items():
    if fn in media: continue
    r = bm.upload_media(fn, open(path, 'rb').read())
    media[fn] = {'id': r['attachment_id'], 'url': r['url'], 'w': w, 'h': h}; print(fn, r['attachment_id'], r['url'])
    json.dump(media, open(MF, 'w'), indent=1)
print('rehost', len(rmap), 'media', len(media))
