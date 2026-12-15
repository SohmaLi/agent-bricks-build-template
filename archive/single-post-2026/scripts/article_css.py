"""P5 — CSS thân bài Gutenberg cho template body 494684 (plan §6).

Mọi rule scope `%S .sp26-article` (%S = #brxe-<section body>) → chỉ tác dụng trong template SinglePost 2026,
không đụng V4. Bài cũ bọc bởi plugin Fixed TOC (#ftwp-postcontent) → selector "khối cấp 1" sinh cho cả 2 trường hợp
(có / không có wrapper) bằng top().

Nhóm:
  G1  chữ / tiêu đề / ảnh / danh sách / sapo (Figma 1470:46018–46042, mobile 1470:50623–50645)
  G3  Box trích dẫn chuyên gia GB .gbrx-ibntmx → Expert Tips (Figma 1470:46045, mobile 1470:50719)
  G4  Link liên quan list_block / view-more → Most popular (1470:46267, mobile 1470:50884)
  G5  Note block → Note-block (1470:46163, mobile 1470:50770)
  G2  Key points GB .gbrx-cdlsdz (Figma 1489:45403, mobile 1470:50624) + J6 nút Xem thêm/Thu gọn
"""

ROOTS = ('%S .sp26-article>', '%S .sp26-article #ftwp-postcontent>')


def top(*sels):
    """Selector cho khối cấp 1 của bài (trực tiếp dưới post-content hoặc dưới #ftwp-postcontent)."""
    return ','.join(r + s for s in sels for r in ROOTS)


A = '%S .sp26-article'
FONT = 'Inter,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif'

# ───────── G1: chữ, tiêu đề, ảnh, danh sách, sapo
G1 = f'''
{A}{{font-family:{FONT};color:#1f2937}}
{A} :is(p,li,h1,h2,h3,h4,h5,h6,figcaption,td,th,blockquote,span,strong,em,a){{font-family:inherit}}
{A} strong,{A} b{{font-weight:600}}
{top('p')}{{margin:0;padding:16px 0 0;font-size:18px;line-height:30px;font-weight:400;letter-spacing:0;color:#1f2937;text-align:justify}}
{A} :is(p,li) a:not([class*="btn"]){{color:#0071e5;text-decoration:underline;text-underline-position:from-font;text-decoration-thickness:from-font}}
{A} :is(p,li) a:not([class*="btn"]):hover{{color:#005bb8}}
{top('h2')}{{margin:0;padding:40px 0 0;font-size:32px;line-height:38px;font-weight:700;letter-spacing:-.064px;color:#1f2937}}
{top('h2::before', 'h2::after')}{{content:none;display:none}}
{top('h3')}{{margin:0;padding:20px 0 0;font-size:20px;line-height:26px;font-weight:700;letter-spacing:-.02px;color:#1f2937}}
{top('h4')}{{margin:0;padding:20px 0 0;font-size:18px;line-height:26px;font-weight:700;letter-spacing:-.018px;color:#1f2937}}
{top('h5', 'h6')}{{margin:0;padding:16px 0 0;font-size:16px;line-height:24px;font-weight:700;color:#1f2937}}
{top('ul', 'ol')}{{margin:0;padding:0 0 0 27px;font-size:18px;line-height:28px;letter-spacing:-.14px;color:#1f2937}}
{A} :is(ul,ol).wp-block-list li{{margin:0;padding:16px 0 0;font-size:inherit;line-height:inherit;color:inherit;text-align:left}}
{A} :is(ul,ol).wp-block-list li::marker{{color:#1f2937}}
{A} :is(ul,ol).wp-block-list :is(ul,ol){{margin:0;padding:0 0 12px 16px;font-size:18px;line-height:28px;font-weight:400;letter-spacing:-.14px}}
{A} :is(ul,ol).wp-block-list :is(ul,ol) li{{padding-top:16px}}
{A} :is(ul,ol).wp-block-list li:has(>:is(ul,ol)){{padding-top:8px;font-size:16px;line-height:26px;font-weight:600;letter-spacing:0}}
{A} :is(ul,ol).wp-block-list li:has(>:is(ul,ol))>:is(strong,b){{font-weight:600}}
{top('figure.wp-block-image', 'div.wp-block-image')}{{margin:0;padding:20px 0 4px;text-align:center}}
{A} .wp-block-image figure{{margin:0 auto}}
{A} .vietnix-banner-item,{A} .vietnix-banner-content{{display:block;width:100%;max-width:100%}}
{A} .vietnix-banner-item img{{display:block;width:100%;max-width:100%;height:auto}}
{A} .wp-block-image img{{box-sizing:border-box;display:block;max-width:100%;height:auto;margin:0 auto;border:2px solid #bfdbfe33;border-radius:8px}}
{A} .wp-block-image.size-full img,{A} .wp-block-image .size-full img{{width:100%}}
{A} .wp-block-image figcaption{{max-width:600px;margin:0 auto;padding:12px 0 10px;font-size:14px;line-height:20px;font-weight:400;color:#6b7280;text-align:center}}
{top('p:first-of-type:not(:is(h2,h3,h4,h5,h6,ul,ol,figure,table,blockquote,.wp-block-table)~p)')}{{position:relative;margin-top:12px;padding:20px 24px 20px 43px;border:0;border-radius:8px;background:#eff6ff}}
{top('p:first-of-type:not(:is(h2,h3,h4,h5,h6,ul,ol,figure,table,blockquote,.wp-block-table)~p)::before')}{{content:"";position:absolute;left:20px;top:20px;bottom:20px;width:3px;border-radius:3px;background:#007cfc}}
'''
G1_MOB = f'''
{top('p')}{{padding-top:12px;font-size:16px;line-height:26px}}
{top('h2')}{{padding-top:28px;font-size:24px;line-height:30px;letter-spacing:-.048px}}
{top('h3')}{{padding-top:16px;font-size:17px;line-height:22px;letter-spacing:-.017px}}
{top('h4')}{{padding-top:16px;font-size:16px;line-height:22px;letter-spacing:-.016px}}
{top('h5', 'h6')}{{padding-top:12px;font-size:15px;line-height:22px}}
{top('ul', 'ol')}{{padding-left:24px;font-size:16px;line-height:24px}}
{A} :is(ul,ol).wp-block-list li{{padding-top:12px}}
{A} :is(ul,ol).wp-block-list :is(ul,ol){{padding:0 0 8px 12px;font-size:16px;line-height:24px}}
{A} :is(ul,ol).wp-block-list :is(ul,ol) li{{padding-top:12px}}
{A} :is(ul,ol).wp-block-list li:has(>:is(ul,ol)){{padding-top:4px;font-size:16px;line-height:26px}}
{top('figure.wp-block-image', 'div.wp-block-image')}{{padding:16px 0 0}}
{A} .wp-block-image img{{border-radius:4px}}
{A} .wp-block-image figcaption{{padding:8px 0 6px}}
{top('p:first-of-type:not(:is(h2,h3,h4,h5,h6,ul,ol,figure,table,blockquote,.wp-block-table)~p)')}{{margin-top:8px;padding:16px 20px 16px 35px}}
{top('p:first-of-type:not(:is(h2,h3,h4,h5,h6,ul,ol,figure,table,blockquote,.wp-block-table)~p)::before')}{{left:16px;top:16px;bottom:16px}}
'''

