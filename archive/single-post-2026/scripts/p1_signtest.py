import sys
sys.path.insert(0, '../scratch/sp2026'); sys.path.insert(0, 'scripts')
from playwright.sync_api import sync_playwright
import bx
with sync_playwright() as p:
    b = p.chromium.launch(); tid = bx.MAP['shell']['template_id']
    page = bx.builder_page(b, tid)
    el = {'id': 'tstsig', 'name': 'code', 'parent': 0, 'children': [], 'settings': {'code': '<script>/* test */</script>', 'executeCode': True}}
    print(bx.sign_element(page, tid, el))
    # kiểm tra test post render shell mới (chưa có nội dung)
    pg2 = b.new_page() if False else None
    page.goto(bx.BASE + '/?p=' + str(bx.MAP['page']['page_id']), wait_until='domcontentloaded')
    print(page.evaluate("() => ({body: document.body.className.slice(0,200), v4: !!document.querySelector('.brxe-post-content'), title: document.title})"))
    b.close()
