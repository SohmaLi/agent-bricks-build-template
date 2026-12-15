"""Thêm bài mới vào templateConditions (ids) của shell + 2 popup. Đọc settings hiện tại từ builder, chỉ chèn id, lưu lại nguyên khối."""
import sys, json
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
NEW = json.load(open('../scratch/sp2026/post2/post.json'))['id']
DRY = '--dry' in sys.argv
with sync_playwright() as p:
    b = p.chromium.launch()
    for key in ('shell', 'popup-rate', 'popup-thanks'):
        tid = bx.MAP[key]['template_id']
        page = bx.builder_page(b, tid)
        s = page.evaluate('() => JSON.parse(JSON.stringify((window.bricksData.loadData && window.bricksData.loadData.templateSettings) || null))')
        if not isinstance(s, dict) or not s.get('templateConditions'):
            print(key, 'KHÔNG đọc được settings → bỏ qua', s); page.context.close(); continue
        json.dump(s, open(f'../scratch/sp2026/post2/settings_before_{tid}.json', 'w'), ensure_ascii=False, indent=1)
        for c in s['templateConditions']:
            if c.get('main') == 'ids':
                ids = [int(x) for x in c.get('ids', [])]
                if NEW not in ids: ids.append(NEW)
                c['ids'] = ids
        print(key, tid, json.dumps(s['templateConditions']), 'keys', sorted(s))
        if not DRY: print('  save', bx.save_template_settings(page, tid, s))
        page.context.close()
    b.close()