# ───────── G2: Key points (GB .gbrx-cdlsdz — Figma 1489:45403, mobile 1470:50624) + nút J6
KP = '%S .sp26-article .gbrx-cdlsdz'
ICON_LIST = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='24' height='24' viewBox='0 0 24 24' fill='none'%3E%3Cpath d='M3 17L5 19L9 15M3 7L5 9L9 5M13 6H21M13 12H21M13 18H21' stroke='%230071E6' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\")"
ICON_CHEV = "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 16 16' fill='none'%3E%3Cpath d='M4 6L8 10L12 6' stroke='%230071E6' stroke-width='1.33333' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E\")"
G2 = f'''
{KP}{{display:block;width:100%;margin:0;padding:20px 0 0;border:0;background:none;min-height:0}}
{KP} .gbrx-kxochj{{display:block;width:100%;max-width:none;margin:0;padding:0;border:0;background:none}}
{KP} .gbrx-xitoha{{position:relative;display:flex;flex-direction:column;width:100%;margin:0;padding:1px;border:1px solid #bfdbfe;border-radius:8px;background:#fff;overflow:hidden;box-shadow:none}}
{KP} .gbrx-iyyacm{{display:flex;flex-direction:row;align-items:center;gap:12px;width:100%;margin:0;padding:12px 20px;border:0;background:#eaf3ff}}
{KP} .gbrx-arksum{{flex:none;width:24px;height:24px;font-size:0;line-height:0;background:{ICON_LIST} center/24px 24px no-repeat;color:transparent}}
{KP} .gbrx-arksum::before{{content:none;display:none}}
{KP} .gbrx-brkyar{{margin:0;padding:0;border:0;font-size:20px;line-height:26px;font-weight:600;letter-spacing:-.02px;color:#1f2937}}
{KP} .gbrx-duyerp{{display:block;width:100%;margin:0;padding:20px 20px 16px;border:0;background:#fff}}
{KP} .gbrx-kjwgyv{{width:100%;margin:0;padding:0}}
{KP} .gbrx-kjwgyv :is(div,p){{margin:0;padding:0;font-size:18px;line-height:30px}}
{KP} .gbrx-kjwgyv :is(ul,ol){{margin:0;padding:12px 0 0 8px;list-style:none}}
{KP} .gbrx-kjwgyv li{{position:relative;margin:0;padding:0 0 0 20px;font-size:18px;line-height:30px;color:#1f2937;text-align:left;list-style:none}}
{KP} .gbrx-kjwgyv li+li{{padding-top:8px}}
{KP} .gbrx-kjwgyv li::before{{content:"•";position:absolute;left:0;width:4px;text-align:center;color:#0071e5}}
{KP} .gbrx-kjwgyv li::marker{{content:none}}
{KP} .gbrx-kjwgyv :is(b,strong){{font-weight:700}}
{KP} .gbrx-kjwgyv span{{font:inherit}}
{KP} .gbrx-jjprkh{{display:none}}
{KP} .sp26-kp-hide{{display:none}}
{KP} .sp26-kp-more{{display:inline-flex;align-items:center;gap:4px;margin:8px 0 0;padding:0;border:0;background:none;font-size:16px;line-height:24px;font-weight:500;color:#0071e5;cursor:pointer;text-decoration:none}}
{KP} .sp26-kp-more::after{{content:"";width:16px;height:16px;background:{ICON_CHEV} center/16px 16px no-repeat;transition:transform .2s}}
{KP} .sp26-kp-more[aria-expanded="true"]::after{{transform:rotate(180deg)}}
{KP} .sp26-kp-more:hover{{text-decoration:underline}}
{KP} .sp26-kp-more:focus-visible{{outline:2px solid #0071e5;outline-offset:2px;border-radius:4px}}
'''
G2_MOB = f'''
{KP}{{padding-top:16px}}
{KP} .gbrx-iyyacm{{padding:8px 16px}}
{KP} .gbrx-brkyar{{font-size:17px;line-height:22px;letter-spacing:-.017px}}
{KP} .gbrx-duyerp{{padding:16px 16px 12px}}
{KP} .gbrx-kjwgyv :is(ul,ol){{padding:8px 0 0 4px}}
{KP} .gbrx-kjwgyv li{{padding-left:16px;font-size:16px;line-height:26px}}
{KP} .gbrx-kjwgyv li+li{{padding-top:4px}}
{KP} .gbrx-kjwgyv :is(div,p){{font-size:16px;line-height:26px}}
{KP} .sp26-kp-more{{gap:2px;margin-top:4px}}
'''

# ───────── G3: Box trích dẫn chuyên gia (GB .gbrx-ibntmx, 480025) → Figma "_Expert Tips" 1470:46045 / mobile 1470:50719
# (plan §6 ghi 1470:46024 "Quảng cáo dịch vụ" — nội dung thật là trích dẫn + tác giả → khớp Expert Tips; ghi delta log)
EX = '%S .sp26-article .gbrx-ibntmx'
G3 = f'''
{EX}{{display:block;width:100%;margin:0;padding:20px 0 12px;border:0;background:none;box-shadow:none}}
{EX} :is(.gbrx-cufrbg,.gbrx-wmxgpt,.gbrx-eomhvl,.gbrx-dgwntw,.gbrx-mkanin,.gbrx-tkorkd){{width:100%;max-width:none;margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none}}
{EX} .gbrx-knsogl{{position:relative;display:block;width:100%;margin:0;padding:12px 20px 12px 27px;border:0;border-radius:4px;background:#f9fafb;box-shadow:none;overflow:hidden}}
{EX} .gbrx-knsogl::before{{content:"";position:absolute;left:0;top:0;bottom:0;width:3px;background:#007cfc}}
{EX} .gbrx-cufrbg{{display:flex;flex-direction:column;align-items:stretch;gap:0}}
{EX} .gbrx-eomhvl{{display:block;width:auto}}
{EX} .gbrx-nlcgnn,{EX} .gbrx-rscqyg{{display:none}}
{EX} .gbrx-ntrenq{{margin:0;padding:0;font-size:14px;line-height:21px;font-weight:600;letter-spacing:0;color:#007cfc;text-align:left}}
{EX} .gbrx-dgwntw{{padding-top:8px}}
{EX} .gbrx-mkanin :is(p,li){{margin:0;padding:0;font-size:18px;line-height:28px;font-weight:400;letter-spacing:-.14px;color:#1f2937;text-align:left}}
{EX} .gbrx-mkanin p+p{{padding-top:8px}}
{EX} .gbrx-tkorkd{{display:flex;flex-direction:column;gap:8px;padding-top:20px}}
{EX} .gbrx-tkorkd>.brxe-block{{display:flex;flex-direction:row;align-items:center;gap:12px;width:100%;margin:0;padding:0;border:0;background:none}}
{EX} .gbrx-tkorkd>.brxe-block>.brxe-div:first-child{{flex:none;width:36px;height:36px;margin:0;padding:0;border:0;background:none}}
{EX} .gbrx-tkorkd .brxe-image{{display:block;width:36px;height:36px;margin:0;padding:0;border:0;border-radius:50%;overflow:hidden;background:linear-gradient(180deg,#698adb33,#071d4e33)}}
{EX} .gbrx-tkorkd .brxe-image img,{EX} .gbrx-tkorkd img.brxe-image{{display:block;width:100%;height:100%;max-width:none;object-fit:cover;object-position:center top;border:0;border-radius:50%}}
{EX} .gbrx-tkorkd>.brxe-block>.brxe-block{{display:flex;flex-direction:column;align-items:flex-start;gap:0;flex:1 1 0;min-width:0;margin:0;padding:0}}
{EX} .gbrx-tkorkd>.brxe-block>.brxe-block>.brxe-heading:first-child,{EX} .gbrx-tkorkd>.brxe-block>.brxe-block>.brxe-heading:first-child a{{margin:0;padding:0;font-size:14px;line-height:20px;font-weight:600;color:#4b5563;text-decoration:none}}
{EX} .gbrx-tkorkd>.brxe-block>.brxe-block>.brxe-heading:first-child a:hover{{color:#0071e5}}
{EX} .gbrx-tkorkd>.brxe-block>.brxe-block>.brxe-heading:nth-child(2){{margin:0;padding:0;font-size:14px;line-height:20px;font-weight:400;color:#6b7280}}
'''
G3_MOB = f'''
{EX}{{padding:16px 0 8px}}
{EX} .gbrx-knsogl{{padding:8px 16px 8px 23px}}
{EX} .gbrx-ntrenq{{font-size:13px;line-height:18px}}
{EX} .gbrx-dgwntw{{padding-top:4px}}
{EX} .gbrx-mkanin :is(p,li){{font-size:16px;line-height:24px}}
{EX} .gbrx-tkorkd{{padding-top:16px}}
{EX} .gbrx-tkorkd>.brxe-block{{gap:8px}}
'''

