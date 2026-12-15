
window.vnxDL && vnxDL.run("dl_tqfjmczz", "immediate", 0, function (vnxDL) {
// current_post_category: cùng nguồn với post_detail_load (.vnx_list_category .class-exl),
// lấy cấp sâu nhất (lv2, không có thì lv1).
function currentPostCategory() {
  var els = document.querySelectorAll('#brx-content .vnx_list_category .class-exl');
  var lv1 = els[0] ? els[0].textContent.trim() : '';
  var lv2 = els[1] ? els[1].textContent.trim() : '';
  return lv2 || lv1;
}

function contact(channel) {
  var data = { contact_channel: channel, page_type: vnxDL.ctx.page_type };
  // current_post_url, current_post_category chỉ đẩy khi page_type là post.
  if (vnxDL.ctx.page_type === 'post') {
    data.current_post_url = vnxDL.ctx.post_url;
    data.current_post_category = currentPostCategory();
  }
  vnxDL.push('click_contact', data);
}

// Zalo: mọi link zalo.me trên trang.
document.addEventListener('click', function (e) {
  if (!(e.target.closest && e.target.closest('a[href*="zalo.me"]'))) return;
  if (!vnxDL.claim(e)) return;
  contact('zalo');
}, true);

// Livechat: sự kiện mở khung chat của Crisp (bắt mọi cách mở: bong bóng, nút .btn_tawk...).
// Script cấu hình Crisp (defer) chạy window.$crisp = [] sau footer, xoá lệnh xếp hàng trước đó:
// phải đợi DOMContentLoaded mới gắn. Crisp chỉ giữ 1 callback cho mỗi sự kiện.
function bindCrisp() {
  window.$crisp = window.$crisp || [];
  window.$crisp.push(['on', 'chat:opened', function () { contact('livechat'); }]);
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bindCrisp);
else bindCrisp();
});
