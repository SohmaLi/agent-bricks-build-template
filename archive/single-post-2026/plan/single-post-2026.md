# Plan — SinglePost 2026 (giao diện bài viết Blog mới)

> Chế độ: `figma` · Site đích: stag.vietnix.dev (Bricks 1.12.3, External CSS files) · Ngày lập: 2026-12-14
> Figma file `p1CtXcV3TbVsq2coC3l6ix` — UI `191:5601` (desktop `1470:45971`, tablet `1470:51910`, mobile `1470:50530`) · Components `82:8644` · Tables `393:28758` · Feedback modal `86:37403`
> Nguồn yêu cầu + trả lời của user: `vison.md` §6 + "Chú ý".
> **Trạng thái: CHỜ `Tiếp tục`** — user đã trả lời các điểm cần duyệt (2026-12-14); chưa tạo/sửa gì trên site.

---

## 0. Ràng buộc (khoá theo `vison.md`)

| #  | Ràng buộc                                                                                                                    | Cách thực hiện                                                                                                                                                                                                                                                      |
| -- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| C1 | Dùng cho cùng loại bài như V4                                                                                             | Template content mới, áp cùng điều kiện với "Single Post - V4" (275356) **chỉ khi user tự đổi điều kiện** — trong lúc build chỉ gắn vào 1 bài test (draft)                                                                                   |
| C2 | KHÔNG sửa template có sẵn                                                                                                  | Không ghi vào 275356/275381/275375/365714/365715/480025/407669/mọi GB block cũ. Được **tham chiếu** (template element, đọc JSON làm mẫu)                                                                                                             |
| C3 | Tên template: `SinglePost - 2026 - <tên>`                                                                                  | Áp cho mọi template/popup/GB block mới                                                                                                                                                                                                                              |
| C4 | Link không có → `#`                                                                                                       | Social tác giả, "Xem hồ sơ tác giả" (nếu không có URL author), Theo dõi…                                                                                                                                                                                    |
| C5 | Body Gutenberg: thử GutenBricks; không khả thi → CSS như V4                                                               | §6 — mặc định **CSS scope theo template**; GB block mới chỉ cho thành phần chưa có block                                                                                                                                                              |
| C6 | Feedback modal theo mô hình popup 365714/365715                                                                              | 2 popup mới (§5), giữ nguyên hành vi cũ (kể cả kích sao kk)                                                                                                                                                                                                   |
| C7 | Sao/vote kk Star + bình luận wpDiscuz **vẫn phải có**, chỉ **không thiết kế lại** (user sửa 2026-12-14) | Đặt lại y như V4: shortcode `[esi kkstarratings cache="private" ttl="3"]` (giao diện mặc định plugin) ở vị trí sao trong Figma; `post-comments` (source wordpress, như V4 zgkuln) ở cuối `body`. Không CSS lại 2 khối này ngoài căn vị trí |
| C8 | Reviewer badge gắn cứng                                                                                                      | Text tĩnh "Đã kiểm duyệt nội dung" + icon badge-info (không dynamic)                                                                                                                                                                                            |
| C9 | Demo `blog-vps-2026.kieutrantt08.chatgpt.site` dùng tham khảo hiệu ứng                                                   | Xem ở bước P0 (§9), ghi hiệu ứng vào delta log; không copy code                                                                                                                                                                                                |

**Ngoài phạm vi**: header/footer site, menu (không có `[MENU DETECTED]` — breadcrumb là shortcode Rank Math, không phải menu).

---

## 1. Danh sách template sẽ tạo

| Key                | Tên                                             | Loại             | Vai trò                                                                                         | Figma node                                                                            |
| ------------------ | ------------------------------------------------ | ----------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------- |
| `shell`          | SinglePost - 2026 - Single Post                  | content           | Khung trang: progress bar + header + lưới 2 cột + related + BTT                               | `1470:45971`                                                                        |
| `header`         | SinglePost - 2026 - Header                       | section           | Breadcrumb, H1, metadata, chia sẻ, divider                                                      | `1470:45975` (tablet `1470:51912`, mobile `1470:50574`)                         |
| `body`           | SinglePost - 2026 - Nội dung                    | section           | `post-content` + Evaluate + Author                                                             | `1470:46017`, `1470:46303`, `1470:46304`                                        |
| `sidebar`        | SinglePost - 2026 - Sidebar                      | section           | TOC (desktop: cột phải sticky; ≤991: hộp "NỘI DUNG" sticky thu gọn) + card bài tiếp theo | `1470:46307`, `1470:71032`, `1470:71046`, `1470:46347`, mobile `1470:50614` |
| `related`        | SinglePost - 2026 - Bài viết liên quan        | section           | 3 card query loop                                                                                | `1470:46348`                                                                        |
| `popup-rate`     | SinglePost - 2026 - Popup Đánh giá            | popup             | Form đánh giá (model 365714)                                                                  | `86:37704`                                                                          |
| `popup-thanks`   | SinglePost - 2026 - Popup Cảm ơn               | popup             | Cảm ơn (model 365715)                                                                          | `96:2463`                                                                           |
| `gb-*` (tuỳ P0) | SinglePost - 2026 - Sapo / Process Overview / … | gutenbricks_block | Chỉ cho thành phần **chưa có block** (§6)                                            | `86:14842`, `1489:45784`…                                                        |

Template **tham chiếu (không sửa)**: BTT 273122 (nếu thiết kế vẫn giữ nút về đầu trang — xác nhận ở P0 với demo).

Bài test: 1 post **draft** copy nội dung từ 1 bài thật có nhiều loại block (gợi ý: chọn bài có đủ `nvx/blockquote-block`, `vnx/featured-snippet`, `nvx/compare-block`, `table`, `rank-math/faq-block`, `loos-hcb/code-block`, Box trích dẫn 2026, Key Points 2025) — chọn bằng `scratch/sp2026/scan_markup.py` ở P0. Template `shell` gắn điều kiện **chỉ bài test** (`postId`) trong lúc build.

`template_mapping.json` (tạo ở bước P1): `{"header":{"template_id":N}, "body":…, "sidebar":…, "related":…, "popup-rate":…, "popup-thanks":…, "shell":…, "page":{"page_id":<post test>}}`

---

## 2. Token chung (Figma variables `get_variable_defs` 1470:45971)

**Font**: Inter (site có `Inter_18pt` hẹp hơn Figma ~1% — memory `vietnix-inter-font-vs-figma`: xuống dòng có thể lệch, pixel diff trần ~94%, đo DOM thay vì chỉ nhìn diff).

| Màu                                | Hex                                                                                       | Dùng cho                                 |
| ----------------------------------- | ----------------------------------------------------------------------------------------- | ----------------------------------------- |
| text default                        | `#1f2937`                                                                               | H1/H2, body, tiêu đề card              |
| text secondary                      | `#6b7280` / `#4b5563`                                                                 | meta, breadcrumb / bio, nhãn emotion     |
| text tertiary                       | `#9ca3af`                                                                               | placeholder textarea                      |
| brand text                          | `#0071e5`                                                                               | link, TOC active, "Đọc tiếp", tag      |
| brand                               | `#007cfc`                                                                               | button, viền emotion chọn, pill         |
| positive                            | `#16a34a`                                                                               | "Đã kiểm duyệt nội dung"             |
| bg brand tertiary / secondary       | `#eff6ff` / `#dbeafe`                                                                 | Sapo, Evaluate, TOC active / tag          |
| key points header                   | `#eaf3ff`                                                                               | header Key points                         |
| border brand tertiary / secondary   | `#bfdbfe` / `#93c5fd`                                                                 | Key points, tag / author card             |
| border default / tertiary / neutral | `#e2e8f0` / `#f1f5f9` / `#e5e7eb`                                                   | TOC rail+header / textarea / share item   |
| bg neutral secondary / tertiary     | `#f9fafb` / `#f3f4f6`                                                                 | mobile TOC, rating mobile / nút "Đóng" |
| modal                               | `#101219` title, `#4d5874` sub, `#e0e3eb` divider/border, `#dcfce7` icon cảm ơn | popup                                     |

Radius 4/8/12/16/pill 999 · Shadow lg `0 4px 6px -2px #0A0D1208, 0 12px 16px -4px #0A0D1214` · Card next `0 4px 16px -4px #00000014` · Modal `0 0 12px #424a620a, 0 12px 20px #424a6217`.

> Chỉ dùng CSS variable **đã có trên site**; còn lại ghi hex. Lặp lại → Global Class tiền tố `sp26-` (BEM: `sp26-meta__item`, `sp26-toc__link--active`…).

---

## 3. Token theo breakpoint

Breakpoint Bricks: desktop >991 · `tablet_portrait` ≤991 · `mobile_landscape` ≤767 · `mobile_portrait` ≤478. Figma: desktop 1920 (wrapper 1200, main 1152), tablet 768 (content 720, lề 24), mobile 375 (content 343, lề 16).

