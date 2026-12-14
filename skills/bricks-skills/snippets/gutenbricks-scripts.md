# Mẫu JS cho block GutenBricks trong bài viết

> Template GutenBricks không mang được JS riêng (`bricks_rules.md` §34a mục 7), nên JS cho block đặt ở chỗ dùng chung. File này là **mẫu dùng lại cho mọi site**, không gắn với template ID nào. ID template, class và nơi đặt thực tế của từng site do phiên làm việc tự tra trên site.

## 1. Accordion: cả trang chỉ mở 1 mục, bàn phím, mục lục

**Dùng khi**: template accordion lồng theo mẫu GutenBricks (§34c): Nhóm (`accordion-nested` > `gb-inner-blocks`) chứa các Mục (`.accordion-title-wrapper` + `.accordion-content-wrapper`).

**Nơi đặt**: `customScriptsBodyFooter` của **template section bao nội dung bài viết** (single post) trên site đó. Template này in ra 1 lần mỗi trang (§26c).

**Tham số cần đổi theo site**: `ITEM` = class đặt trên element gốc của template Mục (mẫu dùng `.gb-acc`).

Chức năng:
1. **Cả trang chỉ mở 1 mục**: GutenBricks chỉ đóng mục cùng Nhóm, script đóng mục đang mở ở Nhóm khác. Mục cha của accordion lồng không bị đóng. Đầu mục vừa bấm được giữ đứng yên khi mục phía trên co lại.
2. **Bàn phím**: gắn `role=button` và xử lý Enter/Space trên đầu mục (không đặt trong template vì editor sẽ nuốt dấu cách, §34c mục 3).
3. **Mục lục / link `#`**: nếu heading đích nằm trong mục đang đóng thì mở mục (mục lồng mở từ ngoài vào trong), chờ animation xong, rồi cuộn tới, chừa đúng `data-headings-offset` của element `post-toc`. Áp dụng cả khi mở trang bằng link có `#` và khi bấm Back/Forward. Nếu heading không nằm trong mục đang đóng thì script không can thiệp, Tocbot cuộn như cũ.
4. Có guard `window.gbAccSingleOpen`, nên chèn nhiều lần vẫn chỉ gắn 1 lần.

### Cách cài hoặc cập nhật an toàn (chạy từ `todo/`)

1. **Xin user duyệt**: template bao nội dung bài ảnh hưởng mọi bài viết.
2. Sao lưu `page_settings` hiện tại của template đó:
   ```python
   from lib.bricks_mcp import get_template
   json.dump(get_template(<TID>)['page_settings'], open('bricks-json/backup-<TID>-page-settings-<ngày>.json','w'), ensure_ascii=False, indent=1)  # file phiên, dọn khi Cleanup
   ```
3. Ghi: `set_page_settings({'customScriptsBodyFooter': <script>}, template_id=<TID>)` (`set_page_settings` **gộp** key, các key khác giữ nguyên). Nếu đã có script khác trong `customScriptsBodyFooter`, nối thêm vào chứ đừng thay. Nếu site đã có bản cũ của script này, lấy bản live làm gốc để sửa.
4. Kiểm tra trên bài nháp có accordion: mở/đóng giữa các Nhóm, accordion lồng, Space/Enter, bấm mục lục tới heading trong mục đóng (top = offset), mở URL có `#`, không có lỗi JS. Sau đó chạy `validate_mobile_overflow.py --page-id <id> --viewport 390`.
5. Nếu site có page cache, báo user purge: khách chưa đăng nhập vẫn có thể nhận script cũ.

