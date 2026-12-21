# Mẫu script Playwright tạm (BẮT BUỘC khi tự viết probe/chụp trong phiên)

Lý do: mở Chromium và login lại cho từng viewport, kèm `wait_for_timeout(2500)` cố định, tốn nhiều thời gian nhất của một lần chụp.

```python
from lib.wp_login import new_wp_page, goto_settled, settle
browser = p.chromium.launch()                      # 1 browser cho MỌI viewport/URL
for vp, (w, h) in VIEWPORTS.items():
    page = new_wp_page(browser, w, h)              # context + chặn tracker + login dùng lại phiên
    goto_settled(page, url)                        # load + font + ảnh hiển thị, KHÔNG thêm wait_for_timeout
    ...; settle(page)                              # sau click/mở popup: settle() thay cho sleep
    page.context.close()
```

- Gộp nhiều phép đo (bbox, computed style, screenshot) vào MỘT lần tải trang thay vì mỗi probe một script.
- Mỗi lần tải trang khi đã login tốn ~3–4s TTFB (không có page cache).
- Phiên login lưu ở `scratch/.wp_session/` (6h); `goto_settled()` kiểm `body.logged-in` và login lại nếu mất phiên.