| Token          | Desktop (1470:45971)                                                                                                                                                                                                                                                                                                                      | Tablet ≤991 (1470:51910)                                                                                                        | Mobile ≤478 (1470:50530)                                               |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Wrapper / lề  | 1152 (trong 1200)                                                                                                                                                                                                                                                                                                                         | 720, lề 24                                                                                                                      | 343, lề 16                                                             |
| Layout         | body 852 + sidebar 300 (TOC 260, cột sidebar pad-left 40)                                                                                                                                                                                                                                                                                | 1 cột; TOC thành hộp "NỘI DUNG" sticky                                                                                       | 1 cột; như tablet                                                     |
| Header pt      | 32                                                                                                                                                                                                                                                                                                                                        | 28 (breadcrumb y=28)                                                                                                             | 24                                                                      |
| Breadcrumb     | Medium 14/20 `#6b7280`, gap 8, chevron 16                                                                                                                                                                                                                                                                                               | như desktop                                                                                                                     | Medium 13/20, gap 4                                                     |
| H1             | 36/48 Bold −0.29, w 872, pt 24 pb 16                                                                                                                                                                                                                                                                                                     | ~36/42 (3 dòng/126px — **đo lại ở DO** node 1470:51915)                                                               | 24/34 Semibold −0.29, pt 20 pb 12                                      |
| Meta hàng 1   | avatar 24, tên Semibold 15/22, chấm 5.37, "Đã kiểm duyệt" 14/21 `#16a34a` + icon 16; gap 8                                                                                                                                                                                                                                        | như desktop (cụm trái 464)                                                                                                    | tên Semibold 14/20; gap 8                                              |
| Meta hàng 2   | 14/21 `#6b7280`, gap 12, vạch 12px; phải: "Chia sẻ" + icon 82×24                                                                                                                                                                                                                                                                    | 4 mục 13–14px + icon share 16 cuối hàng                                                                                      | icon 16 (calendar/refresh/timer/eye) + 13/18, wrap, gap 8               |
| Rating box     | bên phải hàng 1: shortcode kk star (giao diện mặc định — C7)                                                                                                                                                                                                                                                                      | bên phải hàng 1 (Figma 470,2 w250)                                                                                            | hộp `#f9fafb` r8 pad 8/12 chứa kk star + icon share 16 (1470:50601) |
| Divider        | cao 48, line 1px                                                                                                                                                                                                                                                                                                                          | 44                                                                                                                               | 40                                                                      |
| TOC            | header "NỘI DUNG" Semibold 18/28, pb 12, border-b `#e2e8f0`; item 14/20, rail 2px `#e2e8f0`, pad 6/8/6/12, gap 4; L2 pad-left 28; active bg `#eff6ff` + rail/chữ `#0071e5` Medium; hover chữ `#0071e5`                                                                                                                       | hộp `#f9fafb`, border `#f1f5f9`, r8, pad 12; icon list 20 + "NỘI DUNG" Bold 13 `#4b5563` + chevron 16; sticky top, pb 12 | như tablet                                                             |
| Sapo           | `#eff6ff`, r8, pad 20/24/20/20, gap 20, vạch dọc trái, 18/30 justify; pt 12                                                                                                                                                                                                                                                          | như desktop                                                                                                                     | pad 16/20/16/16, gap 16, 16/26; pt 8                                    |
| Key points     | border `#bfdbfe` r8; header `#eaf3ff` pad 12/20, icon 24 + Semibold 20/26; body pad 20/20/16, bullet `#0071e5`, 18/30 (đậm phần đầu); "Xem thêm" Medium 16/24 `#0071e5` + chevron 16; pt 20                                                                                                                                 | như desktop                                                                                                                     | header pad 8/16 (h40), body pad 16; chữ **đo lại**             |
| H2             | Bold 32/38 −0.064, pt 40                                                                                                                                                                                                                                                                                                                 | như desktop (70px khối)                                                                                                        | Bold 24/30 −0.048, pt 28                                               |
| Paragraph      | 18/30 justify, pt 16; link `#0071e5` underline                                                                                                                                                                                                                                                                                          | như desktop                                                                                                                     | 16/26 (suy từ Sapo mobile — **đo lại** 1470:50626)            |
| Evaluate       | box `#eff6ff` pad 20 r8 gap 20; title Semibold 16/24 center; 5 nút flex-1 gap 12 trắng r8 pad 8/16, emoji 24 + 14/21 `#4b5563`; chọn: viền 1.5 `#007cfc` + check 16 góc phải; pt 44 pb 8                                                                                                                                      | như desktop                                                                                                                     | **đo ở DO** (5 nút có thể xuống 2 hàng/scroll)             |
| Author         | viền `#93c5fd` r12 pad 20/24; avatar 58; tên Semibold 20/26; role Medium 14/20 `#6b7280`; social 24 gap 12; bio 16/24 `#4b5563` justify pt 16; link Medium 14/20 `#0071e5` underline; pt 24 pb 12                                                                                                                               | như desktop                                                                                                                     | **đo ở DO**                                                     |
| Related        | H2 Semibold 32/38; divider 48; 3 cột gap 32; ảnh h200 r8; meta Bold 14/21 `#727272` + chấm 5; title Semibold 18/24 −0.14, pt 6; py 48                                                                                                                                                                                               | 2 cột (đo ở DO)                                                                                                               | 1 cột / slider (đo ở DO)                                             |
| Next-post card | trắng, viền 1px `#00000008`, r12, pad 16, gap 12, shadow card; pill gradient `#007cfc1f→#48cdff1f` pad 4/12 + chấm 8 + 12px `#007cfc`; nút đóng 20 `#e8e8e8`; ảnh h124 r8; tag `#dbeafe`/`#bfdbfe` pad 4/12 Semibold 13/18 `#0071e5`; title Semibold 16/24; meta 15 `#4b5563`; "Đọc tiếp →" 15/22 `#0071e5` | ẩn trong sidebar; vị trí khác → **xem ở P0**                                                                         | như tablet                                                             |

---

## 4. Cấu trúc element

### 4.1 `shell` (content) — node `1470:45971`

```
section.sp26-progress            post-reading-progress-bar (contentSelector: .sp26-article) — style Figma 1514:50594
section.sp26-page
  container.sp26-page__wrap      (_width 100%, max 1200/1152)
    template → header
    block.sp26-layout            (desktop: grid 852px 300px; ≤991: 1 cột)
      template → sidebar         (desktop: order 2, sticky; ≤991: order 0, trên body)
      template → body            (order 1)
template → related
template → BTT 273122 (tham chiếu, không sửa — xác nhận ở P0)
```

JS nằm trong widget `code` của từng template mới, có label rõ công dụng (§7).

### 4.2 `header` — `1470:45975`

```
section > container
  shortcode.sp26-breadcrumb      [rank_math_breadcrumb] (V4 xgyrcd dùng shortcode — copy cách gọi)
  heading h1.sp26-title          {post_title}           ← H1 duy nhất của trang
  block.sp26-meta
    block.sp26-meta__row
      block.sp26-meta__author    image {author_avatar} 24 tròn (bọc div) + text-basic {author_name}
      div.sp26-meta__dot
      block.sp26-meta__reviewed  text "Đã kiểm duyệt nội dung" + icon/svg badge-info  (gắn cứng — C8)
      block.sp26-meta__rating    shortcode [esi kkstarratings cache="private" ttl="3"]  (giữ như V4 — C7; ≤478 chuyển thành hộp riêng)
    block.sp26-meta__row
      block.sp26-meta__list      [icon] {post_date} | [icon] {post_modified} | [icon] [vnx_reading_time rule="220"]phút đọc[/vnx_reading_time] | [icon] [post-views] Lượt xem
      block.sp26-share           "Chia sẻ" + post-sharing (fb/X/linkedin/copy — Figma 82×24)
  div.sp26-divider
```

Desktop: "Ngày đăng:"/"Cập nhật:" dạng chữ; mobile: icon calendar/refresh/timer/eye (1470:50585) — dựng cả icon+label, ẩn label/hiện icon bằng breakpoint.

### 4.3 `sidebar` — `1470:46307`

```
section > container.sp26-aside (sticky top = cao nav + 24)
  block.sp26-toc
    block.sp26-toc__head        icon list (≤991) + heading "NỘI DUNG" + chevron (≤991, toggle)
    post-toc.sp26-toc__list     (Bricks post-toc, contentSelector .sp26-article, headings h2,h3)
  block.sp26-next  (query loop 1 bài)          ← 1470:46347
    block.sp26-next__top        pill "Đọc bài viết tiếp theo" + button đóng (customTag button)
    div > image {featured_image} h124
    text tag {post_terms_category}, heading {post_title:link}, meta {post_date} • reading time, link "Đọc tiếp →"
```

Query "bài tiếp theo": posts_per_page 1, cùng category (`tax_query_advanced` như 275375), `exclude_current_post`, orderby date desc. (Bricks 1.12.3 không có tag `{next_post}` đã verify → không dùng.) Card ẩn ở ≤991 trừ khi P0 thấy demo/Figma mobile có.

### 4.4 `body` — `1470:46017`

```
section > container
  block.sp26-article
    post-content                 (nội dung Gutenberg — CSS §6)
  block.sp26-eval  (1470:46303)
    heading p "Đánh giá mức độ hữu ích của bài viết"
    block.sp26-eval__list  5 × block.sp26-eval__item (customTag button, data-star 1–5, class vnx_rating_item)
        div > image emoji 24 + text nhãn (Thất vọng / Chưa hữu ích / Bình thường / Hữu ích / Rất hữu ích) + icon check (ẩn, hiện khi .is-active)
  block.sp26-author (1470:46304)
    block.top: div>image {author_avatar} 58 + heading {author_name} + role = `{author_meta:vnx_user_position}` + " tại " + "Vietnix" (link {site_url}) — y như V4 kezuez + social-icons (link → URL thật nếu có, không thì "#")
    text {author_bio}  · link "Xem hồ sơ tác giả" → {author_url} (không có → "#")
  block.sp26-comments
    post-comments  (copy settings V4 zgkuln: title/avatar/formTitle/label, submitButtonStyle primary, source wordpress — wpDiscuz render; **không thiết kế mới**)
```

Khối "Rating image" kiểu cũ của V4 được thay bằng Evaluate mới (`sp26-eval`).
Click 1 emotion → mở popup Đánh giá với lựa chọn đó được chọn sẵn (giống 365714).

### 4.5 `related` — `1470:46348`

```
section > container
  heading h2 "Bài viết liên quan"
  div.sp26-divider
  block.sp26-related__list (grid 3 cột gap 32)
    block.sp26-rcard (query loop: 3 bài, cùng category, exclude current — như 275375 nhưng 3 thay 4)
      div > image {featured_image} h200 r8 cover
      text meta {post_date} • [vnx_reading_time]
      heading h3 {post_title:link}  (2 dòng, ellipsis)
```

---

## 5. Popup đánh giá — theo mô hình 365714/365715 (C6)

### 5.1 `popup-rate` — `86:37704` (600×487)

```
block.sp26-modal (r16, shadow modal)
  block.sp26-modal__head (gradient #f9f9fb→#fff, pt28 pb24 gap16): heading "Đánh giá mức độ hữu ích của bài viết" Medium 20/28 −0.1 #101219 px24 · divider #e0e3eb · nút đóng 40 (top/right 10)
  block.sp26-modal__body (px24 py4 gap24)
    block.vnx_rating_popup > 5 × vnx_rating_item (108 rộng, pad 12, gap 8, viền phải #f1f5f9; khung ngoài viền #e0e3eb r8; chọn: bg #f9fafb + viền 1.5 #007cfc + check)
    form  (giữ đúng 365714)
      fields: textarea name vnx_rating_cmt (maxLength 150, placeholder "Hãy chia sẻ lý do bạn chọn đánh giá trên!") · hidden vnx_rating_post
              + hidden mới: post id, post URL (để submission biết bài nào)  ← đề xuất
      actions ["custom","save-submission"], submissionFormName "Rating Comment Post 2026"
      submit "Gửi đánh giá" (#007cfc, pad 8/24, r8, Medium 16/24 #fcfcfc, căn giữa) · bộ đếm "0/150" 12px #6b7280
      _interactions: formSuccess → hide popup-rate, show popup-thanks (ID mới)
```

### 5.2 `popup-thanks` — `96:2463` (550×248)

Icon tròn 56 `#dcfce7` + check 32 · "Cảm ơn bạn đã đánh giá bài viết!" Medium 20/28 −0.1 `#101219` · phụ 16/24 −0.14 `#4d5874` · nút "Đóng" full width `#f3f4f6` pad 8/20 r10 Medium 18/28 `#374151`. Card pad 24, gap 24, r16.

### 5.3 JS (thay code#bfff2b — widget code trong popup-rate)

Port logic code#bfff2b: đồng bộ chọn giữa `.sp26-eval .vnx_rating_item` và `.vnx_rating_popup .vnx_rating_item`, set hidden input, đếm ký tự, **giữ** kích `.kksr-star[data-star=N]` khi gửi (vote vẫn tồn tại — C7). Tự toggle `hide` + `body.no-scroll` (§33). Đặt trong widget code của popup (§7).