```html
<script id="gb-acc-single-open" data-no-optimize="1" data-no-defer="1">
/* Accordion GutenBricks trong bài viết — đặt ở template section bao nội dung bài, chạy mọi bài viết:
   1. Cả trang chỉ mở 1 mục: GutenBricks chỉ đóng mục cùng Nhóm; script đóng mục đang mở ở Nhóm khác
      bằng cách click đầu mục đó (dùng lại animation + aria), giữ đầu mục vừa bấm đứng yên khi mục trên co lại.
   2. Bàn phím: Enter/Space trên đầu mục (role=button gắn ở đây, không lưu trong template vì editor bắt phím).
   3. Mục lục / link "#...": tiêu đề đích nằm trong mục đang đóng -> mở mục (cả mục lồng, ngoài vào trong)
      rồi mới cuộn tới, chừa trên đầu đúng "Headings offset" của phần tử Mục lục. Áp dụng cả khi mở trang
      bằng link có #. Tiêu đề không nằm trong mục đang đóng -> không can thiệp (Tocbot cuộn như cũ). */
(function () {
  if (window.gbAccSingleOpen) return; // chèn nhiều lần vẫn chỉ gắn 1 listener
  window.gbAccSingleOpen = true;
  var ITEM = '.gb-acc'; // ← class gốc của template Mục (đổi theo site)
  var HEAD = ITEM + ' > .accordion-title-wrapper';
  var noPin = false; // đang mở mục bằng code (mục lục) -> không giữ đầu mục, để cuộn tới tiêu đề

  function headOf(it) { return it.querySelector(':scope > .accordion-title-wrapper'); }

  // 1. Cả trang chỉ mở 1 mục
  document.addEventListener('click', function (e) {
    var head = e.target.closest && e.target.closest(HEAD);
    if (!head) return;
    var cur = head.parentNode;
    if (cur.classList.contains('brx-open')) return;
    var closed = false;
    document.querySelectorAll(ITEM + '.brx-open').forEach(function (it) {
      // bỏ qua: chính nó, mục cùng Nhóm (GutenBricks tự đóng), mục cha đang chứa nó (accordion lồng)
      if (it === cur || it.parentNode === cur.parentNode || it.contains(cur)) return;
      var t = headOf(it);
      if (t) { t.click(); closed = true; }
    });
    if (!closed || noPin) return;
    var top0 = head.getBoundingClientRect().top, t0 = performance.now();
    (function pin() {
      var d = head.getBoundingClientRect().top - top0;
      if (Math.abs(d) >= 1) window.scrollBy(0, d);
      if (performance.now() - t0 < 400) requestAnimationFrame(pin);
    })();
  }, true);

  // 2. Bàn phím (frontend): Enter/Space khi chính đầu mục đang focus -> mở/đóng đúng 1 lần.
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    var h = e.target;
    if (!h.matches || !h.matches(HEAD)) return;
    e.preventDefault(); e.stopPropagation(); h.click();
  }, true);
  function setRole() {
    document.querySelectorAll(HEAD + ':not([role])').forEach(function (h) { h.setAttribute('role', 'button'); });
  }
  setRole();
  document.addEventListener('DOMContentLoaded', setRole);

  // 3. Mục lục / link "#..." tới tiêu đề nằm trong mục đang đóng
  function target(hash) {
    if (!hash || hash.length < 2) return null;
    var id = hash.slice(1);
    try { id = decodeURIComponent(id); } catch (x) {}
    return document.getElementById(id);
  }
  function closedItems(el) { // các mục đang đóng chứa el, ngoài cùng trước
    var list = [], it = el.closest(ITEM);
    while (it) {
      if (!it.classList.contains('brx-open')) list.unshift(it);
      it = it.parentElement && it.parentElement.closest(ITEM);
    }
    return list;
  }
  function offset() { // = "Headings offset" của phần tử Mục lục (post-toc)
    var t = document.querySelector('.brxe-post-toc[data-headings-offset]');
    return t ? parseInt(t.getAttribute('data-headings-offset'), 10) || 0 : 0;
  }
  function reveal(el, hash, smooth) {
    var list = closedItems(el);
    if (!list.length) return false;
    noPin = true;
    list.forEach(function (it) {
      var h = headOf(it);
      if (h && !it.classList.contains('brx-open')) h.click();
    });
    noPin = false;
    // GutenBricks đổi # thành id của mục khi mở (replaceState) -> trả lại # của tiêu đề
    function keepHash() { if (location.hash !== hash) history.replaceState(history.state, '', hash); }
    keepHash();
    // chờ animation mở/đóng xong (vị trí tiêu đề đứng yên vài khung hình) rồi mới cuộn
    var last = null, still = 0, t0 = performance.now();
    (function wait() {
      var y = el.getBoundingClientRect().top + window.pageYOffset, dt = performance.now() - t0;
      still = last !== null && Math.abs(y - last) < 1 ? still + 1 : 0;
      last = y;
      if ((dt < 250 || still < 3) && dt < 1500) { requestAnimationFrame(wait); return; }
      keepHash();
      window.scrollTo({ top: Math.max(0, y - offset()), behavior: smooth ? 'smooth' : 'auto' });
    })();
    return true;
  }
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest && e.target.closest('a[href*="#"]');
    if (!a || !a.hash || a.href.split('#')[0] !== location.href.split('#')[0]) return;
    var el = target(a.hash);
    if (!el || !closedItems(el).length) return; // không nằm trong mục đang đóng -> để Tocbot/trình duyệt lo
    e.preventDefault(); e.stopPropagation(); // chặn Tocbot cuộn tới vị trí khi mục còn đóng
    if (location.hash !== a.hash) history.pushState(null, '', a.hash);
    reveal(el, a.hash, true);
  }, true);
  function fromHash(smooth) { var h = location.hash, el = target(h); if (el) reveal(el, h, smooth); }
  window.addEventListener('hashchange', function () { fromHash(true); });
  window.addEventListener('popstate', function () { fromHash(true); });
  // mở trang bằng link có #: id tiêu đề do Mục lục (Bricks JS) gắn lúc tải trang -> chờ load
  if (location.hash) window.addEventListener('load', function () { fromHash(false); });
})();
</script>
```