# ───────── G4: Link liên quan — nvx/blockquote "urls" (.vnx-blockquote-block.list_block) + .vnx-view-more-block
#           → Figma "Most popular" 1470:46267 / mobile 1470:50884 (tiêu đề semibold + danh sách link chấm tròn #348efe)
LB = '%S .sp26-article .vnx-blockquote-block.list_block'
VM = '%S .sp26-article .vnx-view-more-block'
G4 = f'''
{LB},{VM}{{width:100%;margin:0;padding:32px 0 12px;border:0;border-radius:0;background:none;box-shadow:none}}
{LB} .vnx_block_wrapper{{margin:0;padding:0;border:0;border-radius:0;background:none;box-shadow:none}}
{LB} .blockquote_title{{margin:0;padding:0;font-size:16px;line-height:24px;font-weight:600;color:#1f2937;text-align:left}}
{LB} ul,{VM} ul{{display:block;gap:0;margin:0;padding:0 0 0 8px;border:0;border-radius:0;background:none;list-style:none}}
{LB} li,{VM} li{{position:relative;display:block;margin:0;padding:12px 0 0 24px;font-size:16px;line-height:24px;color:#348efe;text-align:left;list-style:none}}
{LB} li::before,{VM} li::before{{content:"";position:absolute;left:8px;top:22px;width:5px;height:5px;border-radius:50%;background:#348efe}}
{LB} li::marker,{VM} li::marker{{content:none}}
{LB} :is(.vnx-blockquote-icon,img),{VM} :is(.list-bullet,img){{display:none}}
{LB} a,{VM} a{{display:inline;margin:0;padding:0;font-size:16px;line-height:24px;font-weight:400;color:#348efe;text-decoration:underline;text-underline-position:from-font;text-decoration-thickness:from-font}}
{LB} a span{{font:inherit;color:inherit}}
{LB} a:hover,{VM} a:hover{{color:#0071e5}}
{VM}{{padding-top:20px}}
{VM} .before_url{{margin:0 4px 0 0;font-size:16px;line-height:24px;font-weight:600;color:#1f2937}}
{VM} li:first-child{{padding-top:0}}
{VM} li:first-child::before{{top:10px}}
'''
G4_MOB = f'''
{LB}{{padding:24px 0 8px}}
{LB} .blockquote_title{{font-size:15px;line-height:22px}}
{LB} ul,{VM} ul{{padding-left:4px}}
{LB} li,{VM} li{{padding-left:20px}}
{LB} li::before,{VM} li::before{{left:6px}}
{VM}{{padding:16px 0 8px}}
'''

# ───────── G5: Note (.wp-block-vnx-note-block) → Figma "Note-block" 1470:46163 / mobile 1470:50770
# Block cũ không có ô tiêu đề → không chèn header "Lưu ý" (chỉ áp hộp + màu chữ). Ghi delta log.
NB = '%S .sp26-article .wp-block-vnx-note-block'
G5 = f'''
{NB}{{width:100%;margin:20px 0 12px;padding:20px;border:1px solid #f4dbbf;border-radius:8px;background:#fffbeb;box-shadow:none;color:#92400e}}
{NB}::before,{NB}::after{{content:none;display:none}}
{NB} :is(p,li){{margin:0;padding:0;font-size:18px;line-height:28px;font-weight:400;letter-spacing:-.14px;color:#92400e;text-align:left}}
{NB} p+p{{padding-top:8px}}
{NB} :is(strong,b){{font-weight:600;color:#b45309}}
{NB} :is(ul,ol){{margin:0;padding:12px 0 0 28px}}
{NB} li{{line-height:30px}}
{NB} li+li{{padding-top:8px}}
{NB} li::marker{{color:#92400e}}
{NB} a{{color:#0071e5}}
{top('div.wp-block-columns')}{{margin:0;padding:0;gap:0}}
{top('div.wp-block-columns .wp-block-column')}{{margin:0;padding:0}}
'''
G5_MOB = f'''
{NB}{{margin:16px 0 8px;padding:16px;border-radius:4px}}
{NB} :is(p,li){{font-size:16px;line-height:24px}}
{NB} li{{line-height:26px}}
{NB} li+li{{padding-top:4px}}
{NB} :is(ul,ol){{padding:8px 0 0 20px}}
'''

# ───────── G6: So sánh ưu/nhược (.vnx-compare-block) → Figma "comparison-columns" 1470:46047 / mobile 1470:50649
# Màu nền cột là inline style của block cũ → cần !important (imp() đã thêm). Icon img.list-bullet cũ ẩn, thay bằng ::before SVG Figma.
def _uri(svg):
    return 'url("data:image/svg+xml,' + svg.replace('"', "'").replace('#', '%23').replace('<', '%3C').replace('>', '%3E') + '")'
