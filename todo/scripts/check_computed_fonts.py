#!/usr/bin/env python3
"""
check_computed_fonts.py
Đo font-family THỰC TẾ (computed) của mọi phần tử có chữ trên trang, báo phần tử lệch font mong đợi.

Vì sao: font do widget Typography set; phần tử không phải widget (thông báo lỗi do JS tạo, nội dung chèn
bằng JS, phần tử CSS ::after) rơi về font mặc định của body (ở site này: Roboto) thay vì Inter
(sự cố LDP 2026-12-22, bricks_rules.md §36). Quy tắc: KHÔNG sửa bằng `font-family` trong CSS tuỳ biến
(css-no-font-family) — sao chép computed font từ phần tử widget kề bên bằng JS.

`--trigger-forms` bấm nút gửi của mọi form (việc gửi form luôn bị chặn — wp_login.block_form_submit)
để các thông báo lỗi validate JS hiện ra rồi mới đo.

Usage:
  python3 check_computed_fonts.py --page-id 492932 --expect Inter --trigger-forms
  python3 check_computed_fonts.py --url "https://example.com/?page_id=1" --viewport 375
Exit code: 0 = mọi chữ đúng font, 1 = có phần tử lệch (in tối đa 30).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    from playwright.sync_api import sync_playwright
    PLAYWRIGHT_OK = True
except ImportError:
    PLAYWRIGHT_OK = False

from scripts.lib.bricks_mcp import _get_config
from scripts.lib.wp_login import new_wp_page, goto_settled

JS_COLLECT = """(skipSel) => {
  const out = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  let n;
  while ((n = walker.nextNode())) {
    if (!n.textContent.trim()) continue;
    const el = n.parentElement;
    if (!el || seen.has(el)) continue;
    seen.add(el);
    if (el.closest('script,style,noscript,svg')) continue;
    if (skipSel && el.closest(skipSel)) continue;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const first = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    const cls = (typeof el.className === 'string') ? el.className.trim().split(/\\s+/).slice(0, 2).join('.') : '';
    out.push({fam: first, sel: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (cls ? '.' + cls : ''), text: n.textContent.trim().slice(0, 40)});
  }
  return out;
}"""


def main():
    ap = argparse.ArgumentParser(description="Đo font-family computed của chữ trên trang, báo phần tử lệch font mong đợi.")
    ap.add_argument("--page-id", type=int, help="WordPress page ID (dùng ?page_id=)")
    ap.add_argument("--url", help="URL đầy đủ (thay cho --page-id)")
    ap.add_argument("--expect", default="Inter", help="Font mong đợi (mặc định Inter)")
    ap.add_argument("--viewport", type=int, default=1440)
    ap.add_argument("--trigger-forms", action="store_true",
                    help="Bấm nút gửi của form Bricks (.brxe-form; gửi luôn bị chặn) để hiện thông báo lỗi JS rồi mới đo")
    ap.add_argument("--skip", default="#wpadminbar,#brx-header,#brx-footer,header,footer,.skip-link",
                    help="Selector bỏ qua (header/footer toàn trang không thuộc phạm vi)")
    args = ap.parse_args()

    if not PLAYWRIGHT_OK:
        print("Thiếu playwright (dùng .venv)")
        sys.exit(2)
    if not args.url and not args.page_id:
        ap.error("Cần --page-id hoặc --url")

    wp_url = _get_config("WP_URL", "http://localhost:8000").rstrip("/")
    url = args.url or f"{wp_url}/?page_id={args.page_id}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = new_wp_page(browser, args.viewport, 900)   # gửi form mặc định bị chặn
        try:
            goto_settled(page, url)
            page.wait_for_timeout(1500)
            if args.trigger_forms:
                page.evaluate("""() => document.querySelectorAll('form.brxe-form button[type=submit], .brxe-form form button[type=submit]').forEach(b => { try { if (b.offsetParent) b.click(); } catch (e) {} })""")
                page.wait_for_timeout(800)
            items = page.evaluate(JS_COLLECT, args.skip)
            blocked = len(getattr(page.context, "_blocked_form_submits", []))
        finally:
            page.context.close()
            browser.close()

    fams = {}
    for it in items:
        fams[it["fam"]] = fams.get(it["fam"], 0) + 1
    print(f"Đo {len(items)} phần tử có chữ ở {args.viewport}px: " + ", ".join(f"{k}={v}" for k, v in sorted(fams.items(), key=lambda x: -x[1])))
    if args.trigger_forms:
        print(f"(Form bị chặn gửi: {blocked} yêu cầu — không có gửi thật)")

    bad = [it for it in items if it["fam"].lower() != args.expect.lower()]
    if not bad:
        print(f"✅ PASS — mọi chữ đo được đều là {args.expect}")
        return
    print(f"❌ FAIL — {len(bad)} phần tử lệch font (mong đợi {args.expect}):")
    for it in bad[:30]:
        print(f"  {it['fam']:<14} {it['sel']:<40} \"{it['text']}\"")
    print("Cách sửa: phần tử do JS tạo → copy getComputedStyle(label/input kề bên).fontFamily; "
          "phần tử widget → đặt ô Typography. KHÔNG thêm font-family vào _cssCustom.")
    sys.exit(1)


if __name__ == "__main__":
    main()
