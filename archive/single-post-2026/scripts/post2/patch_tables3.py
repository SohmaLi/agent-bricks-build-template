import sys, importlib.util
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
S = '#brxe-aoadtf'
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
OLD = load(sys.argv[1], 'old_ac'); NEW = load('../scratch/sp2026/article_css.py', 'new_ac')
fr = lambda c: c.replace('%S', S)
els = bm.get_template(494684)['elements']; assert len(els) == 76
st = next(e for e in els if e['id'] == 'aoadtf')['settings']
for key, g in [('_cssCustom', 'G10X'), ('_cssCustom:mobile_landscape', 'G10X_MOB')]:
    o, n = fr(OLD.imp(getattr(OLD, g))), fr(NEW.imp(getattr(NEW, g)))
    assert st[key].count(o) == 1, key
    st[key] = st[key].replace(o, n)
bm.set_template_content(494684, els, sync_css=True)
e2 = bm.get_template(494684)['elements']; s2 = next(e for e in e2 if e['id']=='aoadtf')['settings']
print(len(e2), sum(1 for e in e2 if e['name'] == 'code'), fr(NEW.imp(NEW.G10X)) in s2['_cssCustom'], fr(NEW.imp(NEW.G10X_MOB)) in s2['_cssCustom:mobile_landscape'])