IC_UP = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 22 22" fill="none"><path d="M6.416 9.166V20.167M13.749 5.389L12.833 9.166H18.177C18.462 9.166 18.743 9.232 18.997 9.36C19.252 9.487 19.473 9.672 19.644 9.899C19.815 10.127 19.93 10.391 19.981 10.671C20.032 10.952 20.017 11.24 19.937 11.513L17.801 18.847C17.69 19.228 17.459 19.562 17.141 19.8C16.824 20.038 16.438 20.167 16.041 20.167H3.665C3.179 20.167 2.713 19.974 2.369 19.63C2.025 19.286 1.832 18.82 1.832 18.333V11C1.832 10.513 2.025 10.047 2.369 9.703C2.713 9.359 3.179 9.166 3.665 9.166H6.196C6.537 9.166 6.871 9.07 7.161 8.891C7.451 8.711 7.685 8.454 7.837 8.148L11 1.832C11.432 1.837 11.857 1.94 12.244 2.133C12.631 2.326 12.969 2.604 13.234 2.946C13.498 3.288 13.682 3.685 13.771 4.108C13.861 4.532 13.853 4.969 13.749 5.389Z" stroke="#10B981" stroke-width="2" stroke-linecap="round"/></svg>')
IC_WARN = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 22 22" fill="none"><path d="M10.999 8.249V11.916M10.999 15.582H11.008M19.919 16.499L12.585 3.666C12.426 3.384 12.194 3.149 11.913 2.986C11.633 2.822 11.315 2.736 10.99 2.736C10.666 2.736 10.348 2.822 10.067 2.986C9.787 3.149 9.555 3.384 9.395 3.666L2.062 16.499C1.9 16.779 1.816 17.097 1.816 17.42C1.817 17.743 1.903 18.06 2.066 18.34C2.229 18.619 2.463 18.85 2.744 19.01C3.025 19.169 3.343 19.252 3.666 19.249H18.333C18.655 19.249 18.971 19.164 19.249 19.003C19.527 18.842 19.759 18.61 19.919 18.332C20.08 18.053 20.164 17.737 20.164 17.415C20.164 17.094 20.08 16.778 19.919 16.499Z" stroke="#EF4444" stroke-width="2" stroke-linecap="round"/></svg>')
IC_OK = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M14.533 6.668C14.838 8.162 14.621 9.715 13.918 11.069C13.216 12.422 12.071 13.494 10.674 14.106C9.277 14.717 7.713 14.832 6.242 14.429C4.771 14.027 3.483 13.133 2.591 11.895C1.7 10.658 1.26 9.152 1.344 7.63C1.429 6.107 2.032 4.66 3.055 3.528C4.077 2.397 5.457 1.651 6.963 1.413C8.469 1.176 10.012 1.462 11.332 2.224M6 7.334L8 9.334L14.666 2.667" stroke="#10B981" stroke-width="1.5" stroke-linecap="round"/></svg>')
IC_NO = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M10 6L6 10M6 6L10 10M14.666 8C14.666 11.681 11.681 14.666 8 14.666C4.317 14.666 1.332 11.681 1.332 8C1.332 4.317 4.317 1.332 8 1.332C11.681 1.332 14.666 4.317 14.666 8Z" stroke="#EF4444" stroke-width="1.5" stroke-linecap="round"/></svg>')
CP = '%S .sp26-article .vnx-compare-block'
G6 = f"""
{CP}{{width:100%;margin:0;padding:20px 0 8px;border:0;background:none}}
{CP} .vnx-row{{display:flex;flex-wrap:nowrap;align-items:stretch;gap:20px;margin:0;padding:0}}
{CP} .vnx-col{{flex:1 1 0;min-width:0;max-width:none;width:auto;margin:0;padding:0;border:1px solid #d1f2e5;border-radius:12px;overflow:hidden;background:#fff;box-shadow:none}}
{CP} .vnx-col.right{{border-color:#fed7d7}}
{CP} .col_title{{display:flex;align-items:center;gap:12px;margin:0;padding:16px 20px;border:0;border-bottom:1px solid #d1f2e5;border-radius:0;background:#e6f7f0;font-size:18px;line-height:22px;font-weight:700;color:#065f46;text-align:left}}
{CP} .col_title::before{{content:"";flex:0 0 22px;width:22px;height:22px;background:{IC_UP} center/22px 22px no-repeat}}
{CP} .right .col_title{{border-bottom-color:#fed7d7;background:#ffebeb;color:#9b2c2c}}
{CP} .right .col_title::before{{background-image:{IC_WARN}}}
{CP} ul.list_wrapper{{display:flex;flex-direction:column;gap:16px;margin:0;padding:16px;border:0;background:none;list-style:none}}
{CP} ul.list_wrapper li{{display:flex;align-items:flex-start;gap:12px;margin:0;padding:0;list-style:none;background:none}}
{CP} ul.list_wrapper li::marker{{content:none}}
{CP} ul.list_wrapper li::before{{content:"";position:static;flex:0 0 16px;width:16px;height:16px;margin-top:5px;border-radius:0;background:{IC_OK} center/16px 16px no-repeat}}
{CP} .right ul.list_wrapper li::before{{background-image:{IC_NO}}}
{CP} img.list-bullet{{display:none}}
{CP} .item_content{{flex:1 1 0;min-width:0;margin:0;padding:0}}
{CP} .item_content :is(p,li){{margin:0;padding:0;font-size:16px;line-height:26px;font-weight:400;letter-spacing:0;color:#1f2937;text-align:left}}
{CP} .item_content p+p{{padding-top:8px}}
"""
G6_MOB = f"""
{CP}{{padding:16px 0 4px}}
{CP} .vnx-row{{flex-direction:column;gap:16px}}
{CP} .vnx-col{{flex:none;width:100%}}
{CP} .col_title{{gap:8px;padding:12px 16px}}
{CP} ul.list_wrapper{{gap:12px;padding:12px}}
{CP} ul.list_wrapper li{{gap:8px}}
"""

# ───────── G7: Featured snippet (.wp-block-vnx-featured-snippet) → Figma "Feature Snippet" 1489:45837 / mobile 1489:45822
# Giữ nguyên h2 (mục lục ftwp đọc h2 này) — chỉ đổi style thành thanh tiêu đề của hộp.
FS = '%S .sp26-article .wp-block-vnx-featured-snippet'
G7 = f"""
{FS}{{position:relative;width:100%;margin:20px 0 0;padding:0;border:1px solid #bfdbfe;border-radius:8px;overflow:hidden;background:#fff;box-shadow:none}}
{FS}::before,{FS}::after{{content:none;display:none}}
{FS}>h2{{position:static;display:block;width:auto;max-width:none;margin:0;padding:12px 24px;border:0;border-bottom:1px solid #bfdbfe;border-radius:0;background:#eff6ff;box-shadow:none;font-size:20px;line-height:26px;font-weight:700;letter-spacing:-.02px;color:#1f2937;text-align:left}}
{FS}>h2::before,{FS}>h2::after{{content:none;display:none}}
{FS}>:is(ol,ul){{margin:0;padding:16px 16px 16px 43px;border:0;background:#fff;font-size:18px;line-height:28px;letter-spacing:-.14px;color:#0071e5}}
{FS}>ol{{list-style:decimal}}
{FS}>ul{{list-style:disc}}
{FS} li{{margin:0;padding:0;font-size:inherit;line-height:inherit;color:#0071e5;text-align:left}}
{FS} li+li{{padding-top:8px}}
{FS} li::marker{{color:#0071e5}}
{FS} li::before{{content:none;display:none}}
{FS} li a{{color:#0071e5;text-decoration:none}}
{FS} li a:hover{{color:#005bb8;text-decoration:underline}}
"""
G7_MOB = f"""
{FS}{{margin-top:16px}}
{FS}>h2{{padding:8px 20px;font-size:17px;line-height:22px;letter-spacing:-.017px}}
{FS}>:is(ol,ul){{padding:12px 12px 12px 36px;font-size:16px;line-height:24px}}
{FS} li+li{{padding-top:4px}}
"""

