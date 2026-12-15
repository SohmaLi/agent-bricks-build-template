import sys, json
sys.path.insert(0, 'scripts'); sys.path.insert(0, '../scratch/sp2026')
from lib import bricks_mcp as bm
import article_css as AC
S = '#brxe-aoadtf'
f = lambda c: c.replace('%S', S).strip()
els = bm.get_template(494684)['elements']
st = next(e for e in els if e['id'] == 'aoadtf')['settings']
print('CSS in live:', f(AC.CSS) in st['_cssCustom'], '| MOB in live:', f(AC.MOB) in st.get('_cssCustom:mobile_landscape', ''))
print('keys', [k for k in st if k.startswith('_cssCustom')])
for e in els:
    if e['name'] == 'code':
        s = e['settings']; print(e['id'], e.get('label'), len(s.get('javascriptCode', '')), 'code' in s)
for g in ['G1','G2','G3','G4','G5','G6','G7','G8','G9','G10','G11','G12','G13']:
    print(g, f(AC.imp(getattr(AC, g))) in st['_cssCustom'])
import difflib
live = st['_cssCustom']; src = f(AC.CSS)
i = next(k for k in range(min(len(live), len(src))) if live[k] != src[k]) if src not in live else -1
print('first diff idx', i, live[i-200:i+200] if i>=0 else '', '\n---\n', src[i-200:i+200] if i>=0 else '')
