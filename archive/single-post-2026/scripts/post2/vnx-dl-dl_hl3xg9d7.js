
window.vnxDL && vnxDL.run("dl_hl3xg9d7", "immediate", 0, function (vnxDL) {
// current_post_category: cùng nguồn với post_detail_load (.vnx_list_category .class-exl),
// lấy cấp sâu nhất (lv2, không có thì lv1).
function currentPostCategory() {
  var els = document.querySelectorAll('#brx-content .vnx_list_category .class-exl');
  var lv1 = els[0] ? els[0].textContent.trim() : '';
  var lv2 = els[1] ? els[1].textContent.trim() : '';
  return lv2 || lv1;
}

// Mỗi mốc chỉ đẩy 1 lần trong một lượt xem trang.
var marks = [25, 50, 75, 90];
var sent = {};
var ticking = false;

function check() {
  ticking = false;
  var doc = document.documentElement;
  var total = Math.max(doc.scrollHeight, document.body ? document.body.scrollHeight : 0);
  if (!total) return;
  var percent = (window.scrollY + window.innerHeight) / total * 100;

  marks.forEach(function (mark) {
    if (sent[mark] || percent < mark) return;
    sent[mark] = true;
    vnxDL.push('scroll_depth', {
      percent_scrolled: mark,
      current_post_url: vnxDL.ctx.post_url,
      current_post_category: currentPostCategory()
    });
  });

  if (Object.keys(sent).length === marks.length) window.removeEventListener('scroll', onScroll);
}

function onScroll() {
  if (ticking) return;
  ticking = true;
  window.requestAnimationFrame(check);
}

window.addEventListener('scroll', onScroll, { passive: true });
});