---

## 2. Vá lỗi GutenBricks mất CSS trong trang sửa bài có video YouTube

**Dùng khi**: site gặp lỗi §34b mục 8 (GutenBricks 1.1.31; bài có `core/embed` thì block GB trong editor mất CSS; `gutenBricksClient.getCanvasContext().resolve().mode` ra `"iframe"`).

**Nơi đặt**: snippet JavaScript chạy ở **Admin Footer** (vd WPCode → Code Snippets, loại JavaScript, vị trí Admin Footer). Script tự thoát nếu không phải trang sửa bài (`body.block-editor-page`). Đây là code toàn admin: **xin user duyệt** trước khi cài.

**Kiểm tra sau khi cài**: mở lại bài có YouTube, `resolve().mode` phải là `"document"`, block có CSS, video vẫn hiện, không phát sinh lỗi JS mới. Khi nâng cấp GutenBricks: tắt snippet rồi thử lại; nếu hết lỗi thì xoá snippet.

```js
/* GutenBricks 1.1.31: bài có video YouTube/HTML nhúng -> CSS block GutenBricks bị chèn nhầm vào iframe xem trước của video
   (findIframe() lấy iframe .components-sandbox làm khung soạn thảo). Bỏ qua iframe của embed/HTML khi GutenBricks tìm khung soạn thảo.
   Chỉ chạy ở trang sửa bài. Tắt khi GutenBricks đã sửa lỗi. */
(function () {
  if (!document.body || !document.body.classList.contains('block-editor-page')) return;
  var SKIP = '.components-sandbox,.wp-block-embed,[data-type="core/embed"],[data-type="core/html"],.block-library-html__preview';
  function patch() {
    var g = window.gutenBricksClient, c = g && g.getCanvasContext && g.getCanvasContext();
    if (!c || typeof c.findIframe !== 'function') return false;
    if (c.__gbSkipEmbed) return true;
    var orig = c.findIframe.bind(c);
    c.findIframe = function () { var f = orig(); return f && f.closest && f.closest(SKIP) ? null : f; };
    c.__gbSkipEmbed = true;
    return true;
  }
  if (!patch()) { var n = 0, t = setInterval(function () { if (patch() || ++n > 150) clearInterval(t); }, 100); }
})();
```