# ───────── G8: FAQ Rank Math (.rank-math-block) → Figma "FAQ" 1470:46265 / mobile 1470:50882
# Giữ JS đóng/mở cũ (toggle .faq-active + inline display của .rank-math-answer); chỉ đổi giao diện, icon +/− vẽ bằng SVG.
IC_PLUS = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10 4V16M4 10H16" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/></svg>')
IC_MINUS = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M4 10H16" stroke="#0071e5" stroke-width="1.6" stroke-linecap="round"/></svg>')
FQ = '%S .sp26-article .rank-math-block'
G8 = f"""
{FQ}{{width:100%;margin:24px 0 12px;padding:0;border:1px solid #f1f5f9;border-radius:8px;background:#f9fafb;box-shadow:none}}
{FQ} .vnx-rank-math-title{{margin:0;padding:20px 20px 0;border:0;background:none}}
{FQ} .vnx-rank-math-title h2{{position:static;margin:0;padding:0 0 16px;border:0;border-bottom:1px solid #f1f5f9;background:none;font-size:28px;line-height:34px;font-weight:600;letter-spacing:-.056px;color:#1f2937;text-align:left}}
{FQ} .vnx-rank-math-title h2::before,{FQ} .vnx-rank-math-title h2::after{{content:none;display:none}}
{FQ} .vnx-rank-math-title-icon{{display:none}}
{FQ} .rank-math-list{{margin:0;padding:4px 20px 20px;border:0;background:none}}
{FQ} .rank-math-list-item{{margin:0;padding:16px 0;border:0;border-bottom:1px solid #e2e8f0;border-radius:0;background:none;box-shadow:none}}
{FQ} .rank-math-list-item:last-child{{border-bottom:0;padding-bottom:0}}
{FQ} .rank-math-question{{position:relative;margin:0;padding:0 48px 0 0;border:0;background:none;font-size:16px;line-height:24px;font-weight:600;letter-spacing:0;color:#1f2937;text-align:left;cursor:pointer}}
{FQ} .rank-math-question::before{{content:none;display:none}}
{FQ} .rank-math-question::after{{content:"";position:absolute;right:0;top:2px;left:auto;bottom:auto;width:20px;height:20px;border:0;border-radius:0;transform:none;background:{IC_PLUS} center/20px 20px no-repeat}}
{FQ} .rank-math-question.faq-active{{color:#0071e5}}
{FQ} .rank-math-question.faq-active::after{{background-image:{IC_MINUS}}}
{FQ} .rank-math-question:hover{{color:#0071e5}}
{FQ} .rank-math-answer{{margin:0;padding:10px 0 0;border:0;background:none}}
{FQ} .rank-math-answer :is(p,li){{margin:0;padding:0;font-size:16px;line-height:24px;font-weight:400;letter-spacing:0;color:#4b5563;text-align:left}}
{FQ} .rank-math-answer p+p,{FQ} .rank-math-answer li+li{{padding-top:8px}}
{FQ} .rank-math-answer :is(ul,ol){{margin:0;padding:8px 0 0 24px}}
{FQ} .rank-math-answer :is(strong,b){{font-weight:600;color:#1f2937}}
"""
G8_MOB = f"""
{FQ}{{margin:20px 0 8px;border-radius:4px}}
{FQ} .vnx-rank-math-title{{padding:16px 16px 0}}
{FQ} .vnx-rank-math-title h2{{padding-bottom:12px;font-size:22px;line-height:28px;letter-spacing:-.044px}}
{FQ} .rank-math-list{{padding:4px 16px 16px}}
{FQ} .rank-math-list-item{{padding:12px 0}}
{FQ} .rank-math-question{{padding-right:40px;font-size:15px;line-height:22px}}
{FQ} .rank-math-question::after{{top:1px}}
{FQ} .rank-math-answer{{padding-top:6px}}
{FQ} .rank-math-answer :is(p,li){{font-size:15px;line-height:22px}}
"""

# ───────── G9: Video nhúng (figure.wp-block-embed) → Figma "Video embed" 1470:46258 (16:9, r20, viền #f1f5f9, caption 13/20)
EM = '%S .sp26-article figure.wp-block-embed'
G9 = f"""
{EM}{{width:100%;margin:0;padding:24px 0 10px}}
{EM} .wp-block-embed__wrapper{{position:relative;width:100%;aspect-ratio:16/9;height:auto;margin:0;padding:0;border:1px solid #f1f5f9;border-radius:20px;overflow:hidden;background:#0c0c0d}}
{EM} .wp-block-embed__wrapper::before{{content:none;display:none;padding:0}}
{EM} .wp-block-embed__wrapper :is(iframe,video,img){{position:absolute;inset:0;display:block;width:100%;height:100%;max-width:none;border:0;border-radius:0}}
{EM} figcaption{{margin:0;padding:12px 4px 0;font-size:13px;line-height:20px;font-weight:400;letter-spacing:-.013px;color:#6b7280;text-align:center}}
"""
G9_MOB = f"""
{EM}{{padding:16px 0 8px}}
{EM} .wp-block-embed__wrapper{{border-radius:12px}}
{EM} figcaption{{padding-top:8px}}
"""

# ───────── G10: Bảng (figure.wp-block-table) → Figma Tables 393:28759 (desktop) / 1470:50721 (mobile)
# Desktop: header #347aec chữ trắng, hàng chẵn #f3f4f6, cột 1 đậm, viền #e2e8f0, r8.
# Mobile: bảng đúng 3 cột → cột 1 thành dòng nhãn full-width, 2 ô còn lại cạnh nhau (CSS grid, không cần JS);
#         bảng khác số cột → cuộn ngang trong khung.
TB = '%S .sp26-article figure.wp-block-table'
T3 = f'{TB}:has(tr>:nth-child(3)):not(:has(tr>:nth-child(4))):not(.vnx-table--compare)'
G10 = f"""
{TB}{{width:100%;margin:0;padding:20px 0 4px;overflow-x:auto;-webkit-overflow-scrolling:touch}}
{TB} table{{width:100%;max-width:none;margin:0;padding:0;border:1px solid #e2e8f0;border-collapse:separate;border-spacing:0;border-radius:8px;overflow:hidden;background:#fff;box-shadow:0 1px 3px #1018281a,0 1px 2px #1018280f;font-size:16px;line-height:24px;color:#333}}
{TB} :is(th,td){{min-width:0;padding:12px 16px;border:0;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;background:none;font-size:16px;line-height:24px;font-weight:400;color:#333;vertical-align:middle;word-break:normal;overflow-wrap:anywhere}}
{TB} :is(th,td):last-child{{border-right:0}}
{TB} table :is(th,td),{TB} table :is(th,td)[class*=has-text-align]{{text-align:left}}
{TB}:has(tr>:nth-child(3)) tr:first-child>:first-child{{width:200px}}
{TB} tbody tr:last-child>*,{TB} table>tr:last-child>*{{border-bottom:0}}
{TB} :is(thead,tbody,tfoot,tr){{border:0}}
{TB} thead :is(th,td){{background:#347aec;font-weight:600;color:#fff}}
{TB} tbody tr{{background:#fff}}
{TB} tbody tr:nth-child(even){{background:#f3f4f6}}
{TB} tbody :is(th,td):first-child{{font-weight:600}}
{TB} :is(th,td) :is(p,li){{margin:0;padding:0;font-size:inherit;line-height:inherit;text-align:inherit}}
{TB} :is(th,td) a{{color:#0071e5}}
{TB} thead a{{color:#fff}}
{TB} figcaption{{margin:0;padding:12px 4px 0;font-size:13px;line-height:20px;color:#6b7280;text-align:center}}
"""
G10_MOB = f"""
{TB} table{{min-width:560px}}
{TB} :is(th,td){{padding:8px 12px;font-size:15px;line-height:22px}}
{T3} table{{display:block;min-width:0;table-layout:auto}}
{T3} :is(thead,tbody){{display:block}}
{T3} tr{{display:grid;grid-template-columns:1fr 1fr}}
{T3} tr>*,{T3} tr:first-child>:first-child{{width:auto}}
{T3} thead tr>:first-child{{display:none}}
{T3} thead :is(th,td){{display:flex;align-items:center;justify-content:center;text-align:center}}
{T3} thead :is(th,td):nth-child(2){{border-right:1px solid #ffffff4d}}
{T3} tbody tr,{T3} tbody tr:nth-child(even){{background:#fff}}
{T3} tbody tr>:first-child{{grid-column:1/-1;border-right:0;background:#f3f4f6;font-weight:600;text-align:left}}
{T3} tbody tr>:nth-child(2){{border-right:1px solid #e2e8f0}}
{T3} tbody tr>:nth-child(3){{border-right:0}}
{T3} tbody tr:last-child>:first-child{{border-bottom:1px solid #e2e8f0}}
{T3} tbody tr>:not(:first-child){{text-align:left}}
"""