**Điều kiện 2 popup**: bridge chỉ ghi `_bricks_page_settings`, không ghi `_bricks_template_settings` (conditions) — `bricks_rules.md` §33. Agent dựng xong template sẽ **ghi chú lại** (ID + điều kiện cần đặt) cho user tự set trong Bricks UI.

---

## 6. Thân bài Gutenberg — chiến lược CSS (C5)

Mọi rule scope `.sp26-article` (chỉ ảnh hưởng template mới — không đụng V4). Số liệu từ scan 150 bài:

| Block (số bài dùng)                                | Figma                                                                                                   | Cách làm                                                                                                                      |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| core paragraph/heading/list/image (150)               | H2 `1470:46020`, Paragraph `1470:46021`, img `1470:46022`, List `1470:46042`, H5 `1470:46031` | CSS typography §3; ảnh r8; list bullet `#0071e5`                                                                            |
| `default/gutenb-single-post-2025-key-points` (113)  | Key points `1489:45403`                                                                               | CSS đè scope (block cũ giữ nguyên); "Xem thêm" thu gọn — nếu block chưa có nút → JS thêm                          |
| `default/gutenb-singlepost-2026-box-trich-dan` (91) | VNX Blockquote `1470:46024`                                                                           | CSS đè scope (`#brxe-ROOT` của GB — §34, đo selector thật ở DO)                                                       |
| `nvx/blockquote-block` (134) — ACF, render PHP     | Blockquote / Expert Tips / Tip / Example `82:8719`, `82:8758`, `82:8738`, `184:12016`           | CSS theo `block_type`/subtype — **P0 liệt kê subtype thật** rồi map                                                |
| `vnx/featured-snippet` (101)                        | Feature Snippet `1489:45837`                                                                          | CSS                                                                                                                             |
| `nvx/compare-block` (41)                            | comparison `1470:46047` (pros/cons card)                                                              | CSS                                                                                                                             |
| `vnx/note-block` (4)                                | Note `1470:46163`                                                                                     | CSS                                                                                                                             |
| `table` core (82)                                   | Tables `393:28758` (5 kiểu: 393:28868, 881:31058, 881:30499–30504)                                  | §6.1                                                                                                                           |
| `rank-math/faq-block` (116)                         | FAQ `1470:46265`                                                                                      | CSS (accordion nếu Figma có → JS nhỏ)                                                                                       |
| `loos-hcb/code-block` (14)                          | code `841:35776`, inline `870:29262`                                                                | CSS đè theme Prism của plugin (giữ highlight)                                                                               |
| `nvx/block-table-coupon` (3)                        | Coupon `841:36320`                                                                                    | CSS (ưu tiên thấp)                                                                                                           |
| embed YouTube (4)                                     | video `1470:46258`                                                                                    | CSS r8, aspect 16/9                                                                                                             |
| Sapo — **chưa có block**                     | `1470:46018`                                                                                          | **GB block mới** "SinglePost - 2026 - Sapo" (rich text)                                                                  |
| Process Overview — chưa có block                   | `1489:45784`                                                                                          | GB block mới nếu P0 xác nhận khả thi; không → để biên tập viên dùng list + CSS class                               |
| Most popular / Tag                                    | `1470:46267`, `1470:46268`                                                                          | Tag = `post-taxonomy` trong `body` (sau article); Most popular → hỏi lại ở P0 (có thể là query loop bài xem nhiều) |

GB block mới: tạo qua form wp-admin (`post-new.php?post_type=bricks_template`, type `gutenbricks_block`) rồi `set_template_content`; CSS `#brxe-ROOT #brxe-EL` (§34). Không cần JS.

### 6.1 Bảng nhiều loại

- CSS chung: header `#f9fafb`/viền `#e2e8f0`, r8, scroll ngang ở ≤767 (`overflow-x:auto` trên wrapper `figure.wp-block-table`).
- Kiểu tự nhận bằng `:has()` theo số cột (2 cột = key/value, ≥4 cột = so sánh) + class ghi đè cho biên tập viên: `vnx-table--compare`, `vnx-table--scroll`, `vnx-table--card` (thêm qua "Additional CSS class" của block table).
- `vnx-table--card` (mobile hàng→thẻ): JS copy chữ header vào `data-label` từng ô.

---

## 7. JS — widget `code` trong template mới (user đã duyệt 2026-12-14)

Theo yêu cầu user: dùng **element `code`** (như V4), mỗi widget có `label` ghi rõ công dụng (vd. `JS – TOC: cuộn mượt + offset nav + highlight`), đầu code có comment mô tả. Không đặt trong template cũ.

**Signature — ĐÃ CHỐT 2026-12-14 (verify source `elements/code.php` 1.12.3)**: chỉ field `code` (PHP/HTML, `executeCode`) và `query.queryEditor` bị kiểm signature. Field **`javascriptCode`** (tab JavaScript của element code) render **không cần signature** — V4 cũng chạy JS kiểu này (uvvwft, sxudpr, hdouim). → J1–J7 đặt trong `javascriptCode`, **không ký**. Nếu sau này cần PHP thì ký từng element qua `bricks_generate_code_signature` (đã verify chạy được, `scratch/sp2026/bx.py`); **không** dùng "Regenerate code signatures" toàn site.
`javascriptCode` tự bọc `<script>` trừ khi code đã có thẻ script → tự viết `<script data-no-optimize="1" data-no-defer="1" data-cfasync="false">` để LiteSpeed không defer.

| #  | Widget (label)                                                                                       | Đặt ở   | Chức năng                                        |
| -- | ---------------------------------------------------------------------------------------------------- | ---------- | -------------------------------------------------- |
| J1 | `JS – TOC: cuộn mượt + offset nav + highlight + thu/mở mobile`                                | sidebar    | thay code V4 sjglwk; nav sticky không che heading |
| J2 | (không cần JS)                                                                                     | shell      | progress bar = element Bricks, chỉ CSS            |
| J3 | `JS – Đánh giá bài: đồng bộ lựa chọn, đếm ký tự, kích sao kk`                       | popup-rate | port code#bfff2b (§5.3)                           |
| J4 | ~~`JS – Bảng: gán data-label`~~ **không cần** (P5: bảng mobile làm bằng CSS thuần) | body       | §6.1                                              |
| J5 | `JS – Card bài tiếp theo: nút đóng (nhớ sessionStorage)`                                    | sidebar    |                                                    |
| J6 | `JS – Key points: Xem thêm/Thu gọn` (nếu block 2025 chưa có)                                 | body       | P0 kiểm                                           |
| J7 | `JS – Chia sẻ: mở/đóng menu chia sẻ (≤991)`                                                 | header     | Figma share-dropdown 924:35198                     |
| J8 | `JS – Tác giả: link mạng xã hội trống → "#"`                                               | body       | (thêm ở P4)                                      |
| J9 | `JS – Khối code: nút Copy`                                                                      | body       | Figma highlight-code-block 841:35776 (thêm ở P5) |

`<script>` có `data-no-optimize="1" data-no-defer="1"` (LiteSpeed — §26a). Ưu tiên vanilla JS; jQuery chỉ khi cần tương thích code cũ.

---

## 8. Asset

Icon (chevron, list-checks, calendar, refresh, timer, eye, share, badge-info, check-circle, X, social) + emoji 5 mức + ảnh minh hoạ: lấy từ Figma cache `localhost:3845`. **Stag chặn ảnh `localhost:3845` trên https** (memory `stag-build-quirks`) → chạy `rehost_assets.py --apply` **ngay sau G1 đầu tiên** của mỗi section, không đợi cuối. Emoji: thử dùng lại ảnh 365972–365976 nếu khớp Figma; không khớp → rehost ảnh Figma.

---

## 9. Thứ tự thực hiện (DO)

| Bước | Việc                                                                                                                                                                                                                                                                                 | Gate                                                                 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| P0     | Khảo sát: mở demo (hiệu ứng TOC/progress/card/related), liệt kê subtype `nvx/blockquote-block`, chọn bài mẫu, kiểm Key points 2025 có "Xem thêm" không, đọc kỹ Figma tablet/mobile còn thiếu (đánh dấu "đo lại" ở §3), Tables `393:28758`, Most popular | ghi delta log                                                        |
| P1     | Tạo post test (draft) + 6 template rỗng (+ GB nếu chốt) → `template_mapping.json`                                                                                                                                                                                              | —                                                                   |
| P2     | `header`                                                                                                                                                                                                                                                                            | G1 → upload sync_css → G2 → G2.5 → G3 → G4                      |
| P3     | `sidebar` (TOC + next card)                                                                                                                                                                                                                                                         | như trên                                                           |
| P4     | `body` — Evaluate + Author                                                                                                                                                                                                                                                         | như trên                                                           |
| P5     | `body` — CSS thân bài §6 (theo nhóm: chữ/ảnh → key points/blockquote/snippet → compare/note/FAQ/code → bảng)                                                                                                                                                             | G3 trên bài test + G4 từng component với node Figma tương ứng |
| P6     | `related`                                                                                                                                                                                                                                                                           | như trên                                                           |
| P7     | `popup-rate` + `popup-thanks` + JS J3 (ký signature) + ghi chú điều kiện popup cho user                                                                                                                                                                                      | G1/G2; G3 bằng Playwright mở popup (`settle()` sau click)        |
| P8     | `shell` ghép + kiểm mọi widget code đã ký & chạy                                                                                                                                                                                                                             | G3 full page 1440/768/390                                            |
| P9     | `validate_mobile_overflow.py --page-id <post test> --viewport 390` + `validate_line_clamp.py` + rehost kiểm cuối                                                                                                                                                                | HARD GATE trước DONE                                               |

G4: rubric ≥98% + `capture_zoom_evidence.py` + `validate_g4_preflight.py` (+ `diff_screenshots.py`, nhớ trần ~94% do font). Diff bắt buộc desktop (Phase 3) và mobile (Phase 4) mỗi section.

---

## 10. Checklist nghiệm thu (theo Figma checklist `800:26577` + ghi chú designer `1556:50961`)

- [ ] Vùng nội dung 852 (từ 704), layout 2 cột, TOC bên phải cùng card bài tiếp theo
- [ ] Progress bar đọc bài
- [ ] Click TOC: heading không bị nav che, cuộn mượt; mục đang đọc được highlight
- [ ] Cụm tác giả/kiểm duyệt gọn; sao kk + bình luận wpDiscuz **vẫn có** (giao diện cũ)
- [ ] Widget code đã ký hợp lệ (không hiện "Invalid signature/No signature"), label ghi rõ công dụng
- [ ] Bảng nhiều kiểu hiển thị đúng desktop + mobile
- [ ] Popup đánh giá: chọn mức → nhập lý do → gửi → popup cảm ơn; submission lưu trong Bricks Form Submissions
- [ ] 1 H1/trang; link thiếu = `#`
- [ ] Không template cũ nào bị đổi (so `modified` của 275356/275381/275375/365714/365715/480025/407669 trước–sau)
- [ ] Mobile 390 không tràn ngang

