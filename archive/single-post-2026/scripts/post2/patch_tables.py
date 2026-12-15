import sys, json, re, random, string, importlib.util
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
S = '#brxe-aoadtf'
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
OLD = load('../scratch/sp2026/post2/article_css_tables_v1.py', 'old_ac')
NEW = load('../scratch/sp2026/article_css.py', 'new_ac')
fr = lambda c: c.replace('%S', S)
els = bm.get_template(494684)['elements']
json.dump(els, open('../scratch/sp2026/post2/body_live_before_tables.json', 'w'), ensure_ascii=False, indent=1)
assert len(els) == 75, len(els)
st = next(e for e in els if e['id'] == 'aoadtf')['settings']
for key, old, new in [('_cssCustom', OLD.imp(OLD.G10), NEW.imp(NEW.G10 + NEW.G10X)),
                      ('_cssCustom:mobile_landscape', OLD.imp(OLD.G10_MOB), NEW.imp(NEW.G10_MOB + NEW.G10X_MOB))]:
    o, n = fr(old), fr(new)
    assert st[key].count(o) == 1, (key, st[key].count(o))
    st[key] = st[key].replace(o, n)
# widget JS mới: lấy J10 từ build_body.py (không chạy cả file)
src = open('../scratch/sp2026/build_body.py').read()
J10 = re.search(r"J10 = r'''(.*?)'''", src, re.S).group(1)
ids = {e['id'] for e in els}
while True:
    nid = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(6))
    if nid not in ids: break
i = next(k for k, e in enumerate(els) if e['id'] == 'x0u6qm')
ref = els[i]
node = {'id': nid, 'name': 'code', 'parent': ref['parent'], 'children': [], 'settings': {'javascriptCode': J10, 'executeCode': True, '_display': 'none'},
        'label': 'JS – Bảng giá dạng thẻ: nhãn cột cho mobile'}
els.insert(i + 1, node)
if ref['parent'] not in (0, '0'):
    par = next(e for e in els if e['id'] == ref['parent']); par['children'].insert(par['children'].index('x0u6qm') + 1, nid)
print('x0u6qm parent', repr(ref['parent']), 'new', nid)
r = bm.set_template_content(494684, els, sync_css=True)
print(str(r)[:200])
els2 = bm.get_template(494684)['elements']
print('after', len(els2), 'code widgets', sum(1 for e in els2 if e['name'] == 'code'),
      'G10X in live', fr(NEW.imp(NEW.G10X)).strip()[:60] in next(e for e in els2 if e['id']=='aoadtf')['settings']['_cssCustom'])