# ───────── G10X: 3 biến thể bảng theo className của block (Figma Tables 393:28758) — biên tập viên gõ vào
#   "Additional CSS class(es)" của block Table. Không có class → giữ mặc định G10 (khớp Table 2 bản nhiều chữ 393:28810).
#   vnx-table--card    Table 1 bảng giá (393:28868 / mobile 881:31058): mobile mỗi hàng thành 1 thẻ; nhãn "RAM: 4 GB" lấy
#                      từ tiêu đề cột qua JS widget "JS – Bảng giá dạng thẻ" (data-label/data-unit; đơn vị = chữ trong ngoặc
#                      ngắn ≤6 ký tự của tiêu đề, vd "RAM (GB)"). Cột cuối = giá/tháng → mobile thêm " đ/tháng".
#   vnx-table--compare Table 2 ít chữ (393:28759 / 393:29096): mobile giữ 3 cột, cột 1 rộng 100px (loại khỏi rule T3).
#   vnx-table--scroll  Table 3 nhiều cột (393:29217 / 393:29412): cột 170px (mobile 150), cột đầu dính trái, cuộn ngang
#                      trong khung, thanh cuộn mảnh 4px. Bảng dùng overflow:clip (không phải hidden) để sticky bám theo figure.
TC = f'{TB}.vnx-table--card'
TP = f'{TB}.vnx-table--compare'
TX = f'{TB}.vnx-table--scroll'
G10X = f"""
{TC}{{padding:20px 0 12px}}
{TC} table{{box-shadow:none;color:#1f2937}}
{TC} table :is(th,td){{padding:16px;color:#1f2937;text-align:center}}
{TC} table thead :is(th,td){{height:80px;background:#007cfc;color:#fff;text-align:center}}
{TC} table tbody :is(th,td):first-child{{text-align:left}}
{TC} table :is(th,td):last-child{{width:155px}}
{TC} table tbody :is(th,td):last-child{{text-align:right;font-weight:600;color:#005dbd}}
{TX}{{margin:20px 0 4px;padding:0;border:1px solid #e2e8f0;border-radius:8px;background:#fff;box-shadow:0 1px 3px #1018281a,0 1px 2px #1018280f;scrollbar-width:thin;scrollbar-color:#999ea8 #ededf2}}
{TX}::-webkit-scrollbar{{height:4px}}
{TX}::-webkit-scrollbar-track{{background:#ededf2;border-radius:2px}}
{TX}::-webkit-scrollbar-thumb{{background:#999ea8;border-radius:2px}}
{TX} table{{width:auto;min-width:100%;table-layout:auto;overflow:clip;border:0;border-radius:0;box-shadow:none}}
{TX} table :is(th,td),{TX} tr:first-child>:first-child{{width:170px;min-width:170px}}
{TX} tbody :is(th,td){{background:#fff}}
{TX} tbody tr:nth-child(even)>*{{background:#f3f4f6}}
{TX} tr>:first-child{{position:sticky;left:0;z-index:1;background:#fff}}
{TX} thead tr>:first-child{{z-index:2;background:#347aec}}
{TX} tbody tr:nth-child(even)>:first-child{{background:#f3f4f6}}
"""
G10X_MOB = f"""
{TC}{{overflow:visible;padding:20px 0 12px}}
{TC} table{{display:block;width:100%;min-width:0;overflow:clip;table-layout:auto}}
{TC} table :is(thead,tbody){{display:block}}
{TC} table thead{{position:sticky;top:129px;z-index:2}}
{TC} table thead tr{{display:block}}
{TC} table thead :is(th,td){{display:none}}
{TC} table thead tr:first-child>:first-child{{display:block;width:auto;height:auto;padding:20px;border:0;font-size:15px;line-height:22px;text-align:left}}
{TC} table tbody tr{{display:flex;flex-wrap:wrap;align-items:center;column-gap:8px;padding:12px;border-bottom:1px solid #e2e8f0}}
{TC} table tbody tr:last-child{{border-bottom:0}}
{TC} table tbody tr::before{{content:"";order:2;flex:0 0 100%;height:0}}
{TC} table tbody :is(th,td){{display:block;width:auto;min-width:0;padding:0;border:0;font-size:15px;line-height:22px;font-weight:400;color:#1f2937;text-align:left}}
{TC} table tbody :is(th,td):first-child{{order:0;flex:1 1 0;font-weight:600}}
{TC} table tbody :is(th,td):last-child{{order:1;flex:0 0 auto;width:auto;text-align:right;font-weight:600;color:#005dbd}}
{TC} table tbody :is(th,td):last-child::after{{content:" đ/tháng";font-weight:400;color:#4b5563}}
{TC} table tbody :is(th,td):not(:first-child):not(:last-child){{order:3;margin-top:8px}}
{TC} table tbody :is(th,td):not(:first-child):not(:nth-last-child(-n+2)){{padding-right:9px;background:linear-gradient(#ccd1d9,#ccd1d9) 100% 50%/1px 16px no-repeat}}
{TC} table tbody [data-label]:not(:first-child):not(:last-child)::before{{content:attr(data-label) ": ";color:#4b5563}}
{TC} table tbody [data-unit]:not(:last-child)::after{{content:" " attr(data-unit)}}
{TP} table{{min-width:0}}
{TP} table :is(th,td){{padding:12px;color:#1f2937}}
{TP} table tr:first-child>:first-child{{width:100px}}
{TP} table thead :is(th,td){{background:#007cfc;color:#fff;text-align:center}}
{TX} table{{min-width:0}}
{TX} table :is(th,td),{TX} tr:first-child>:first-child{{width:150px;min-width:150px;padding:16px 12px}}
{TX} thead tr>:first-child,{TX} thead :is(th,td){{background:#007cfc}}
"""