---

## 11. User cần tự làm (trong UI)

1. Điều kiện hiển thị 2 popup (Bricks → template popup → Conditions) — agent ghi chú ID + điều kiện khi xong P7.
2. Khi nghiệm thu xong: đổi điều kiện shell từ "bài test" sang nhóm bài như V4 (đồng thời gỡ/hạ ưu tiên V4) — **quyết định của user**, ngoài phạm vi build.
3. Purge LiteSpeed sau mỗi đợt upload cần xem trên trang không đăng nhập (agent không tự purge); cache trình duyệt `max-age=86400` → hard reload.

---

## 12. Rủi ro / câu hỏi mở (xử lý ở P0, ghi delta log)

- Hai element `post-toc` trên 1 trang có thể xung đột → dùng **1** TOC, đổi vị trí bằng `order` theo breakpoint.
- CSS đè GB block cũ phụ thuộc ID element bên trong block (`#brxe-…`) — nếu block cũ bị sửa ID sau này, CSS gãy → dùng class nếu block có.
- `nvx/*` render PHP: chỉ đổi được bằng CSS; khác biệt cấu trúc lớn so với Figma (vd. icon/nhãn) có thể không đạt 98% → ghi rõ "giới hạn markup" trong báo cáo G4 thay vì sửa plugin.
- Endpoint ký code có thể bị khoá (`BRICKS_LOCK_CODE_SIGNATURES`) → fallback: user mở builder lưu lại widget.

## Delta log

- 2026-12-14: lập plan.
- 2026-12-14 (user): sao kk + bình luận **giữ lại** như V4, không thiết kế mới; JS dùng **widget code** trong template mới có ghi chú công dụng (ký signature qua `bricks_generate_code_signature`); role tác giả = `{author_meta:vnx_user_position}` như V4; điều kiện popup: agent ghi chú, user tự set; Figma MCP đã kết nối.
- 2026-12-14 (P0): bài mẫu = **133933** (hosting-tot-nhat — 11 loại block: key points GB, box trích dẫn 480025, embed, image, list, nvx/blockquote urls, compare, FAQ rank-math, table stripes, featured snippet, note). Subtype `nvx/blockquote basic` (example/quote/warning/info/error) không có trong 133933 → test CSS bằng bài khác: example `/hosting-vps-vietnix-chiu-duoc-bao-nhieu-nguoi-truy-cap-cung-luc/`, quote `/so-sanh-vps-va-vietnix-enterprise-cloud/`, warning/info `/tim-hieu-hai-dong-cpu-intel-va-amd/`, error `/fido2-la-gi/`. Key points GB (`.gbrx-cdlsdz`) **không có** nút "Xem thêm" → cần J6. Post-content V4 bọc bởi plugin Fixed TOC (`#ftwp-container-outer > #ftwp-postcontent`, heading `.ftwp-heading`). Markup snapshot: `scratch/sp2026/p0/`.
- 2026-12-14 (P1): post test **494681** (draft, copy 133933). Template: shell 494682 · header 494683 · body 494684 · sidebar 494685 · related 494686 · popup-rate 494687 · popup-thanks 494688. Hash template được bảo vệ: `scratch/sp2026/protect_before.json`.
- 2026-12-14 (P1, đã verify): **agent set được điều kiện template** qua builder AJAX `bricks_save_post` chỉ gửi `templateSettings` (không đụng content) — đã set shell + 2 popup = `ids [494681]` (bài test), tất cả `templatePreviewPostId 494681`. → §11 mục 1 do agent làm; khi go-live user/agent đổi sang phạm vi V4. **Ký code** qua `bricks_generate_code_signature` chạy được (helper `scratch/sp2026/bx.py`). Cần kiểm: bridge `security_check_elements_before_save` có giữ signature khi upload không.
- 2026-12-14 (P1→P2, đã verify): **JS dùng field `javascriptCode` của element code — không cần signature** (`elements/code.php` 1.12.3 chỉ kiểm `code`/`queryEditor`); upload qua bridge giữ nguyên `javascriptCode`. §7 đã sửa. Câu hỏi "bridge có giữ signature" không còn cần.
- 2026-12-14 (shell 494682): upload OK (18 element). Bài test 494681 render shell mới thay V4. ~~**Lỗi có sẵn của V4 (không sửa)**~~ → **ĐÍNH CHÍNH ở P4: không phải lỗi V4** — chữ ký queryEditor được tạo trên site khác (salt khác), stag báo Invalid signature nên loop rơi về query mặc định. Sửa ở P8 bằng cách ký lại trong shell (`sign_codes.py`). Loop `.vnx_list_category` (tracking GTM, queryEditor đã ký) liệt kê **mọi** category thay vì category của bài — copy nguyên trạng, cùng hành vi trên bài V4 133933 → báo user.
- 2026-12-14 (P2 header 494683): G1/G2/G2.5/G4-preflight PASS; DOM khớp token 3 bp (desktop bc y32, H1 pt24/pb16 36/48, meta 68 = pt12+24+8+24, divider 48; tablet H1 32/42 pt22/pb14, meta pt10 gap14, divider 44; mobile H1 24/34, meta 3 hàng + hộp rating `#f9fafb`, divider 40); scrollWidth = viewport. Icon Figma đã rehost (media 494689–494697, map `scratch/sp2026/rehost-map.json`, build script tự thay). Thêm: tooltip "Đã kiểm duyệt" (Figma 162:8742, hover/focus, CSS) + menu chia sẻ ≤991 (Figma 924:35198, J7 `javascriptCode`). **Lệch chấp nhận (do plugin/cài đặt chung, không sửa)**: legend kk = "4.9/5 - (187 bình chọn)" 1 kiểu chữ (Figma tách "4.0/5.0" đậm + "128 bình chọn"); sao kk dùng icon mặc định plugin; breadcrumb mục đầu "Trang chủ" (Figma "Blog") theo cài đặt Rank Math. **Bẫy môi trường**: kk Star không render ở `?p=<draft>&preview=true` (render bình thường ở template preview / bài đã publish) → G3/G4 header chụp qua template preview. Bẫy CSS: Bricks `[class*=brxe-]{max-width:100%}` bóp dropdown absolute → cần `max-width:none`; `.brxe-post-sharing a{border-radius:50%}` mặc định.
- 2026-12-14 (P3 sidebar 494685 + body tối thiểu 494684): G1/G2/G2.5/G4-preflight PASS (zoom `scratch/g3/zoom-sidebar`, 5/5 mỗi bp). Đo trên bài test 494681: TOC tocbot lấy 38 mục từ `.sp26-article` (h2,h3), highlight theo cuộn đúng, bấm mục → heading cách đỉnh 150 ở mọi bp; desktop TOC dính top 149 (= header site 121 + thanh tiến trình 4 + 24), cao tối đa 100vh−173, danh sách cuộn trong; card "Đọc bài viết tiếp theo" render qua query loop (cùng chuyên mục, bỏ bài hiện tại): ảnh, tag `{post_terms_category:plain}`, `{post_date}` + `[vnx_reading_time]` chạy được trong loop. ≤991: hộp 44 (pad 11 + viền 1) dính top 69, bấm "NỘI DUNG" mở danh sách tối đa min(60vh,480), chọn mục/bấm ngoài/Esc đóng; card ẩn. scrollWidth = viewport (1440/768/375). **Sửa shell**: header site thật cao **121 (desktop) / 65 (≤991)**, không phải 60 → thanh tiến trình top 121/65, aside ≤991 top 69 (trước đó bị header che). headingsOffset cố định 150 cho mọi bp → bỏ phần JS đổi offset (J1 chỉ còn thu/mở). **Lệch nhỏ chấp nhận**: mục L2 đang active chỉ đổi màu chữ + rail xanh, không nền (Figma chỉ mẫu L1 active); chevron hiện ở mọi mục có con (Figma mẫu chỉ 1 mục có con). **Việc cho P8**: thanh hỗ trợ (hotline/ticket/live chat) đầu footer site đè ~40px lên cuối trang → card bị che "Đọc tiếp →" khi aside chạm đáy; kiểm lại sau khi có section related, nếu còn thì thêm padding-bottom cho shell.
- 2026-12-14 (P4 body 494684, 73 element): G1/G2/G2.5/G4-preflight PASS (zoom `scratch/g3/zoom-body`, 5/5 mỗi bp; 3 cảnh báo nowrap là cảnh báo sai — `white-space:nowrap` nằm trong `_cssCustom`, preflight chỉ đọc `_whiteSpace`). Đo trên 494681 ở 1440/768/375: scrollWidth = viewport; khớp token Figma 1470:46268/46303/46304 + mobile 50885/50919/50920 (author name 20/26→17/22, avatar 58, bio 16/24→15/22, eval item 153×65 / mobile 90×62 xuống 2 hàng, gnews pill r999). Link "Xem hồ sơ tác giả" mobile 13/18 (Figma 110×18). **Sai lệch so với plan / thêm mới:**

  - **Thêm khối "Đội ngũ kiểm duyệt + Google News + chia sẻ"** (Figma 1470:46268, plan §4.4 bỏ sót): 3 loop user lấy từ 474941 (SEO = user 38, ACF `writer`, ACF `technical_author`), tooltip = `{author_meta:vnx_user_position}` (ẩn khi rỗng); Google News `https://news.google.com/publications/CAAqBwgKMLGfqwswrqrDAw`; chia sẻ FB/X/LinkedIn theo `{post_url}`.
  - **Chữ ký queryEditor phụ thuộc salt của site** (`wp_hash`): chữ ký chép từ 474941 bị stag coi là không hợp lệ, nên loop trả về **toàn bộ 23 user**. Đã ký lại bằng `bricks_generate_code_signature` (chỉ template 494684); `scratch/sp2026/sign_codes.py` → `sig-stag.json` (key = md5(code)); `build_body.py` dừng lại nếu code chưa có chữ ký. **Đưa template sang site khác thì phải ký lại.**
  - **Viết lại 2 query ACF** (khác 474941): `get_field(name, (int) '{post_id}', false)` (giá trị thô) và nhận cả int/mảng/WP_User. Code cũ dùng `$user['ID']` + `get_the_ID()`. Query chẩn đoán đã xác nhận `{post_id}` = 494681, đọc meta writer của 133933 (55) thì render ra "Trần Túc Văn". **Bài test 494681 chưa lưu writer/technical_author** (116 hiện trong màn sửa bài là giá trị mặc định của ACF) nên chỉ hiện Diễm Phúc.
  - Evaluate **không dùng** class `vnx_rating_item`/`vnx_box_rating` của V4 (tránh JS/CSS của popup 365714 can thiệp): nút `button.sp26-eval__item[data-star]`, trạng thái `is-active`, mở popup 494687 bằng `_interactions`. J3 (P7) lo đồng bộ.
  - Khối tác giả cuối bài dùng prefix **`.sp26-abox`** (`.sp26-author*` đã dùng cho byline ở header 494683).
  - **J8** `JS – Tác giả: link mạng xã hội trống → "#"`: href rỗng, bằng URL trang hiện tại hoặc kết thúc bằng /author/ → `#` và bỏ `target`.
  - Emoji tái dùng media của V4 (365972–365976); 8 SVG mới đã re-host (494702–494709, `rehost-map.json`).
