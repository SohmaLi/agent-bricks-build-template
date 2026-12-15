#!/usr/bin/env python3
"""SinglePost 2026 — 2 popup đánh giá (P7). Chạy từ todo/:
../.venv/bin/python ../scratch/sp2026/build_popups.py
popup-rate 494687 = Figma 86:37704 (600×487) · popup-thanks 494688 = Figma 96:2463 (550×248).
Mô hình theo 365714/365715 (form Bricks: actions custom + save-submission, formSuccess → ẩn popup đánh giá, hiện popup cảm ơn;
gửi xong thì kích sao kk tương ứng). KHÔNG dùng class/tên field cũ (vnx_rating_item, vnx_rating_popup, vnx_rating_post,
vnx_rating_cmt): JS bfff2b của popup cũ gắn theo selector toàn trang → sẽ kích sao kk 2 lần + nhân đôi bộ đếm.
Kích thước/khung popup (rộng, padding, nền mờ) nằm trong templateSettings — ghi bằng p7_settings.py.
"""
import sys, json, os
sys.path.insert(0, 'scripts')
from lib.brix import B, rid, spacing

A = 'http://localhost:3845/assets/'
SVG = {
    'close': A + 'b0cc114d5cf324c1cd2c1ef5192be2099062d55b.svg',    # Icon-close-fill 26.667 (nút đóng 40)
    'check': A + '9eda85217ccad1fb1421488ac26ccf6f51c17a0a.svg',    # checkmark-circle 16 (mức đang chọn) — đã rehost ở P4
    'ok': A + 'b946b648e6d1a9a11726f206c4441f9a3241d89a.svg',       # Icon-checkbox-circle-fill 32 (popup cảm ơn)
}
EMOJI = [   # bộ ảnh V4 (media 365972–365976) — như khối Evaluate ở body
    (1, 'Thất vọng', 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_1_start-1.png'),
    (2, 'Chưa hữu ích', 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_2-1.png'),
    (3, 'Bình thường', 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_3-1.png'),
    (4, 'Hữu ích', 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_4-1.png'),
    (5, 'Rất hữu ích', 'https://image.vietnix.vn/wp-content/uploads/2025/03/icon_start_5-1.png'),
]
MAP = json.load(open('plans/template_mapping.json'))
RATE, THANKS = str(MAP['popup-rate']['template_id']), str(MAP['popup-thanks']['template_id'])
NO_PAD = spacing(all_='0')
SHADOW = '0 0 12px 0 rgba(66,74,98,.04),0 12px 20px 0 rgba(66,74,98,.09)'


def img(b, parent, url, cls, w, h, alt='', label=None):
    return b.el('image', parent, label=label or f'icon {cls}', settings={
        'image': {'external': True, 'url': url, 'size': 'full'}, 'altText': alt, 'caption': 'none',
        '_width': f'{w}px', '_height': f'{h}px', '_cssClasses': cls})


def btn(b, parent, cls, label, extra=None, attrs=None, display='flex'):
    e = {'customTag': 'button', '_cssClasses': cls, '_width': 'auto',
         '_attributes': [{'id': rid(), 'name': 'type', 'value': 'button'}] + (attrs or [])}
    e.update(extra or {})
    return b.block(parent, display=display, label=label, tag='custom', extra=e)


def finish(b, sec, css, mob, out):
    S = '#brxe-' + sec
    st = b._by_id[sec]['settings']
    st['_cssCustom'] = css.replace('%S', S).strip()
    st['_cssCustom:mobile_landscape'] = mob.replace('%S', S).strip()
    raw = json.dumps(b.to_list(), ensure_ascii=False, indent=2)
    import sp26site; MAPF = sp26site.REHOST
    if os.path.exists(MAPF):
        for k, v in json.load(open(MAPF)).items():
            raw = raw.replace(k, v)
    open(out, 'w').write(raw)
    print('wrote', out, len(b.elements), 'elements')


# ═══════════════ popup-rate ═══════════════
b = B()
sec = b.el('section', '0', label='Popup đánh giá', tag='div', settings={'_padding': NO_PAD, '_cssClasses': 'sp26-rate'})
card = b.container(sec, label='Hộp popup', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD, '_alignItems': 'stretch', '_rowGap': '0',
    '_cssClasses': 'sp26-rate__card'})
head = b.block(card, direction='column', align='stretch', label='Đầu popup', extra={
    '_cssClasses': 'sp26-rate__head', '_flexWrap': 'nowrap'})
b.text(head, 'Đánh giá mức độ hữu ích của bài viết', label='Tiêu đề', settings={
    '_cssClasses': 'sp26-rate__title', 'tag': 'p'})
b.block(head, display='block', label='Divider', extra={'_cssClasses': 'sp26-rate__divider'})
cl = btn(b, head, 'sp26-rate__close', 'Nút đóng', attrs=[{'id': rid(), 'name': 'aria-label', 'value': 'Đóng'}],
         extra={'_interactions': [{'id': rid(), 'trigger': 'click', 'action': 'hide', 'target': 'popup', 'templateId': RATE}]})
img(b, cl, SVG['close'], 'sp26-rate__x', 27, 27)

body = b.block(card, direction='column', align='stretch', label='Thân popup', extra={
    '_cssClasses': 'sp26-rate__body', '_flexWrap': 'nowrap'})
lst = b.block(body, direction='row', align='stretch', label='5 mức đánh giá', extra={
    '_cssClasses': 'sp26-rate__list', '_flexWrap': 'nowrap',
    '_attributes': [{'id': rid(), 'name': 'role', 'value': 'group'},
                    {'id': rid(), 'name': 'aria-label', 'value': 'Mức độ hữu ích'}]})
for star, label, url in EMOJI:
    it = btn(b, lst, 'sp26-rate__item', f'Mức {star}', attrs=[
        {'id': rid(), 'name': 'data-star', 'value': str(star)},
        {'id': rid(), 'name': 'aria-pressed', 'value': 'false'}],
        extra={'_direction': 'column', '_alignItems': 'center', '_flexWrap': 'nowrap'})
    img(b, it, url, 'sp26-rate__emoji', 24, 24, label='Emoji')
    b.text(it, label, label='Nhãn', settings={'_cssClasses': 'sp26-rate__label', 'tag': 'span'})
    img(b, it, SVG['check'], 'sp26-rate__check', 16, 16, label='Dấu chọn')

frm = b.el('form', body, label='Form lý do đánh giá (lưu Form Submissions)', settings={
    'fields': [
        {'id': rid(), 'type': 'textarea', 'name': 'sp26_rating_cmt', 'label': 'Lý do đánh giá',
         'placeholder': 'Hãy chia sẻ lý do bạn chọn đánh giá trên!', 'maxLength': '150', 'resize': 'none'},
        {'id': rid(), 'type': 'hidden', 'name': 'sp26_rating_post', 'label': 'Mức đánh giá (1-5)', 'value': ''},
        {'id': rid(), 'type': 'hidden', 'name': 'sp26_rating_pid', 'label': 'ID bài viết', 'value': '{post_id}'},
        {'id': rid(), 'type': 'hidden', 'name': 'sp26_rating_url', 'label': 'URL bài viết', 'value': '{post_url}'},
    ],
    'actions': ['custom', 'save-submission'], 'submissionFormName': 'Rating Comment Post 2026',
    'submitButtonText': 'Gửi đánh giá', 'submitButtonStyle': 'primary',
    'successMessage': 'Cảm ơn bạn đã đánh giá bài viết!',
    'emailErrorMessage': 'Gửi đánh giá thất bại. Vui lòng tải lại trang và thử lại.',
    '_width': '100%', '_cssClasses': 'sp26-rate__form',
    '_interactions': [
        {'id': rid(), 'trigger': 'formSuccess', 'action': 'hide', 'target': 'popup', 'templateId': RATE},
        {'id': rid(), 'trigger': 'formSuccess', 'action': 'show', 'target': 'popup', 'templateId': THANKS},
    ]})
for ia in b._by_id[frm]['settings']['_interactions']:   # Bricks bỏ qua formSuccess nếu thiếu formId
    ia['formId'] = '#brxe-' + frm

J3 = r'''<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">
/* SinglePost 2026 – Đánh giá bài viết (thay JS bfff2b của popup cũ 365714; Figma 86:37704 + khối Evaluate 1470:46303).
   1) Bấm 1 mức ở khối Evaluate trong bài (.sp26-eval__item) hoặc trong popup (.sp26-rate__item): đánh dấu mức đó ở CẢ 2 nơi
      (class is-active + aria-pressed) và ghi số sao vào field ẩn sp26_rating_post của form.
   2) Bộ đếm ký tự "x/150" cho ô lý do (textarea sp26_rating_cmt).
   3) Khi gửi form: bấm hộ sao kk Star tương ứng (.kksr-star[data-star=N]) để lượt vote vẫn được ghi như V4.
   Mở/đóng popup và chuyển sang popup cảm ơn do interaction của Bricks lo (không nằm trong script này). */
(function () {
  if (window.sp26RateInit) return;
  window.sp26RateInit = true;
  var MAX = 150;
  function setStar(n) {
    document.querySelectorAll('.sp26-eval__item[data-star], .sp26-rate__item[data-star]').forEach(function (b) {
      var on = b.getAttribute('data-star') === String(n);
      b.classList.toggle('is-active', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    document.querySelectorAll('input[name="sp26_rating_post"]').forEach(function (i) { i.value = n; });
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('.sp26-eval__item[data-star], .sp26-rate__item[data-star]');
    if (b) setStar(b.getAttribute('data-star'));
  });
  function initCounter() {
    document.querySelectorAll('textarea[name="sp26_rating_cmt"]').forEach(function (ta) {
      if (ta.dataset.sp26Count) return;
      ta.dataset.sp26Count = '1';
      var g = ta.closest('.form-group') || ta.parentNode;
      g.classList.add('sp26-rate__field');
      var c = document.createElement('div');
      c.className = 'sp26-rate__count';
      function upd() { c.textContent = ta.value.length + '/' + MAX; }
      upd();
      g.appendChild(c);
      ta.addEventListener('input', upd);
      if (ta.form) ta.form.addEventListener('reset', function () { setTimeout(upd, 0); });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initCounter); else initCounter();
  document.addEventListener('submit', function (e) {
    var f = e.target, inp = f && f.querySelector && f.querySelector('input[name="sp26_rating_post"]');
    if (!inp || !inp.value) return;
    var s = document.querySelector('.kksr-star[data-star="' + inp.value + '"]');
    if (s) s.click();
  }, true);
})();
</script>'''
b.el('code', '0', label='JS – Đánh giá bài: đồng bộ lựa chọn, đếm ký tự, kích sao kk', settings={
    'javascriptCode': J3, 'executeCode': True, '_display': 'none'})

css_rate = '''
%S{width:100%;padding:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
%S .sp26-rate__card{width:100%;overflow:hidden;border-radius:16px;background:#fff;box-shadow:''' + SHADOW + '''}
%S .sp26-rate__head{position:relative;row-gap:16px;padding:28px 0 24px;background:linear-gradient(180deg,#f9f9fb 1.2%,#fff 98.9%)}
%S .sp26-rate__title{margin:0;padding:0 64px 0 24px;font-size:20px;line-height:28px;font-weight:500;letter-spacing:-.1px;color:#101219}
%S .sp26-rate__divider{width:100%;height:1px;background:#e0e3eb}
%S .sp26-rate__close{position:absolute;top:10px;right:10px;align-items:center;justify-content:center;width:40px;height:40px;margin:0;padding:0;border:0;border-radius:8px;background:none;cursor:pointer;transition:background-color .15s}
%S .sp26-rate__close:hover{background:#f1f5f9}
%S .sp26-rate__close:focus-visible{outline:2px solid #007cfc;outline-offset:0}
%S .sp26-rate__x{display:block;flex:none}
%S .sp26-rate__body{row-gap:24px;padding:4px 24px 0}
%S .sp26-rate__list{width:100%;border:1px solid #e0e3eb;border-radius:8px;overflow:hidden}
%S .sp26-rate__item{position:relative;flex:1 1 0;min-width:0;row-gap:8px;justify-content:center;margin:0;padding:12px;border:0;border-right:1px solid #f1f5f9;border-radius:0;background:#fff;color:inherit;font:inherit;cursor:pointer;transition:background-color .15s}
%S .sp26-rate__item:last-child{border-right:0}
%S .sp26-rate__item:hover{background:#f9fafb}
%S .sp26-rate__item.is-active{background:#f9fafb;box-shadow:inset 0 0 0 1.5px #007cfc}
%S .sp26-rate__item:first-child.is-active{border-radius:7px 0 0 7px}
%S .sp26-rate__item:last-child.is-active{border-radius:0 7px 7px 0}
%S .sp26-rate__item:focus-visible{outline:2px solid #007cfc;outline-offset:-2px}
%S .sp26-rate__emoji{display:block;flex:none;object-fit:contain}
%S .sp26-rate__label{font-family:Roboto,Inter,sans-serif;font-size:14px;line-height:20px;color:#4b5563;text-align:center}
%S .sp26-rate__check{position:absolute;top:2.5px;right:2.5px;display:none}
%S .sp26-rate__item.is-active .sp26-rate__check{display:block}
%S .sp26-rate__form{display:flex;flex-direction:column;row-gap:0;margin:0}
%S .sp26-rate__form .form-group{width:100%;margin:0;padding:0}
%S .sp26-rate__form .sp26-rate__field{position:relative}
%S .sp26-rate__form textarea{display:block;width:100%;height:196px;min-height:0;margin:0;padding:12px 12px 32px;border:1px solid #f1f5f9;border-radius:8px;background:#fff;box-shadow:0 0 1px rgba(66,74,98,.09);font-family:inherit;font-size:16px;line-height:24px;letter-spacing:-.12px;color:#1f2937;resize:none}
%S .sp26-rate__form textarea::placeholder{color:#9ca3af;opacity:1}
%S .sp26-rate__form textarea:focus{outline:0;border-color:#007cfc}
%S .sp26-rate__count{position:absolute;right:12px;bottom:12px;font-size:12px;line-height:12px;letter-spacing:.1px;color:#6b7280;pointer-events:none}
%S .sp26-rate__form .submit-button-wrapper{display:flex;flex-direction:row;justify-content:center;align-items:center;width:100%;margin:0;padding:24px 0}
%S .sp26-rate__form .bricks-button{display:inline-flex;align-items:center;justify-content:center;column-gap:8px;width:auto;min-width:0;font-family:inherit;letter-spacing:normal;margin:0;padding:8px 24px;border:0;border-radius:8px;background:#007cfc;font-size:16px;line-height:24px;font-weight:500;color:#fcfcfc;cursor:pointer;transition:background-color .15s}
%S .sp26-rate__form .bricks-button:hover{background:#0071e5}
%S .sp26-rate__form .message{margin:12px 0 0;font-size:14px;line-height:20px}
'''
mob_rate = '''
%S .sp26-rate__head{row-gap:12px;padding:20px 0 16px}
%S .sp26-rate__title{padding:0 56px 0 16px;font-size:18px;line-height:26px}
%S .sp26-rate__close{top:8px;right:8px}
%S .sp26-rate__body{row-gap:16px;padding:4px 16px 0}
%S .sp26-rate__item{row-gap:6px;padding:10px 2px}
%S .sp26-rate__label{font-size:12px;line-height:16px}
%S .sp26-rate__form textarea{height:140px;font-size:14px;line-height:20px}
%S .sp26-rate__form .submit-button-wrapper{padding:16px 0}
%S .sp26-rate__form .bricks-button{width:100%}
'''
finish(b, sec, css_rate, mob_rate, 'bricks-json/sp26-popup-rate.json')

# ═══════════════ popup-thanks ═══════════════
b = B()
sec = b.el('section', '0', label='Popup cảm ơn', tag='div', settings={'_padding': NO_PAD, '_cssClasses': 'sp26-thx'})
card = b.container(sec, label='Hộp popup', settings={
    '_padding': NO_PAD, '_padding:tablet_portrait': NO_PAD, '_alignItems': 'center', '_rowGap': '24px',
    '_cssClasses': 'sp26-thx__card'})
top = b.block(card, direction='column', align='center', row_gap='20px', label='Icon + chữ', extra={
    '_cssClasses': 'sp26-thx__top', '_flexWrap': 'nowrap'})
ic = b.block(top, display='flex', label='Icon tròn', extra={'_cssClasses': 'sp26-thx__icon', '_width': 'auto'})
img(b, ic, SVG['ok'], 'sp26-thx__ok', 32, 32)
txt = b.block(top, direction='column', align='center', row_gap='4px', label='Tiêu đề + phụ', extra={
    '_cssClasses': 'sp26-thx__text', '_flexWrap': 'nowrap'})
b.text(txt, 'Cảm ơn bạn đã đánh giá bài viết!', label='Tiêu đề', settings={'_cssClasses': 'sp26-thx__title', 'tag': 'p'})
b.text(txt, 'Vietnix sẽ luôn cố gắng cải thiện chất lượng dịch vụ mỗi ngày', label='Phụ',
       settings={'_cssClasses': 'sp26-thx__sub', 'tag': 'p'})
cb = btn(b, card, 'sp26-thx__btn', 'Nút Đóng (đóng popup + ẩn khối Evaluate như V4)', extra={'_interactions': [
    {'id': rid(), 'trigger': 'click', 'action': 'hide', 'target': 'popup', 'templateId': THANKS},
    {'id': rid(), 'trigger': 'click', 'action': 'hide', 'target': 'custom', 'targetSelector': '.sp26-eval'},
]})
b.text(cb, 'Đóng', label='Chữ nút', settings={'_cssClasses': 'sp26-thx__btn-text', 'tag': 'span'})

css_thx = '''
%S{width:100%;padding:0;font-family:Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
%S .sp26-thx__card{width:100%;padding:24px;border-radius:16px;background:#fff;box-shadow:''' + SHADOW + ''';text-align:center}
%S .sp26-thx__top,%S .sp26-thx__text{width:100%}
%S .sp26-thx__icon{flex:none;align-items:center;justify-content:center;width:56px;height:56px;border-radius:1000px;background:#dcfce7}
%S .sp26-thx__ok{display:block;flex:none}
%S .sp26-thx__title{width:100%;margin:0;font-size:20px;line-height:28px;font-weight:500;letter-spacing:-.1px;color:#101219}
%S .sp26-thx__sub{width:100%;margin:0;font-size:16px;line-height:24px;letter-spacing:-.14px;color:#4d5874}
%S .sp26-thx__btn{align-items:center;justify-content:center;width:100%;margin:0;padding:8px 20px;border:0;border-radius:10px;background:#f3f4f6;color:#374151;font:inherit;cursor:pointer;transition:background-color .15s}
%S .sp26-thx__btn:hover{background:#e5e7eb}
%S .sp26-thx__btn:focus-visible{outline:2px solid #007cfc;outline-offset:2px}
%S .sp26-thx__btn-text{font-size:18px;line-height:28px;font-weight:500;letter-spacing:-.14px;white-space:nowrap}
'''
mob_thx = '''
%S .sp26-thx__card{padding:20px 16px;row-gap:20px}
%S .sp26-thx__title{font-size:18px;line-height:26px}
%S .sp26-thx__sub{font-size:14px;line-height:22px}
%S .sp26-thx__btn-text{font-size:16px;line-height:24px}
'''
finish(b, sec, css_thx, mob_thx, 'bricks-json/sp26-popup-thanks.json')