# ───────── G11: Blockquote cơ bản (vnx-blockquote-block.basic_block) — 5 biến thể
#   quote_block   → Figma Blockquote 82:8719 (nền #f9fafb, viền trái 3px #007cfc, r4, chữ 16/28 nghiêng 500)
#   example_block → Figma Example Block 184:12016 (nền #fff6f4, viền #ffe2cc, r8, p20, chữ 18/28)
#   info_block    → Figma Tip 82:8738 (nền #eff6ff, r8, p20)
#   warning_block → Figma Note-block 1470:46163 (như G5 + tiêu đề "Lưu ý" #b45309 có icon tam giác)
#   error_block   → KHÔNG có trong Figma: suy ra cùng khung, tông đỏ (#fef2f2 / #fecaca / #991b1b)
BQ = '%S .sp26-article .vnx-blockquote-block.basic_block'
IC_ALERT = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none"><path d="M10.0003 7.49967V10.833M10.0003 14.1663H10.0087M18.109 14.9999L11.4423 3.33319C11.297 3.0767 11.0862 2.86335 10.8314 2.71492C10.5767 2.56649 10.2872 2.48828 9.99234 2.48828C9.69752 2.48828 9.40797 2.56649 9.15324 2.71492C8.8985 2.86335 8.6877 3.0767 8.54234 3.33319L1.87567 14.9999C1.72874 15.2543 1.6517 15.5431 1.65235 15.837C1.653 16.1308 1.73132 16.4192 1.87938 16.673C2.02744 16.9269 2.23996 17.137 2.49542 17.2822C2.75088 17.4274 3.04018 17.5025 3.33401 17.4999H16.6673C16.9598 17.4996 17.2469 17.4223 17.5001 17.2759C17.7532 17.1295 17.9634 16.9191 18.1094 16.6658C18.2555 16.4125 18.3324 16.1252 18.3323 15.8328C18.3322 15.5404 18.2552 15.2531 18.109 14.9999Z" stroke-width="2" stroke-linecap="round" stroke="#D97706"/></svg>')
IC_ERR = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none"><circle cx="10" cy="10" r="8.33" stroke="#DC2626" stroke-width="2"/><path d="M12.5 7.5L7.5 12.5M7.5 7.5L12.5 12.5" stroke="#DC2626" stroke-width="2" stroke-linecap="round"/></svg>')
G11 = f"""
{BQ}{{width:100%;margin:0;padding:20px 0 12px;border:0;border-radius:0;background:none;box-shadow:none}}
{BQ}::before,{BQ}::after,{BQ} .vnx_block_wrapper::before,{BQ} .vnx_block_wrapper::after,{BQ} .vnx-blockquote-content::before,{BQ} .vnx-blockquote-content::after{{content:none;display:none}}
{BQ} .vnx_block_wrapper{{position:relative;margin:0;padding:20px;border:1px solid transparent;border-radius:8px;background:#f9fafb;box-shadow:none}}
{BQ} .vnx_flex{{display:block;gap:0;margin:0;padding:0}}
{BQ} img.vnx-blockquote-icon{{display:none}}
{BQ} .vnx-blockquote-content{{margin:0;padding:0;border:0;background:none}}
{BQ} .vnx-blockquote-content :is(p,li){{margin:0;padding:0;font-size:18px;line-height:28px;font-weight:400;font-style:normal;letter-spacing:-.14px;color:#1f2937;text-align:left}}
{BQ} .vnx-blockquote-content>*+*{{margin-top:0;padding-top:12px}}
{BQ} .vnx-blockquote-content :is(ul,ol){{margin:0;padding:12px 0 0 28px}}
{BQ} .vnx-blockquote-content li{{line-height:30px}}
{BQ} .vnx-blockquote-content li+li{{padding-top:8px}}
{BQ} .vnx-blockquote-content>ol>li{{line-height:28px}}
{BQ} .vnx-blockquote-content>ol>li+li{{padding-top:20px}}
{BQ} .vnx-blockquote-content li>:is(ul,ol){{padding:12px 0 0}}
{BQ} .vnx-blockquote-content li>:is(ul,ol)>li{{line-height:30px}}
{BQ} .vnx-blockquote-content :is(strong,b){{font-weight:700}}
{BQ} .vnx-blockquote-content a{{color:#0071e5}}
{BQ} .blockquote_title{{display:flex;align-items:center;gap:8px;margin:0 0 12px;padding:0;border:0;font-size:16px;line-height:26px;font-weight:600;color:#1f2937}}
{BQ} .blockquote_title::before{{content:none}}
{BQ}.example_block .vnx_block_wrapper{{border-color:#ffe2cc;background:#fff6f4}}
{BQ}.info_block .vnx_block_wrapper{{border-color:transparent;background:#eff6ff}}
{BQ}.quote_block .vnx_block_wrapper{{padding:12px 20px 12px 24px;border:0;border-left:3px solid #007cfc;border-radius:4px;background:#f9fafb}}
{BQ}.quote_block .vnx-blockquote-content :is(p,li){{font-size:16px;line-height:28px;font-weight:500;font-style:italic;letter-spacing:0}}
{BQ}.warning_block .vnx_block_wrapper{{border-color:#f4dbbf;background:#fffbeb}}
{BQ}.warning_block :is(.blockquote_title,.vnx-blockquote-content :is(strong,b)){{color:#b45309}}
{BQ}.warning_block .vnx-blockquote-content :is(p,li){{color:#92400e}}
{BQ}.warning_block .blockquote_title::before{{content:'';display:block;flex:0 0 20px;width:20px;height:20px;background:{IC_ALERT} center/20px no-repeat}}
{BQ}.error_block .vnx_block_wrapper{{border-color:#fecaca;background:#fef2f2}}
{BQ}.error_block :is(.blockquote_title,.vnx-blockquote-content :is(strong,b)){{color:#b91c1c}}
{BQ}.error_block .vnx-blockquote-content :is(p,li){{color:#991b1b}}
{BQ}.error_block .blockquote_title::before{{content:'';display:block;flex:0 0 20px;width:20px;height:20px;background:{IC_ERR} center/20px no-repeat}}
{BQ} .vnx-blockquote-content code{{padding:1px 6px;border-radius:4px;background:#0000000d;font-size:.9em;color:inherit}}
"""
G11_MOB = f"""
{BQ}{{padding:16px 0 8px}}
{BQ} .vnx_block_wrapper{{padding:16px;border-radius:4px}}
{BQ}.quote_block .vnx_block_wrapper{{padding:10px 16px 10px 20px}}
{BQ} .vnx-blockquote-content :is(p,li){{font-size:16px;line-height:24px}}
{BQ}.quote_block .vnx-blockquote-content :is(p,li){{font-size:15px;line-height:24px}}
{BQ} .vnx-blockquote-content li{{line-height:26px}}
{BQ} .vnx-blockquote-content li+li{{padding-top:4px}}
{BQ} .vnx-blockquote-content>*+*{{padding-top:8px}}
{BQ} .vnx-blockquote-content :is(ul,ol){{padding:8px 0 0 20px}}
{BQ} .vnx-blockquote-content>ol>li{{line-height:24px}}
{BQ} .vnx-blockquote-content>ol>li+li{{padding-top:12px}}
{BQ} .vnx-blockquote-content li>:is(ul,ol){{padding:8px 0 0}}
{BQ} .vnx-blockquote-content li>:is(ul,ol)>li{{line-height:26px}}
{BQ} .blockquote_title{{margin-bottom:8px;font-size:15px;line-height:22px}}
"""

# ───────── G12: Khối code (pre.wp-block-code) → Figma highlight-code-block 841:35776 / 1470:46262
#   nền #f8f9fa, viền #e5e7eb, r8, p20, Roboto Mono 14/1.5 #4b5563; nút Copy (J9 chèn .sp26-copy) trắng viền #e5e7eb r8.
#   Không thêm ký tự "$" (code cũ không phân biệt lệnh shell / mã nguồn).
CB = '%S .sp26-article pre.wp-block-code'
IC_COPY = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#111827" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>')
IC_CHECK = _uri('<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#059669" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6L9 17l-5-5"/></svg>')
G12 = f"""
{CB}{{position:relative;width:100%;margin:16px 0 0;padding:20px;border:1px solid #e5e7eb;border-radius:8px;background:#f8f9fa;box-shadow:none;overflow:auto;white-space:pre;font-family:'Roboto Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:1.5;color:#4b5563;tab-size:4}}
{CB}.sp26-has-copy{{padding-right:104px}}
{CB}::before,{CB}::after{{content:none;display:none}}
%S .sp26-article .vnx_wrap>.vnx-clipboard{{display:none}}
{CB} code{{display:block;margin:0;padding:0;border:0;background:none;font:inherit;color:inherit;white-space:inherit;word-break:normal;overflow-wrap:normal}}
{CB} .sp26-copy{{position:absolute;top:16px;right:20px;display:flex;align-items:center;gap:8px;margin:0;padding:8px 12px;border:1px solid #e5e7eb;border-radius:8px;background:#fff;box-shadow:none;font-family:Inter,sans-serif;font-size:12px;line-height:normal;font-weight:500;color:#111827;cursor:pointer;white-space:nowrap}}
{CB} .sp26-copy::before{{content:'';display:block;width:14px;height:14px;background:{IC_COPY} center/14px no-repeat}}
{CB} .sp26-copy:hover{{border-color:#d1d5db;background:#f3f4f6}}
{CB} .sp26-copy.is-copied{{color:#059669}}
{CB} .sp26-copy.is-copied::before{{background-image:{IC_CHECK}}}
"""
G12_MOB = f"""
{CB}{{margin-top:12px;padding:16px;font-size:13px}}
{CB}.sp26-has-copy{{padding-top:52px;padding-right:16px}}
{CB} .sp26-copy{{top:12px;right:12px;padding:6px 10px}}
"""

