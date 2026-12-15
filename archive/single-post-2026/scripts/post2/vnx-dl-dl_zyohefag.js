
window.vnxDL && vnxDL.run("dl_zyohefag", "immediate", 0, function (vnxDL) {
// current_post_category: cùng nguồn với post_detail_load (.vnx_list_category .class-exl),
// lấy cấp sâu nhất (lv2, không có thì lv1).
function currentPostCategory() {
  var els = document.querySelectorAll('#brx-content .vnx_list_category .class-exl');
  var lv1 = els[0] ? els[0].textContent.trim() : '';
  var lv2 = els[1] ? els[1].textContent.trim() : '';
  return lv2 || lv1;
}

document.addEventListener('click', function (e) {
  var block = e.target.closest && e.target.closest('.sidebar-related-post');
  if (!block) return;
  var a = e.target.closest('a[href]');
  if (!a || !block.contains(a)) return; // nút đóng, vùng không có link: bỏ qua
  if (!vnxDL.claim(e)) return;

  var titleLink = block.querySelector('.title a');
  // Khối do Code element twegpm (template "Sidebar - CTKM - 5/2025") in ra: .cat là TÊN chuyên mục.
  // Thêm data-category="<slug>" vào .sidebar-related-post thì ưu tiên slug, cùng định dạng current_post_category.
  var cat = block.querySelector('.cat');
  var nextCategory = block.getAttribute('data-category') || (cat ? cat.textContent.trim() : '');
  var element = a.closest('.title') ? 'title'
    : a.classList.contains('thumb') ? 'image'
    : a.closest('.sbrp-label') ? 'label'
    : a.closest('.cat') ? 'category'
    : 'link';

  vnxDL.push('next_post_click', {
    current_post_url: vnxDL.ctx.post_url,
    current_post_category: currentPostCategory(),
    next_post_url: titleLink ? titleLink.href : a.href,
    next_post_category: nextCategory,
    click_element: element,
    destination_url: a.href
  });
}, true);
});
