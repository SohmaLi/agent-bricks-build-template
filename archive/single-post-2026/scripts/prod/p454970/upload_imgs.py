"""Upload 4 ảnh nội dung bài mẫu (đã xuất từ Figma ở phiên stag) lên Media PROD → post2/images-vietnix.vn.json. Chạy từ todo/."""
import sys, json, os
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
assert bm._get_config('WP_URL').rstrip('/') == 'https://vietnix.vn'
D = '../scratch/sp2026/post2/'; OUT = D + 'images-vietnix.vn.json'
stag = json.load(open(D + 'images.json')); res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for k, v in stag.items():
    if k in res: continue
    fn = v['url'].split('/')[-1]; local = D + fn[len('sp26-'):-len('-w.webp')] + '.webp'
    r = bm.upload_media(fn, open(local, 'rb').read())
    res[k] = {**v, 'id': r['attachment_id'], 'url': r['url']}; print(fn, r['attachment_id'], r['url'])
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
