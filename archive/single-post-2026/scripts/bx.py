"""Helper builder Bricks cho phiên SP2026: nonce builder, ghi templateSettings, ký code element.
Chỉ dùng cho template MỚI của phiên (ID trong plans/template_mapping.json)."""
import sys, json
sys.path.insert(0, 'scripts')
from lib.wp_login import new_wp_page, goto_settled
from lib.bricks_mcp import _get_config
BASE = _get_config('WP_URL').rstrip('/')
MAP = json.load(open('plans/template_mapping.json'))
OWN = {v['template_id'] for k, v in MAP.items() if 'template_id' in v}

def builder_page(browser, tid):
    assert tid in OWN, f'{tid} không phải template của phiên'
    page = new_wp_page(browser, 1440, 900)
    page.goto(f'{BASE}/?post_type=bricks_template&p={tid}&bricks=run', wait_until='domcontentloaded', timeout=120000)
    page.wait_for_function('window.bricksData && window.bricksData.nonce', timeout=120000)
    return page

def ajax(page, data):
    return page.evaluate("""async (d) => { const f = new FormData();
      for (const [k, v] of Object.entries(d)) f.append(k, typeof v === 'string' ? v : JSON.stringify(v));
      f.append('nonce', window.bricksData.nonce);
      const r = await fetch(window.bricksData.ajaxUrl, {method: 'POST', body: f, credentials: 'same-origin'});
      const t = await r.text(); try { return JSON.parse(t); } catch (e) { return {raw: t.slice(0, 500), status: r.status}; } }""", data)

def save_template_settings(page, tid, settings):
    assert tid in OWN
    return ajax(page, {'action': 'bricks_save_post', 'postId': str(tid), 'templateSettings': settings})

def sign_element(page, tid, element):
    assert tid in OWN
    r = ajax(page, {'action': 'bricks_generate_code_signature', 'postId': str(tid), 'element': element})
    if not r.get('success'): raise RuntimeError(f'ký code thất bại: {r}')
    return r['data']['element']