# ───────── G13: Bảng coupon (div.vnx-table-coupon, plugin vietnix-center) → Figma VNX Block Table Coupon 841:36320
#   header #0071e5 chữ trắng 14 bold, nhóm gói #eff6ff chữ #0071e5 15 bold, ô 16/24 500 #1f2937,
#   % giảm = badge cam #fff7ed/#ffe8ce/#c2410c, nút Sao chép cùng tông cam. Mã + nút cùng 1 ô (markup cũ 3 cột).
#   JS sao chép vẫn là của plugin (không đổi).
CT = '%S .sp26-article .vnx-table-coupon'
G13 = f"""
{CT}{{width:100%;max-width:100%;margin:0;padding:20px 0 12px;border:0;box-shadow:none}}
{CT} .vnx-table-coupon-header{{display:flex;align-items:center;gap:8px;margin:0 0 16px}}
{CT} .vnx-table-coupon-header h3{{margin:0;padding:0;font-size:20px;line-height:28px;font-weight:600}}
{CT} .vnx-table-coupon-header h3>a{{font-size:inherit;line-height:inherit;font-weight:inherit;color:#1f2937;text-decoration:none}}
{CT} .vnx-table-coupon-header i{{font-size:14px;color:#6b7280}}
{CT} .vnx-table-coupon-header:hover :is(h3>a,i){{color:#0071e5}}
{CT} table.vnx-coupon-table{{width:100%;max-width:none;margin:0;padding:0;border:1px solid #e2e8f0;border-collapse:separate;border-spacing:0;border-radius:8px;overflow:hidden;background:#fff;box-shadow:0 1px 3px #1018281a,0 1px 2px #1018280f;table-layout:fixed}}
{CT} .vnx-coupon-table thead{{background:#0071e5}}
{CT} .vnx-coupon-table th{{padding:12px 16px;border:0;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;background:#0071e5;font-size:14px;line-height:24px;font-weight:700;color:#fff;text-align:center}}
{CT} .vnx-coupon-table th:first-child{{width:200px;text-align:left}}
{CT} .vnx-coupon-table th:last-child{{border-right:0}}
{CT} .vnx-group-header td{{padding:12px 16px;border:0;border-bottom:1px solid #e2e8f0;background:#eff6ff;font-size:15px;line-height:24px;font-weight:700;color:#0071e5;text-align:left}}
{CT} .vnx-coupon-row td{{height:64px;padding:8px 16px;border:0;border-right:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;background:#fff;font-size:16px;line-height:24px;font-weight:500;color:#1f2937;text-align:center;vertical-align:middle}}
{CT} .vnx-coupon-row td:first-child{{text-align:left}}
{CT} .vnx-coupon-row td:last-child{{border-right:0}}
{CT} .vnx-coupon-table tbody tr:last-child td{{border-bottom:0}}
{CT} .vnx-cycle-text{{font-size:16px;line-height:24px;font-weight:500;color:#1f2937;text-align:inherit}}
{CT} .vnx-coupon-row td:nth-child(2) .vnx-cycle-text{{display:inline-block;padding:4px 8px;border:1px solid #ffe8ce;border-radius:4px;background:#fff7ed;color:#c2410c}}
{CT} .vnx-coupon-code{{display:flex;flex-direction:row;align-items:center;justify-content:space-between;gap:12px}}
{CT} .vnx-code{{flex:1 1 auto;min-width:0;overflow:hidden;text-overflow:ellipsis;font-size:16px;line-height:24px;font-weight:500;color:#1f2937;text-align:center}}
{CT} .vnx-get-code-btn{{display:flex;align-items:center;justify-content:center;gap:8px;min-width:0;margin:0;padding:8px 12px;border:1px solid #ffe8ce;border-radius:8px;background:#fff7ed;box-shadow:none;font-size:14px;line-height:20px;font-weight:500;color:#c2410c;white-space:nowrap;cursor:pointer;transition:background .2s}}
{CT} .vnx-get-code-btn:is(:hover,:active){{border-color:#fed7aa;background:#ffedd5;color:#c2410c}}
{CT} .vnx-get-code-btn.copied{{border-color:#a7f3d0;background:#ecfdf5;color:#059669;animation:none}}
{CT} .vnx-get-code-btn.mobile-btn{{display:none}}
"""
G13_MOB = f"""
{CT}{{padding:16px 0 8px}}
{CT} .vnx-table-coupon-header{{margin-bottom:12px}}
{CT} .vnx-table-coupon-header h3{{font-size:18px;line-height:26px}}
{CT} .vnx-coupon-table th{{padding:10px 8px;font-size:13px;line-height:20px}}
{CT} .vnx-coupon-table th:first-child{{width:34%}}
{CT} .vnx-group-header td{{padding:10px 12px;font-size:14px;line-height:22px}}
{CT} .vnx-coupon-row td{{height:auto;padding:10px 8px;font-size:14px;line-height:22px}}
{CT} .vnx-cycle-text,{CT} .vnx-code{{font-size:14px;line-height:22px}}
{CT} .vnx-coupon-row td:nth-child(2) .vnx-cycle-text{{padding:2px 6px}}
{CT} .vnx-coupon-code{{flex-direction:row;flex-wrap:nowrap;gap:6px}}
{CT} .vnx-get-code-btn{{display:none}}
{CT} .vnx-get-code-btn.mobile-btn{{display:flex;width:32px;height:32px;padding:0;border-radius:6px}}
"""

# ───────── G14: Inline code (core formatting <code> trong đoạn/list/bảng) → Figma Inline Code 870:29262 (2026-12-15)
#   nền #f5f6fa, viền 1px #e0e3e8, r4, pad 4, Roboto Mono 14/18 #4b5563. Không đụng pre (G12) và code trong blockquote (G11 cụ thể hơn).
G14 = f"""
{A} :is(p,li,td,th,figcaption,dd) code{{display:inline;margin:0;padding:4px;border:1px solid #e0e3e8;border-radius:4px;background:#f5f6fa;font-family:"Roboto Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;line-height:18px;font-weight:400;color:#4b5563;overflow-wrap:anywhere;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
"""

import re


def imp(css):
    """Thêm !important cho mọi khai báo: single_post_v2.css (CSS chung mọi bài, child theme) dùng !important dày đặc;
    rule ở đây có scope #id nên khi cùng !important thì luôn thắng."""
    def blk(m):
        decls = [d.strip() for d in m.group(1).split(';') if d.strip()]
        return '{' + ';'.join(d if d.endswith('!important') else d + '!important' for d in decls) + '}'
    return re.sub(r'\{([^{}]*)\}', blk, css)


CSS = imp(G1 + G2 + G3 + G4 + G5 + G6 + G7 + G8 + G9 + G10 + G10X + G11 + G12 + G13 + G14)
TAB = imp('')
MOB = imp(G1_MOB + G2_MOB + G3_MOB + G4_MOB + G5_MOB + G6_MOB + G7_MOB + G8_MOB + G9_MOB + G10_MOB + G10X_MOB + G11_MOB + G12_MOB + G13_MOB)
