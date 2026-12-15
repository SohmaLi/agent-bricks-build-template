"""Lấy cây node Figma qua REST (token .env) để tìm icon thiếu — chỉ đọc."""
import sys, json, urllib.request
sys.path.insert(0, 'scripts'); from lib.bricks_mcp import _get_config
KEY = 'p1CtXcV3TbVsq2coC3l6ix'; TOK = _get_config('FIGMA_ACCESS_TOKEN')
ids = sys.argv[1]
req = urllib.request.Request(f'https://api.figma.com/v1/files/{KEY}/nodes?ids={ids}', headers={'X-Figma-Token': TOK})
d = json.load(urllib.request.urlopen(req, timeout=120))
json.dump(d, open('../scratch/sp2026/figrest/nodes.json', 'w'))
def walk(n, path, out):
    b = n.get('absoluteBoundingBox') or {}
    w, h = round(b.get('width', 0)), round(b.get('height', 0))
    if n['type'] in ('INSTANCE', 'VECTOR', 'FRAME', 'GROUP', 'BOOLEAN_OPERATION', 'COMPONENT') and 0 < w <= 40 and 0 < h <= 40:
        out.append((n['id'], n['type'], n['name'], w, h, ' / '.join(path[-3:])))
        return
    for c in n.get('children', []): walk(c, path + [n['name']], out)
for k, v in d['nodes'].items():
    out = []; walk(v['document'], [], out)
    print('==', k, v['document']['name'], len(out))
    seen = set()
    for o in out:
        if (o[2], o[3], o[4], o[5]) in seen: continue
        seen.add((o[2], o[3], o[4], o[5])); print('  ', o)