- 2026-12-14 (P5 CSS thân bài Gutenberg, body 494684 = 75 element): CSS nằm trong `scratch/sp2026/article_css.py` (13 nhóm G1–G13, mỗi nhóm có bản `_MOB` ≤767), scope `#brxe-<section> .sp26-article`. G1/G2/G2.5/G4-preflight PASS (zoom `scratch/g3/zoom-article`, 5/5 mỗi bp; 3 cảnh báo nowrap sai như P4). `validate_mobile_overflow` URL bài 494681: 390 và 375 → scrollWidth = viewport. Mỗi loại block được kiểm riêng bằng ảnh chụp `scratch/g3/p5/` ở desktop/tablet/mobile; loại không có trong bài test (5 kiểu blockquote, khối code, coupon) được chèn tạm vào DOM trình duyệt bằng markup thật lấy từ bài live (`p5_bq_shot.py` + `p0/bq_variants.json`, `p0/misc_variants.json`), không ghi vào bài. Tương tác đã thử bằng click thật: FAQ mở/đóng đúng 1 mục, icon +/− đổi đúng, màu active xanh; Key points (J6) 2 → 6 mục, chữ "Xem thêm" ↔ "Thu gọn". **Lệch so với Figma / plan:**

  1. Sapo = đoạn `p` đầu tiên của bài (CSS `:first-child`), không tạo block GB mới.
  2. Cần `!important` cho mọi khai báo vì `single_post_v2.css` của V4 dùng selector mạnh hơn.
  3. Block GB cũ `.gbrx-ibntmx` (hộp chuyên gia) được map sang Expert Tips 1470:46045; icon cũ của block (img) bị ẩn.
  4. Key points: J6 thu gọn còn 2 mục kèm nút "Xem thêm" (block cũ không có).
  5. Note block cũ không có trường tiêu đề → không có header "Lưu ý". view-more và list_block dùng kiểu Most popular.
  6. FAQ (Rank Math) dùng lại JS toggle cũ của site, chỉ đổi giao diện.
  7. h2 của featured snippet giữ nguyên thẻ h2 (không hạ cấp).
  8. Bảng trên mobile: bảng đúng 3 cột → hàng nhãn (cột 1, nền #f3f4f6) + lưới 2 cột như Figma 1470:50721; bảng có số cột khác → cuộn ngang trong figure (min-width 560). Không cần JS J4.
  9. `error_block` không có thiết kế Figma → tự suy bảng màu đỏ (#fef2f2/#fecaca/#991b1b) theo khuôn Note-block.
  10. `info_block` căn trái (Figma căn đều).
  11. Các hộp example/info/quote không chèn tiêu đề (markup cũ không có).
  12. Khối code: không có ký tự `$` (Figma có) vì code cũ không phân biệt lệnh shell với mã nguồn; nút Copy do J9 chèn (chỉ hiện khi trình duyệt có `navigator.clipboard`), bấm → "Đã chép" 2 giây. Font Roboto Mono nếu site có, nếu không thì monospace hệ thống.
  13. Coupon (plugin vietnix-center): markup cũ 3 cột (Figma 4 cột) → mã + nút "Sao chép" chung 1 ô; JS sao chép vẫn của plugin (chưa thử bấm được vì kiểm bằng markup chèn tạm). Mobile ≤767 hiện nút icon `.mobile-btn` của plugin như cũ, tô cùng tông cam.
  14. **Process Overview (Figma 1489:45784) không làm**: nội dung cũ không có block tương ứng.
  15. Embed video: khung 16:9 r20 viền #f1f5f9, caption 13/20 căn giữa.

  - **Bẫy**: ID element sinh ngẫu nhiên mỗi lần chạy `build_body.py` → sau mỗi lần build phải upload lại thì JSON trên đĩa mới khớp template (bằng chứng zoom phải chụp theo ID mới). Ảnh content trong ảnh chụp zoom cả bài có thể trắng do lazy-load (element cao ~30.000px không cuộn qua) — đã kiểm: 53/59 ảnh tải, 6 ảnh còn lại là icon cũ bị ẩn có chủ đích.
- 2026-12-14 (P6 related 494686, 10 element): G1/G2/G2.5/G4-preflight PASS (zoom `scratch/g3/zoom-related`, 5/5 mỗi bp, chụp trên bài 494681). `validate_mobile_overflow` 390/375 → scrollWidth = viewport. Đo DOM khớp token Figma 1470:46348 / 52242 / 50922: section cao 473 / 446 / 364 (py 48/40/32); H2 32/38 → 28/34 → 24/30; divider 48/44/40 (dùng lại khuôn divider header); desktop 3 card rộng 363, gap 32, ảnh 200 r8; tablet 3 card rộng 219; mobile hàng ngang thumb 96×64 r4, tiêu đề 14/20 lên trước, meta 12/18 có icon lịch (SVG Figma nhúng data-URI qua `::before`, chỉ hiện ≤767). Tiêu đề kẹp 2 dòng (desktop/tablet 54 = pt6 + 2×24; mobile 40). Query giống V4 275375 (cùng chuyên mục theo `{post_terms_category}`, bỏ bài hiện tại, orderby relevance) nhưng 3 bài. **Sửa thêm**: Bricks image mặc định hiện caption của attachment (lớp gradient tối đè ảnh) → đặt `caption: none` cho ảnh card related **và** ảnh card "bài tiếp theo" ở sidebar 494685 (đã build + upload lại sidebar, G1 PASS; ID sidebar đổi nên zoom `zoom-sidebar` cũ không còn khớp ID). **Lệch nhỏ chấp nhận**: ngày dùng định dạng `d/m/Y` (Figma "31/07/2026" — khớp); tablet meta Regular 14/18 theo Figma tablet. **Bẫy chụp**: ảnh dưới màn hình đầu có hiệu ứng fade-in lazy → chụp phải cuộn tới + chờ opacity 1, nếu không ra ô xám.

### 2026-12-14 — P7 popup đánh giá (494687) + cảm ơn (494688) — DONE

- Build `scratch/sp2026/build_popups.py` (31 + 10 element), khung popup ghi bằng `scratch/sp2026/p7_settings.py` (giữ `templateConditions` sp26c2/sp26c3 → ids [494681] + preview single 494681; thêm `popupContentWidth` 600px/550px, `popupContentPadding` 0, `popupPadding` 16px, `popupBackground` rgba(0,0,0,.5), `popupContentBackground` trong suốt).
- **Class/field riêng** (`sp26-rate__item`, `sp26_rating_post`, `sp26_rating_cmt`): JS bfff2b của popup cũ 365714 gắn selector toàn trang (`.vnx_rating_item`, `input[name=vnx_rating_post]`) mà 365714/365715 vẫn render trên post test → nếu trùng tên sẽ kích sao kk 2 lần + nhân đôi bộ đếm. Đã đo: `.vnx_char_counter` trong popup mới = 0.
- Form: textarea + 3 hidden (`sp26_rating_post` do J3 điền, `sp26_rating_pid` = `{post_id}`, `sp26_rating_url` = `{post_url}` — dynamic data render đúng 494681 / URL bài); actions custom + save-submission, tên "Rating Comment Post 2026".
- **Trap Bricks**: interaction `formSuccess` bị bỏ qua nếu thiếu `formId` (`#brxe-<form id>`) — lần đầu submit xong không chuyển popup. Đã gắn `formId` tự động sau khi tạo form.
- **Trap**: theme style tô trắng `.brx-popup-content` (vuông, r0) → che góc bo 16 của card → `popupContentBackground` rgba(255,255,255,0) (như 365714).
- **Trap**: `.submit-button-wrapper` cũng là `.form-group` (Bricks: flex-direction column) → nút bị kéo full-width dù `width:auto` → wrapper `flex-direction:row;align-items:center`.
- Popup nằm ngoài shell → không thừa hưởng Inter, khai báo font stack Inter ở root mỗi popup.
- Backdrop fade-in: chụp ảnh phải chờ `.brx-popup-backdrop` opacity 1 (popup cũ cũng vậy, không phải lỗi).
- Rehost 2 SVG (close b0cc…, check-circle b946…) → `rehost-map.json` (23 mục); JSON popup không còn localhost:3845.
- Test tương tác (Playwright, mock `bricks_form_submit` để không ghi submission thử vào stag), desktop 1440 + mobile 390: bấm Evaluate mức 4 → popup mở, mức 4 active ở cả popup + Evaluate, hidden=4 → bấm mức 2 → đồng bộ 2 nơi, hidden=2 → gõ 37 ký tự → "37/150" → gửi: payload có cmt/post=2/pid/url → popup đánh giá ẩn, popup cảm ơn hiện → Đóng: ẩn popup + `.sp26-eval` display none. 0 lỗi JS.
- Đo: rate card 600×487 (Figma 600×487), head 97, item 110×76, textarea 552×196, nút 142×40 giữa; thanks 550×248 (Figma 550×248), icon 56. Mobile 390: rate 358×417 (nút full-width), thanks 358×250.
- Gates: G1/G2/G2.5 PASS ×2; zoom 4/4 + 5/5 ×2 viewport (`scratch/g3/zoom-popup-rate`, `zoom-popup-thanks`); G4 preflight PASS (1 warning nowrap N/A) ×2.
- Chưa test được: kích sao kk thật (kk không render ở draft preview) — J3 chỉ bấm `.kksr-star[data-star=N]` nếu có.

### 2026-12-14 — P8 shell + P9 kiểm cuối — DONE

- **Ký lại queryEditor "List category"** (copy V4, chữ ký salt site khác → Invalid signature → loop rơi về mọi chuyên mục): `build_shell.py` bước 5 tra `sig-stag.json` theo md5(code), code chưa ký được thêm vào `qcodes.json` → `sign_codes.py` (ký qua template 494684 của phiên) → build lại. Kết quả: `.vnx_list_category` chỉ còn chuyên mục của bài (cha + con) — **đính chính** ghi chú P1 "liệt kê mọi category, giống V4": đó là hệ quả chữ ký sai, không phải hành vi của code.
- Rà 7 template: 4 queryEditor (3 người kiểm duyệt ở body + List category ở shell) đều có chữ ký stag; 10 widget JS dùng `javascriptCode` (không cần ký), đều có nhãn "JS – …".
- **Footer**: thanh hỗ trợ (hotline/ticket/live chat) đầu footer site đè 40px (margin âm) lên cuối trang → che meta card related thứ 3 ở mobile. Thêm `padding-bottom: 40px` cho section `.sp26-page` của shell → phần đè nằm trên khoảng trống; đo lại 1440/768/390 không còn phần tử footer nào chồng lên `.sp26-rel`.
- P9: `validate_mobile_overflow` 390/375 PASS (delta 0). `validate_line_clamp` 1440 PASS 4/4; 768/390 báo FAIL 1 = tiêu đề card "bài tiếp theo" nằm trong `.sp26-next` đang `display:none` ở ≤991 (cao 0) → dương tính giả, 3 phần tử hiển thị PASS. Không còn `localhost:3845` trong 7 JSON lẫn HTML trang. Toàn trang 1440/768/390 (`scratch/g3/full-*.png`): 1 `<h1>`, 0 lỗi JS, 0 ảnh đang chờ; 1 ảnh "hỏng" = avatar Gravatar trong form wpDiscuz do chính `wp_login.py` chặn gravatar.com khi test (không phải lỗi trang).
- Template được bảo vệ: so hash `elements + page_settings` với `protect_before.json` → 11/11 không đổi.

### Delta 2026-12-14 — Bài thứ 2 từ Figma 1470:45971 (post 494721, draft)

- Nội dung: `scratch/sp2026/post2/build_post.py` → `content.html` (45 block), tạo bằng REST (`create_post.py`), sửa lại bằng `update_post.py`. Tác giả 5, chuyên mục 2260, ảnh đại diện 494717, ảnh 494717–494720 (webp nền trắng; 494713–494716 là bản lỗi góc đen, không dùng).
- Điều kiện: shell 494682 / popup 494687 / 494688 → ids [494681, 494721] (`post2/cond_add.py` đọc `bricksData.loadData.templateSettings`, chỉ chèn id; backup `post2/settings_before_*.json`).
- Body 494684: thêm `.vnx_wrap>.vnx-clipboard{display:none}` (site tự chèn nút clipboard.js trước pre.wp-block-code → trùng nút Copy J9). Backup `post2/body_live_before.json`; nguồn `article_css.py` G12 đã cập nhật.
- Code block dùng core/code (J9 + G12 chỉ nhận pre.wp-block-code; HCB không được style).
- Kiểm: 3 viewport đủ 7 template, H1=1, TOC 16, related 3, popup Đánh giá mở, 0 lỗi JS, mobile overflow PASS 390/375, template bảo vệ không đổi hash.
- Còn lại: hộp "Quảng cáo dịch vụ" map tạm sang nvx info; tên trong Expert Tips do GB 480025 lấy ("vietnix_admin", giống bài 494681).
- 2026-12-14 (user báo): H2 trong bài có thanh xanh lệch → `h2::after` của theme cũ (border-left 3px #38a7ff, absolute, cao gồm cả padding-top 40px). Đã tắt `::before/::after` cho h2 cấp 1 trong `.sp26-article` (body 494684, backup `post2/body_live_before_h2.json`; nguồn `article_css.py` G1). H2 trong khối key points/snippet/FAQ có style riêng, không đổi.
- 2026-12-14 (user: "kiểm tra lại layout scroll", Figma 881:38264): ≤991 khi cuộn hộp NỘI DUNG trôi không nền, chữ lộ 2 bên + nút mục lục nổi plugin ftwp hiện góc phải. Sửa (`scratch/sp2026/post2/fix_scroll.py`, backup `side_live_before_scroll.json`/`shell_live_before_scroll.json`): shell 494682 aside ≤991 sticky top 77, full-bleed (margin/padding ±24, mobile_portrait ±16, max-width:none), nền trắng; class `is-stuck` (JS mới trong code widget J1 xr3veu của sidebar) → bóng `0 -12px 0 #fff` + drop-shadow Figma → dải 65–129 = header + 12 + hộp 40 + 12. Sidebar 494685: hộp pad 9/11 (cao 40 như Figma), ẩn `#ftwp-container`. Đo: 768/390 dải rộng = viewport, hộp top 77 cao 40; bấm mục TOC → heading top 150; overflow PASS.

### 2026-12-14 — 3 bảng mẫu Figma (Tables 393:28758) gắn vào post 494721

- Nội dung (`post2/build_post.py`, helper `tbl()`): 3 H3 + bảng trước khối code, mục "Các thông số cần quan tâm khi mua VPS": Bảng giá Hosting Business (`vnx-table--card`), So sánh S3 Object Storage (`vnx-table--compare`), Cấu hình máy chủ vật lý (`vnx-table--scroll`, 10 cột).
- CSS body 494684 `aoadtf` (`article_css.py` G10X/G10X_MOB, chèn ngay sau G10; T3 thêm `:not(.vnx-table--compare)`). Biên tập viên dùng bằng ô "Additional CSS class(es)" của block Table; không class = mặc định G10 (khớp Table 2 bản nhiều chữ).
  - card: desktop header #007cfc cao 80, cột giữa căn giữa, cột cuối 155px phải #005dbd; mobile mỗi hàng 1 thẻ (flex-wrap), thead chỉ còn "Gói dịch vụ", sticky `top:129px` (= đáy header 65 + progress + dải mục lục mobile). Cột cuối mobile thêm " đ/tháng".
  - compare: mobile giữ 3 cột, cột 1 100px, header #007cfc căn giữa, padding 12.
  - scroll: cột 170px (mobile 150, padding 16/12), cột đầu sticky trái, bảng `overflow:clip` (hidden sẽ làm hỏng sticky), nền đặt thẳng cho từng ô (nền `tr` không vẽ khi có ô sticky), thanh cuộn 4px #ededf2/#999ea8.
- JS mới (widget code `0w0mgx` "JS – Bảng giá dạng thẻ: nhãn cột cho mobile", J10 trong build_body.py): gắn data-label/data-unit từ tiêu đề cột ("RAM (GB)" → "RAM: 4 GB"). Body giờ 76 phần tử / 4 widget JS.
- Lệch còn lại: Figma mobile ghi "CPU: 4 Cores", dữ liệu desktop chỉ có "4" và tiêu đề "CPU" → hiện "CPU: 4".
- Bẫy kiểm tra: Playwright chụp ngay sau khi đặt `scrollLeft` có lúc ra khung hình cũ (ô trắng, cột cũ) dù layout đúng → kiểm bằng elementFromPoint / vẽ lại trước khi kết luận.
- Gate: validate_mobile_overflow PASS 390/375 cho 494721 và 494681; bảng mặc định cũ vẫn dạng lưới trên mobile. Backup: `post2/body_live_before_tables.json`, `post2/article_css_before_tables.py`.
-

### 2026-12-14 — Bấm mục lục cuộn mượt (sidebar 494685)
- Nguyên nhân nhảy tức thì: Bricks post-toc (tocbot) đặt `scrollSmoothDuration = smoothScroll && offset ? 420 : 0` — setting toàn site *Bricks › Smooth scroll* đang tắt → duration 0. KHÔNG bật setting toàn site.
- Sửa: thêm khối IIFE `sp26TocSmooth` vào J1 (code widget "JS – TOC ≤991…", `build_sidebar.py`): click (capture) trên `.sp26-toc a[href^="#"]` → thêm class `no-smooth-scroll` (tocbot bỏ qua) → `preventDefault` → tự cuộn easeInOutCubic 450–900ms, đo lại đích mỗi khung (chống lệch do lazy-load), offset = `data-headings-offset` (150), `pushState` hash, dừng khi wheel/touch/keydown, reduced-motion → nhảy thẳng. Không stopPropagation → handler đóng mục lục ≤991 vẫn chạy.
- Live patch: chỉ thay `javascriptCode` của widget J1 (live trùng nguồn cũ trước khi sửa). Backup `scratch/sp2026/post2/sidebar_live_before_smooth.json`. Sau patch: 25 phần tử / 2 code widget.
- Đo (`post2/probe_smooth.py`, post 494721): desktop 1440 & mobile 390, xuống/lên ~13–15k px → ~66 vị trí trung gian, heading dừng ở top 150, hash cập nhật, mục lục mobile tự đóng.

### 2026-12-14 — Chuyển tracking V4 sang template 2026

- Tracking của V4 gồm 2 lớp:
  - (a) Khối trong template 275356 (`xclokv`): `post_detail_load`, `click_to_landing_page`, sessionStorage `vnx_search_location`, `.vnx_list_category .class-exl`, `.vnx_information`. Đã clone vào shell 494682 từ đầu, nay đã đo lại và chạy đúng.
  - (b) Script inline toàn site `vnx-dl-dl_*`, cùng có ở cả hai bài. Chúng đọc DOM hook:
    - `dl_zyohefag` → `next_post_click`, cần khối `.sidebar-related-post` (`.title a`, `a.thumb`, `.cat`).
    - `dl_tqfjmczz` → `click_contact` (link `zalo.me` + Crisp `chat:opened`).
    - `dl_hl3xg9d7` → `scroll_depth`.
    - `dl_gu8wkmmq` → `click_to_landing_page`.
- Lỗ hổng duy nhất là card bài tiếp theo thiếu hook. Đã sửa ở sidebar 494685 (đã backup ra `scratch/sp2026/post2/sidebar_live_before_tracking.json`) và đồng bộ vào nguồn `build_sidebar.py`:
  - Thêm class `sidebar-related-post` (card), `thumb` (ảnh), `cat` (chuyên mục), `title` (tiêu đề).
  - Sửa ảnh thumb: `link:'url'` + `url:{external,{post_url}}`. Trước đó object link bị ghi nhầm vào `link`, nên thẻ `<a>` render ra không có `href`.
- Kết quả đo trên 494721 (1440 + 390), file `probe_tracking3.py`:
  - `next_post_click`: image/title/link đều chạy; `next_post_category` = tên chuyên mục, giống V4.
  - `click_contact` zalo chạy.
  - `scroll_depth` 25/50/75/90 chạy.
  - `current_post_category` = `kien-thuc-vps`.
- GTM GTM-MWQ7DN4 chỉ có 1 trigger CSS cho blog là `.sidebart1`, thuộc banner CTKM V4 384122. Sidebar 2026 theo Figma không có banner này, nên trigger `sidebar_click` sẽ không bắn.
- Hook rating V4 (`vnx_rating_item`…) chỉ phục vụ JS UI của V4, GTM không dùng → không thêm vào.

### 2026-12-14 — Bỏ click_to_landing_page trùng ở shell 494682

- User xác nhận: các event `click_to_landing_page`, `next_post_click`, `click_contact`, `scroll_depth` (và `landing_block_click`) do tool DataLayer Manager (vietnix-center) đẩy. Rule lưu tại `wp-content/uploads/vnx-datalayer/rules.json`, script inline `vnx-dl-dl_*`. Không thêm JS cho các event này vào template.
- Phát hiện khi đo: code copy V4 (`5ujhmn`, gốc `sxudpr`) cũng đẩy `click_to_landing_page` → mỗi click bắn 2 event. V4 399984 cũng bị như vậy, nhưng V4 là read-only nên không sửa.
- Đã sửa trên shell (backup `scratch/sp2026/post2/shell_live_before_ctlp.json`):
  - `5ujhmn` chỉ còn `post_detail_load`, vì tool không có rule cho event này.
  - Hết luôn danh sách LDP ghi cứng domain stag; tool dùng "Danh sách LDP" của nó.
  - Nguồn: `scratch/sp2026/strip_ctlp.py`, được gọi trong `build_shell.py`.
- Template vẫn phải giữ các DOM hook mà rule của tool đọc:
  - `.vnx_list_category .class-exl` trong `#brx-content` (current_post_category).
  - `.vnx_information` (post_detail_load).
  - Class `sidebar-related-post` / `.title a` / `a.thumb` / `.cat` trên card bài tiếp theo (next_post_click).
  - sessionStorage `vnx_search_location` (`wcqu0v`).
- Đo lại trên 494721:
  - 1 click → 1 `click_to_landing_page`, `click_position` đúng menu / footer / post_content / sidebar.
  - `post_detail_load` x1 (kien-thuc-dich-vu/kien-thuc-vps).
  - `next_post_click`, `click_contact`, `scroll_depth` vẫn chạy.

### 2026-12-14 — Template không gắn JS tracking nữa (user quyết định)

- Quyết định của user: "hiện tại template không cần gắn tracking vào nữa". Mọi event dataLayer do tool DataLayer Manager (vietnix-center) đẩy.
- Shell 494682 (backup `scratch/sp2026/post2/shell_live_before_notracking.json`):
  - Đã xoá 2 code widget copy V4: `wcqu0v` (sessionStorage `vnx_search_location`) và `5ujhmn` (`post_detail_load`). Còn 16 element.
  - `build_shell.py` đã bỏ 2 widget này khi build; `strip_ctlp.py` đã xoá.
- Giữ lại các DOM hook vì rule của tool đang đọc. Đây là dữ liệu ẩn và class, không có JS:
  - `.vnx_list_category .class-exl` (chuyên mục).
  - `.vnx_information`.
  - Class `sidebar-related-post` / `title` / `thumb` / `cat` trên card bài tiếp theo.
- Kết quả đo trên 494721:
  - Template không đẩy event nào.
  - Tool vẫn đẩy `click_to_landing_page` x1 (`post_content/kien-thuc-vps`) và `next_post_click`.
  - Không có pageerror.
- Hệ quả: `post_detail_load` và `vnx_search_location` không còn trên bài dùng template 2026 cho tới khi tool có rule tương ứng.

### 2026-12-15 — Dựng lại sau khi template/bài bị xoá (user xoá nhầm)
- Mất vĩnh viễn (không có trong thùng rác): template 494682–494688, bài 494681 + 494721, toàn bộ media tải lên ngày 14/12. ID mới cấp **thấp hơn** ID cũ (4924xx < 4947xx) → nghi DB stag được khôi phục về bản chụp cũ, không phải chỉ xoá tay.
- Template mới (tên giữ nguyên "SinglePost - 2026 - …"): shell **492479** · header **492480** · body **492481** · sidebar **492482** · related **492483** · popup-rate **492484** · popup-thanks **492485**. Mapping cũ: `scratch/sp2026/post2/template_mapping_old_deleted.json`.
- Build lại từ script (`build_*.py`); đối chiếu snapshot live cuối (`cmp_rebuild.py`, bỏ qua id): shell/sidebar khớp 100%, body = snapshot trước bảng + CSS bảng/JS nhãn cột (đúng trạng thái cuối). G1 PASS cả 7, upload sync_css. Chữ ký queryEditor dùng lại `sig-stag.json` (wp_hash không phụ thuộc post id).
- User chỉ cần 1 bài: **492486** (draft, bản nhiều bảng — Figma 1470:45971, 6 bảng), ảnh mới 492475–492478 (cùng URL). **Không** dựng lại 494681. Điều kiện shell/popup = ids [492486]; preview mọi template = 492486; khung popup giữ như cũ (`post2/rebuild_settings.py`).
- Media: SVG có sẵn bản local đã tải lại cùng tên (492463–492474, URL không đổi). **14 SVG Figma còn 404** (chỉ lấy được khi mở Figma Desktop, `localhost:3845/assets/<hash>.svg` → `upload_media('<hash>.svg')`, JSON không phải sửa): 1572e382, 201a8dc4, 2c0b7037, 906bb446, 994fd9fb, 9eda8521, a69f2738, a7518e24, b0cc114d, b7766564, b946b648, bab28070, ee683d96, fbc91756.
- Kiểm bài 492486: 13 phần sp26 render đủ 3 bp, 1 H1, related 3, popup Đánh giá mở, 6 bảng; `validate_mobile_overflow` 390 PASS.

### 2026-12-15 — Sửa 3 lỗi sau rebuild (share dropdown, icon TOC, khung bảng cuộn ngang)
- **Icon mất (14 SVG 404)**: Figma Desktop đóng → export lại bằng Figma REST `/v1/images?format=svg` (`scratch/sp2026/figrest/export.py`), upload qua `upload_media` với **đúng tên hash cũ** → URL giữ nguyên, không đổi JSON. Map: chev=`…1514:50461;1497:41140` (instance 41144 bị ẩn → REST trả rỗng, dùng instance visible cùng component), x=`I1470:46347;1332:35037`, list=`1470:50618`, chev_m=`1470:50621`, check=`I1470:46303;86:12163;519:28955`, a_fb/x/li=`I1470:46304;84:5591/5593/5595`, gnews=`1470:46281`, s_fb/x/li=`1470:46297/46299/46301`, close=`I86:37705;7581:195051;7269:134158`, ok=`I96:2506;6693:320069`. 23/23 SVG trong JSON → 200.
- **Share dropdown bị TOC đè (≤991)**: `.sp26-share` (mobile z-index:2) tạo stacking context thấp hơn aside sticky (z5) → thêm `.sp26-share.is-open{z-index:40}` (tablet_portrait, áp cả mobile). Probe 390: elementFromPoint 3 mục FB/X/LinkedIn đều trúng link.
- **Bảng `.vnx-table--scroll` mất viền phải**: viền/bo góc/shadow chuyển từ `<table>` (rộng 1700px, cuộn theo) sang `<figure>` (khung cuộn): `margin:20px 0 4px;padding:0;border;radius 8;shadow`, table `border:0;radius:0;shadow:none`. Sticky cột 1 vẫn đúng (x=17 trong viền).
- Gate: G1 header/body PASS, upload 39/76 khớp, `validate_mobile_overflow` 390 PASS, `verify_tables` OK. Backup live trước upload: `scratch/sp2026/post2/backup_{header,body}_*_1215_*.json`.

### 2026-12-15 — GB block "SinglePost - 2026 - Quảng cáo dịch vụ" (492504) thay hộp nvx info tạm
- Figma component "VNX Blockquote / Quảng cáo dịch vụ" (desktop 1470:46165 852px, mobile 1470:50629 343px). Template 492504 (`gutenbricks_block`, tạo qua form wp-admin `scratch/sp2026/promo/create_gb.py`) → block `default/gutenb-singlepost-2026-quang-cao-dich-vu`. JSON `bricks-json/sp26-gb-promo.json` (sinh từ `scratch/sp2026/promo/build_promo.py`), mapping key `gb-promo`.
- **1 template dùng chung** cho mọi hộp quảng cáo: mỗi bài/mỗi lần chèn tự nhập tiêu đề (`gb-qctitl`, tag `p` → không lên mục lục), mô tả (`gb-qctext`, rich text bold/italic/link), nút (`gb-qcbtn1` text + link, mặc định "Liên hệ ngay!" → `#`), icon sửa được ở sidebar (`qcicon`, media 492502 `sp26-promo-icon.png`).
- CSS: `#brxe-qcroot #brxe-<el>{…!important}` (thắng CSS bài body 492481 + single_post_v2.css). Mobile ≤767: head gap 4 / pad 6 16 24 / radius 12; body gap 8 / pad 16 / radius 8; text 16/24; nút pad 8 12, 15/22.
- Bài 492486: `build_post.py promo()` sinh markup GB (4 hộp VPS / VPS SSD / Hosting / thuê máy chủ, link "#" đúng cụm gạch chân Figma). Backup nội dung trước: `scratch/sp2026/post2/backup_post_492486_before_gbpromo.html`.
- Kiểm: 1440/768/390 computed style khớp Figma (head 54px, body -20px chồng, border #93c5fd, gradient, nút #007cfc radius 9999); TOC không lấy tiêu đề hộp; `validate_mobile_overflow` 390 PASS.
- Editor: tiêu đề/mô tả/nút contenteditable OK. Block (và mọi block GB khác trong bài) **mất CSS trong editor** = lỗi §34b mục 8 (bài có YouTube embed → GB chèn CSS vào iframe `.components-sandbox`). Xác nhận: chặn oEmbed → CSS áp dụng đúng. Vá = snippet Admin Footer `snippets/gutenbricks-scripts.md` mục 2 — **chưa cài, chờ user duyệt** (đây cũng là lỗi editor 480025 đã hoãn).

### 2026-12-15 — Đối chiếu checklist Figma 800:26577, thêm block GB còn thiếu
- **Đã có trước** (template 492479–492485 + CSS bài G1–G13): khung bài, sidebar, cuối bài, sapo, key points, compare, featured snippet, video, code block + Copy, trích dẫn chuyên gia, bảng (3 kiểu), FAQ, xem thêm, coupon, link nội bộ, quảng cáo dịch vụ (GB 492504). Header và nút nổi (Zalo, chat, lên đầu trang) là phần chung của site, không thuộc phạm vi. Thumbnail, hình định nghĩa, nền infographic là ảnh thiết kế, không phải block.
- **Thêm mới**:
  - **Inline code** (Figma 870:29262): nhóm CSS G14 trong `article_css.py`, chèn vào `_cssCustom` của section `x062ip` (body 492481). Backup: `scratch/sp2026/post2/body_live_before_inlinecode.json`. `bricks-json/sp26-body.json` đã đồng bộ với live.
  - **GB 492512 "SinglePost - 2026 - Banner CTA"** (Figma 86:38670): 1 template, 3 variant (`the_xanh` mặc định, `the_sang`, `banner_anh`), build `scratch/sp2026/cta/build_cta.py`. Ảnh WebP 492508–492511. Banner ảnh bọc block `<a>` (§34a mục 10). **Figma không có bản mobile**: ≤767 tự suy (thẻ xếp dọc, ảnh trên tối đa 240px, tiêu đề 18/24, danh sách 16/24, nút 15/22); 768–991 ảnh 240px, gap 24.
  - **GB 492514 "SinglePost - 2026 - Thông tin liên hệ"** (Figma I1524:50940 / 1470:50881), build `scratch/sp2026/cta/build_contact.py`. Nhãn 600 16/26 cách 16, 4 dòng 16/26 liền nhau, link cùng màu chữ (hover #0071e5).
- **Sửa breakpoint mobile GB 492504**: trước đặt `_cssCustom:mobile_portrait` (chỉ ≤478), nay `mobile_landscape` (≤767). Backup `scratch/sp2026/promo/backup_492504_before_bp.json`.
- Bài 492486: thêm 3 Banner CTA (mỗi variant 1), thay đoạn liên hệ bằng block GB, thêm đoạn có 3 inline code. Backup nội dung: `scratch/sp2026/post2/backup_post_492486_before_cta.html`.
- Kiểm: G1 PASS (3 GB + body), upload khớp; 1440/768/390 computed style khớp token (thẻ 852×293 desktop, ảnh 300px; mobile cột 358px); chỉ variant được chọn xuất HTML; `validate_mobile_overflow` 390 PASS. Editor: panel Variants (3 radio) và ô ảnh theo variant hoạt động; block chưa có CSS trong editor vì lỗi §34b mục 8 (chờ user duyệt snippet).

### 2026-12-15 — Audit toàn bộ component blog (Figma 82:8644 + 191:5601 + checklist 800:26577)

- Probe 1 lần trên bài nháp 492486 (1440 + 390; `scratch/sp2026/audit/probe_audit.py`): 1 H1; progress bar chạy (45% ở 40% trang); TOC 38 mục/22 cấp 2, highlight theo cuộn; next card hiện desktop, ẩn mobile; tooltip kiểm duyệt hiện khi hover; popup đánh giá: focus giữ trong popup 12/12 lần Tab, Esc đóng, click nền đóng (đạt note 234:5876); 3 related card; wpDiscuz có; scrollWidth = viewport.
- Thân bài có đủ mẫu: sapo (18/16px), H2×8/H3×11, ol×3 + ul lồng, ảnh×4 + caption×5, bảng×6, key points, warning + list_block (Xem thêm), featured×3, compare, FAQ, code block + nút Copy, inline code×3, video, CTA×3, quảng cáo dịch vụ×4, liên hệ.
- **Chưa làm / giới hạn**: Tag `191:5552` (pill xám, không đặt trong design 1470:45971/50530; body không có `post-taxonomy` dù §6 ghi; bài nháp chưa có tag) · Process Overview `1489:45784` (quyết định #14) · Video Embed trạng thái Hover/Playing/Loading/Error = UI bên trong iframe YouTube, không style được · kk Star trống trên bài nháp (ESI) · Note-block/Coupon/view-more có CSS nhưng bài nháp chưa có mẫu.
- Nút nổi Zalo / Live chat / Back to Top: do footer toàn site render, có mặt trên bài.

## Delta 2026-12-15 — Dựng lại toàn bộ trên PROD vietnix.vn

- Site đích chuyển sang `https://vietnix.vn` (PROD). Mapping stag lưu ở `scratch/sp2026/template_mapping_stag.json`; `plans/template_mapping.json` nay là ID prod.
- Template prod: shell 492478 · header 492479 · body 492480 · sidebar 492481 · related 492482 · popup-rate 492483 · popup-thanks 492484 · GB Quảng cáo dịch vụ 492485 · GB Banner CTA 492487 · GB Thông tin liên hệ 492489 (block `default/gutenb-singlepost-2026-*`).
- Media prod: 23 SVG 492491–492513, CTA webp 492514–492517, icon promo 492518 → `scratch/sp2026/rehost-map-vietnix.vn.json`, `media-vietnix.vn.json`.
- Script build chọn file theo site qua `scratch/sp2026/sp26site.py` (REHOST/MEDIA/SIGF); chữ ký queryEditor prod: `sig-vietnix.vn.json` (4 code, đã đối chiếu khớp sau upload).
- templateSettings: chỉ preview (bài 133933) + khung popup. **Chưa đặt điều kiện hiển thị, chưa tạo bài** trên prod — chờ user duyệt.
- Sửa lỗi CSS trong `article_css.py` (có từ bản stag): `top('p:first-child')::before` chỉ gắn `::before` vào vế cuối → `<p>` đầu bài bị `position:absolute;width:3px` (lộ ra khi bài mở đầu bằng đoạn sapo, vd 133933). Tương tự `div.wp-block-columns .wp-block-column`. Đã sửa, upload lại body prod. Template body trên stag vẫn còn lỗi này.
- Hậu kiểm: G1 PASS 10/10; render shell 1440/390: 1 H1, TOC 38, không tràn ngang, không lỗi JS; hash 11 template bảo vệ không đổi.
- (cùng ngày, user duyệt) Bài nháp prod **454970** "Dev test Template Post": ghi nội dung mẫu như bài stag (`post2/build_post.py` → `post2/content-vietnix.vn.html`, ảnh 492519–492522 trong `post2/images-vietnix.vn.json`), giữ 4 block thử cũ ở cuối bài; bản cũ lưu `scratch/sp2026/prod/p454970/post_before.json`. Điều kiện shell + 2 popup = `ids [454970]`, preview mọi template = 454970. Kiểm tra 1440/390: shell áp dụng, 1 H1, 6 bảng, 4 Quảng cáo dịch vụ + 3 Banner CTA + Thông tin liên hệ render, FAQ, code, video, danh mục = 1 (loop đã ký đúng), không tràn ngang, không lỗi JS; kk Star trống vì bài nháp (ESI).
- (cùng ngày, user yêu cầu) Sửa trên prod, backup `prod/backup_49247{9,80}_before_kk_sapo.json`:
  - **kk Star cho bài chưa publish**: header 492479 có 2 shortcode, chia theo element condition `post_status`: `== publish` → `[esi kkstarratings cache="private" ttl="3"]` (như V4); `!= publish` → `[kkstarratings]` (ESI trả rỗng trên bài nháp/preview). Đã kiểm tra trên bài nháp 454970: hiện 5 sao.
  - **Sapo**: `p:first-child` không khớp khi plugin chèn banner (`.vietnix-banner-item`) hoặc `#ftwp-container-outer` trước đoạn đầu → đổi thành `p:first-of-type:not(:is(h2..h6,ul,ol,figure,table,blockquote,.wp-block-table)~p)` (đoạn `p` đầu tiên khi trước nó chưa có tiêu đề/danh sách/ảnh/bảng).
  - **Banner của site** (`.vietnix-banner-item`, do plugin chèn) rộng 100% cột bài (852 / 343).
  - **Tooltip "Đã kiểm duyệt nội dung"** trên mobile neo phải (`right:0`) → hết tràn ngang ở 375px (trước đó scrollWidth 389).
  - Kiểm tra: G1 PASS; overflow 375/390 PASS. So Figma 1470:45971 (1920) / 1470:50530: bố cục khớp; token Expert Tips đo DOM khớp (desktop 18/28, mobile 16/24, label 13/18). Khác biệt còn lại đến từ dữ liệu (avatar tác giả gravatar, chưa có lượt vote, TOC mở cấp 2 trong Figma).
  - Bản stag vẫn còn lỗi sapo/selector cũ (chưa build lại stag).
- (cùng ngày) **List lồng nhau sai khoảng cách** — sửa theo Figma `1470:46033` (desktop) / `1470:50638` (mobile), body 492480, backup `prod/backup_492480_before_listfix.json`:
  - List con: thụt trái 16px (mobile 12px), cách đáy 12 (8); trước đó là 43 / 36.
  - Mục cha có list con (`li:has(>ul|ol)`): pt 8 (mobile 4), 16/26, đậm 600. List con đặt lại 18/28, 400 (mobile 16/24).
  - Đo DOM: chữ list con ở x=43 (mobile 36). Khoảng dọc 34/72/72/44 trên desktop và 30/132/132/84 trên mobile, khớp Figma (mobile Figma 30/133/133/85).
- (cùng ngày) GB Quảng cáo dịch vụ 492485: thêm class `btn_tawk` vào nút "Liên hệ ngay!" (mở live chat Tawk). Backup `prod/backup_492485_before_btn_tawk.json`. Đã kiểm trên preview 454970: cả 4 nút có class.
- (cùng ngày) **Example Block** (`basic_block.example_block`, Figma 184:12016) — sửa list bên trong cho khớp Figma, body 492480, backup `prod/backup_492480_before_exblock.json`:
  - Mục số: 18/28, cách nhau 20px (mobile 16/24, cách 12).
  - List con: bỏ thụt, chữ thẳng hàng với chữ mục số; cách trên 12px (mobile 8).
  - Kiểm bằng cách chèn markup example_block vào preview 454970 (bài chưa có khối này).
  - Tiêu đề "Example Block" + đường kẻ trong Figma vẫn không làm: markup plugin không có ô tiêu đề.
- (cùng ngày) Bài 454970: chèn Example Block (nvx basic example, nội dung Figma 184:12016) trước khối "Lưu ý" và 1 `vnx/note-block` ngay sau. Script `prod/p454970/add_ex_note.py`, backup `prod/p454970/post_before_exnote.json`. Đã kiểm trên preview 1440 và 375: cả 2 khối hiển thị, không tràn ngang.
- (cùng ngày) **Kích thước ảnh trong các block**:
  - Lỗi: avatar Expert Tips trên prod bị kéo thành 36×50.
    - Nguyên nhân: block box trích dẫn trên prod có element ID khác stag (`a.brxe-heyoex` thay cho `.brxe-qztvup`, tên là `brxe-csgatq` thay cho `brxe-xupnhj`), nên CSS cũ không áp được.
    - Sửa (body, G3): đổi sang selector theo cấu trúc (`.gbrx-tkorkd .brxe-image`, `>.brxe-block>.brxe-heading:first-child / :nth-child(2)`). Avatar 36×36 cover tròn; tên 14/20 600 #4b5563.
  - Khoá cứng kích thước avatar tác giả:
    - Header: 24×24.
    - Author box (body): 58×58.
  - Backup: `prod/backup_492479_before_imgsize.json` và `prod/backup_492480_before_imgsize.json`.
  - Các ảnh khác đo khớp, không sửa:
    - Ảnh bài: 852×450, mobile 343×182.
    - Icon quảng cáo: 29×24.
    - CTA card: 300×253, mobile 240×202.
    - Banner: 852×90, mobile 343×36.
    - Thumbnail: sidebar 226×124; related 363×200, mobile 96×64.
- (cùng ngày) **Mục lục active sai mục** (bấm "Khi nào nên nâng cấp VPS…" nhưng lại sáng "Tối ưu cache…"):
  - Nguyên nhân: tocbot xác định mục đang đọc bằng `heading.offsetTop`.
    - Giá trị này tính từ khối cha có position, không phải từ đầu trang:
      - `#brx-content` có position:relative, làm hụt đúng chiều cao header (153px).
      - Các heading trong Featured Snippet và Những điểm chính có offsetTop bằng 0 hoặc 13.
    - Hệ quả: các heading gần nhau thì sáng mục kế; các mục nằm sau snippet thì sáng sai hẳn.
  - Sửa (template sidebar 492481): thêm một đoạn trong Code widget J1, ghi đè `offsetTop` của h2/h3 trong `.sp26-article` bằng vị trí thật (`getBoundingClientRect().top + pageYOffset`).
    - Không đổi CSS và không đổi `#brx-content`.
    - Backup: `prod/backup_492481_before_tocspy.json`.
  - Kiểm tra ở 1440 và 375:
    - Bấm 19/19 mục đều active đúng.
    - Cuộn bằng con lăn qua từng heading cũng active đúng.
    - Không tràn ngang.
