"""Xuất 4 ảnh nội dung từ Figma (REST, scale 2) → webp → WP Media. Ghi images.json."""
import sys, json, io, urllib.request, urllib.parse
sys.path.insert(0, 'scripts')
from PIL import Image
from lib.bricks_mcp import _get_config
from lib import bricks_mcp as bm
OUT = '../scratch/sp2026/post2/'
IMGS = [('I1470:46022;796:26622', 'vps-la-gi', 'VPS là gì'),
        ('I1470:46029;796:26622', 'nguyen-ly-hoat-dong-vps', 'Nguyên lý hoạt động của máy chủ ảo VPS'),
        ('I1470:46039;796:26622', 'phan-loai-vps-theo-muc-do-quan-tri', 'Phân loại VPS theo mức độ quản trị'),
        ('I1470:46044;796:26622', 'cau-hinh-vps-toi-uu', 'Minh họa cấu hình VPS tối ưu')]
tok = _get_config('FIGMA_ACCESS_TOKEN')
ids = ','.join(i for i, _, _ in IMGS)
u = 'https://api.figma.com/v1/images/p1CtXcV3TbVsq2coC3l6ix?' + urllib.parse.urlencode({'ids': ids, 'format': 'png', 'scale': 2})
links = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'X-Figma-Token': tok}), timeout=180))['images']
res = {}
for nid, slug, alt in IMGS:
    png = urllib.request.urlopen(links[nid], timeout=120).read()
    src = Image.open(io.BytesIO(png)).convert('RGBA')
    im = Image.new('RGB', src.size, (255, 255, 255)); im.paste(src, mask=src.split()[3])  # góc bo trong suốt → nền trắng (tránh góc đen)
    buf = io.BytesIO(); im.save(buf, 'WEBP', quality=82); data = buf.getvalue()
    open(OUT + slug + '.webp', 'wb').write(data)
    r = bm.upload_media(f'sp26-{slug}-w.webp', data)
    res[nid] = {'id': r.get('attachment_id'), 'url': r.get('url'), 'w': im.width, 'h': im.height, 'alt': alt, 'kb': len(data) // 1024}
    print(slug, res[nid])
json.dump(res, open(OUT + 'images.json', 'w'), ensure_ascii=False, indent=1)
