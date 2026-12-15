import sys, json, importlib.util
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as bm
S = '#brxe-aoadtf'
def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
OLD = load('../scratch/sp2026/post2/article_css_tables_v1.py', 'old_ac'); NEW = load('../scratch/sp2026/article_css.py', 'new_ac')
fr = lambda c: c.replace('%S', S)
els = bm.get_template(494684)['elements']; assert len(els) == 76
st = next(e for e in els if e['id'] == 'aoadtf')['settings']
o, n = fr(OLD.imp(OLD.G10X_MOB)), fr(NEW.imp(NEW.G10X_MOB))
assert st['_cssCustom:mobile_landscape'].count(o) == 1
st['_cssCustom:mobile_landscape'] = st['_cssCustom:mobile_landscape'].replace(o, n)
assert fr(NEW.imp(NEW.G10X)) in st['_cssCustom']
bm.set_template_content(494684, els, sync_css=True)
e2 = bm.get_template(494684)['elements']
print(len(e2), sum(1 for e in e2 if e['name'] == 'code'), n in next(e for e in e2 if e['id']=='aoadtf')['settings']['_cssCustom:mobile_landscape'])
