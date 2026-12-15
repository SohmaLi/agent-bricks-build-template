"""Upload 1 JSON lên template của phiên. usage: upload.py <key>"""
import sys, json
sys.path.insert(0, 'scripts')
from lib import bricks_mcp as m
MAP = json.load(open('plans/template_mapping.json'))
key = sys.argv[1]
tid = MAP[key]['template_id']
assert tid in {v['template_id'] for v in MAP.values() if 'template_id' in v}
els = json.load(open(MAP[key]['json']))
r = m.set_template_content(tid, els, sync_css=True)
print(json.dumps(r, ensure_ascii=False)[:600])
# hậu kiểm: element code còn javascriptCode không
back = m.get_template(tid)['elements']
print('count sent/back', len(els), len(back))
for e in back:
    if e['name'] == 'code':
        s = e['settings']
        print(' code', e['id'], e.get('label'), 'js' if s.get('javascriptCode') else '-', 'php' if s.get('code') else '-', 'sig' if s.get('signature') else '')
