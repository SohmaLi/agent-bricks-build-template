
window.vnxDL && vnxDL.run("dl_gu8wkmmq", "immediate", 0, function (vnxDL) {
// current_post_category: cùng nguồn với post_detail_load (.vnx_list_category .class-exl),
// lấy cấp sâu nhất (lv2, không có thì lv1).
function currentPostCategory() {
  var els = document.querySelectorAll('#brx-content .vnx_list_category .class-exl');
  var lv1 = els[0] ? els[0].textContent.trim() : '';
  var lv2 = els[1] ? els[1].textContent.trim() : '';
  return lv2 || lv1;
}

// click_position giống script cũ trong template bài viết (Bricks code #brxe-sxudpr).
function clickPosition(el) {
  for (var n = el; n && n !== document.body; n = n.parentElement) {
    if (n.id === 'brx-header') return 'menu';
    if (n.id === 'brx-footer') return 'footer';
    var cls = typeof n.className === 'string' ? n.className : '';
    if (cls.indexOf('brxe-template') !== -1 && cls.indexOf('post_content') !== -1) return 'post_content';
  }
  return 'sidebar';
}

document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a[href]');
  if (!a || !vnxDL.isLdp(a.href)) return;
  if (!vnxDL.claim(e)) return;

  var data = { destination_url: a.href, click_position: clickPosition(a) };
  // Bài đang xem: chỉ đẩy khi click_position là post_content.
  if (data.click_position === 'post_content') {
    data.page_type = vnxDL.ctx.page_type;
    data.current_post_url = vnxDL.ctx.post_url;
    data.current_post_category = currentPostCategory();
  }
  vnxDL.push('click_to_landing_page', data);
}, true);
});
