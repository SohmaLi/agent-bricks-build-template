"""Export SVG node Figma qua REST (/v1/images, format=svg) → figrest/out/<tên>.svg. Chỉ đọc Figma."""
import sys, json, urllib.request, os
sys.path.insert(0, 'scripts'); from lib.bricks_mcp import _get_config
TOK = _get_config('FIGMA_ACCESS_TOKEN'); K = 'p1CtXcV3TbVsq2coC3l6ix'; OUT = '../scratch/sp2026/figrest/out/'
os.makedirs(OUT, exist_ok=True)
M = json.loads(sys.argv[1])  # {name: node_id}
from urllib.parse import quote
u = f'https://api.figma.com/v1/images/{K}?format=svg&svg_include_id=false&svg_outline_text=true&ids=' + quote(','.join(M.values()))
r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'X-Figma-Token': TOK}), timeout=180))
assert not r.get('err'), r
for name, nid in M.items():
    url = r['images'].get(nid)
    if not url: print('NO IMAGE', name, nid); continue
    b = urllib.request.urlopen(url, timeout=120).read()
    open(OUT + name + '.svg', 'wb').write(b); print(name, nid, len(b))
