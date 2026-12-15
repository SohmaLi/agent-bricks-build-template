# Báo cáo phân tích: Làm lại giao diện bài post Blog 2026

- **Ngày**: 2026-12-14
- **Site đích**: stag.vietnix.dev (Bricks 1.12.3, WordPress 7.1.5, CSS dạng External files)
- **Trạng thái**: đã phân tích xong, **chờ user chọn phương án và trả lời các câu hỏi ở mục 6**. Chưa tạo hay sửa gì trên site.

## Nguồn yêu cầu

| Nội dung                    | Link Figma                                                                      | Node          |
| ---------------------------- | ------------------------------------------------------------------------------- | ------------- |
| UI desktop, tablet, mobile   | https://www.figma.com/design/p1CtXcV3TbVsq2coC3l6ix/Blog-2026?node-id=191-5601  | `191:5601`  |
| Các thành phần bài viết | https://www.figma.com/design/p1CtXcV3TbVsq2coC3l6ix/Blog-2026?node-id=82-8644   | `82:8644`   |
| Table (nhiều loại bảng)   | https://www.figma.com/design/p1CtXcV3TbVsq2coC3l6ix/Blog-2026?node-id=393-28758 | `393:28758` |
| Feedback modal               | https://www.figma.com/design/p1CtXcV3TbVsq2coC3l6ix/Blog-2026?node-id=86-37403  | `86:37403`  |

Các frame chính trong `191:5601`:

| Frame                  | Node           | Kích thước          |
| ---------------------- | -------------- | ---------------------- |
| Desktop                | `1470:45971` | 1920 × 15312          |
| Tablet                 | `1470:51910` | 768 × 14696           |
| Mobile                 | `1470:50530` | 375 × 17938           |
| Checklist Single Post  | `800:26577`  | danh sách nghiệm thu |
| Ghi chú của designer | `1556:50961` | —                     |
| TOC component          | `1489:41106` | —                     |
| Modal cảm ơn         | `86:38336`   | —                     |
| Reviewer               | `162:10744`  | —                     |

Link demo do designer ghi trong Figma: `https://blog-vps-2026.kieutrantt08.chatgpt.site/` (chưa mở).

---

## 1. Bài viết hiện tại trên stag

Bài đã kiểm tra: `https://stag.vietnix.dev/hosting-vps-vietnix-chiu-duoc-bao-nhieu-nguoi-truy-cap-cung-luc/`

- **Template đang chạy**: `Single Post - V4` (275356), xác nhận qua các file CSS `bricks-post-*` nạp trên trang. Trong đó có:

  - 275381 `Single Post - V4 - Nội Dung`: breadcrumb, H1, tác giả, ngày đăng, chia sẻ, sao đánh giá, nội dung bài, 5 ô cảm xúc, hộp tác giả, bình luận
  - 275375 `Single Post - V4 - Bài viết liên quan`
  - 384122 (sidebar phải), 273122 (nút lên đầu trang)
- **Bố cục**: 3 cột. Mục lục (Fixed TOC) ở cột trái, nội dung rộng **704px**, cột phải là quảng cáo.
- **Nội dung bài** lấy từ Gutenberg. Có nhiều GutenBricks block sẵn:

  - Key Points 407669
  - Box trích dẫn 480025
  - Các block quảng cáo VPS/Hosting 455xxx
  - Discount Table 412995
- **Bảng**: là bảng Gutenberg thường (`figure.wp-block-table`), không có class phân loại. Bài mẫu có 5 bảng, từ 2 đến 7 cột.
- **Plugin liên quan**:

  | Plugin               | Dùng cho       |
  | -------------------- | --------------- |
  | Fixed TOC (`ftwp`) | Mục lục       |
  | kk Star Ratings      | Sao đánh giá |
  | wpDiscuz 7.6.3       | Bình luận     |
  | Rank Math            | Breadcrumb      |
  | Post Views           | Lượt xem      |
- **Các template single khác** trên stag:

  - Lập trình (249075, 329310)
  - Case Studies (292533)
  - Ebook (293253)
  - Bản lưu trữ 446613 (draft)

  Bridge không đọc được điều kiện gán template, nên chưa biết bài nào đang dùng template nào.
- **Script**: các template V4 dùng nhiều element `code` dựng tay trong builder (mục lục thu gọn, script Fixed TOC, lọc link mạng xã hội tác giả).

## 2. Yêu cầu trong Figma

Ghi chú của designer (node `1556:50961`):

1. Vùng nội dung rộng từ **704 lên 852px**. Bố cục **từ 3 cột còn 2 cột**: mục lục chuyển sang cột phải (300px, dính khi cuộn), đi chung với thẻ "bài viết tiếp theo".
2. Thêm **thanh tiến trình đọc**.
3. Bấm vào mục lục thì cuộn mượt, và thanh menu không được che tiêu đề.
4. Làm gọn cụm thông tin tác giả và đánh giá:
   - Dòng 1: tác giả, huy hiệu kiểm duyệt, sao
   - Dòng 2: ngày đăng, cập nhật, thời gian đọc, lượt xem, chia sẻ
5. Sửa bảng, chia thành nhiều dạng theo loại thông tin.

### Bố cục desktop (`1470:45971`)

- Khung nội dung 1200px. Bên trong là cột nội dung 1152px, chia thành **thân bài 852px** và **sidebar 300px** dính khi cuộn.
- Sidebar gồm mục lục (TOC 260px, có mục con thu gọn được) và thẻ "bài viết tiếp theo" ở cuối.
- Phần đầu bài: breadcrumb, H1, metadata.
- Phần cuối bài:
  - Hộp đánh giá mức độ hữu ích (Evaluate)
  - Hộp tác giả (Author)
  - Bình luận (Comment)
  - Bài viết liên quan (Related post, rộng 1152px)

### Các dạng bảng (`393:28758`)

| Dạng    | Khi nào dùng                             | Trên mobile                                               |
| -------- | ------------------------------------------ | ---------------------------------------------------------- |
| Table 1  | Nhiều cột số liệu và giá             | Mỗi dòng thành một thẻ                                |
| Table 2a | Ít chữ, tối đa 2 cột                  | Mỗi dòng thành một thẻ                                |
| Table 2b | Nhiều dòng, nhiều chữ, tối đa 2 cột | Mỗi dòng thành một thẻ                                |
| Table 3  | Nhiều dòng và nhiều cột               | Cuộn ngang, cột đầu dính bên trái (nhóm theo cột) |

Kèm theo là bảng mã giảm giá **VNX Block Table Coupon**, có bản desktop và mobile.

### Thành phần bài viết (`82:8644`, khoảng 30 component)

- **Đầu bài và chữ**: Sapo, Banner, Key points, H2, H3, Paragraph, danh sách (Bullet, Level 2, List Group)
- **Ảnh và code**: ảnh có chú thích, highlight code block (có nút Copy), Inline Code
- **Khối nổi bật**:
  - Blockquote, Expert Tips, Tip, Note-block, Example Block
  - VNX Blockquote (quảng cáo dịch vụ), Feature Snippet
  - Bảng so sánh ưu/nhược (comparison-columns)
  - Video embed (nhiều biến thể)
- **Cuối bài**:
  - FAQ, Most popular
  - Evaluate và emotion, Vote, Reviewer
  - Author, Comment, Card bài tiếp theo, Tag

### Modal feedback (`86:37403`)

- Bấm 1 trong 5 ô cảm xúc thì mở modal: Thất vọng, Chưa hữu ích, Bình thường, Hữu ích, Rất hữu ích.
- Modal có ô nhập lý do (tối đa 150 ký tự) và nút "Gửi đánh giá".
- Sau khi gửi thì hiện modal cảm ơn (`86:38336`).

### Checklist nghiệm thu (`800:26577`)

Danh sách đầy đủ thành phần theo nhóm:

1. Header
2. Khu vực chính
3. Kết thúc bài
4. Sidebar trái (nay thành sidebar phải)
5. Nút nổi góc phải

Header, footer, Zalo, Live chat và nút lên đầu trang dùng chung toàn site, nên theo quy tắc của dự án sẽ để nguyên.

## 3. Ba điểm khó

1. **Phần thân bài là nội dung cũ của hàng nghìn bài.** Không dựng lại được bằng Bricks, chỉ có thể viết lại CSS cho markup đang có (các class Gutenberg và GutenBricks block). Vì vậy bước đầu phải quét nhiều bài để biết biên tập viên đang dùng class nào cho Sapo, Tip, FAQ, v.v.
2. **Bảng không có cách nào để chọn dạng.** Có hai cách:

   - CSS tự nhận dạng theo số cột (`:has()`). Tự áp dụng cho bài cũ.
   - Biên tập viên tự gắn class.

   Ngoài ra, dạng "mỗi dòng thành một thẻ" trên mobile cần một đoạn JS nhỏ chép tiêu đề cột vào từng ô, vì CSS không tự đọc được.
3. **Modal feedback cần nơi lưu dữ liệu.** Hiện chưa thấy 5 ô cảm xúc lưu vào đâu, nên phải chốt chỗ lưu trước khi làm modal.

## 4. Phương án

### A. Làm template mới "Single Post – 2026", thử trên 1 bài rồi mới chuyển cả site (khuyến nghị)

- Template mới bố cục 2 cột, chưa gán cho bài nào. CSS thân bài viết trong một class riêng cho template mới, nên template V4 không bị ảnh hưởng.
- Tạo một **bài test** trên stag chép đúng nội dung demo trong Figma ("VPS là gì?…") và có đủ mọi component. Bài này dùng để so với Figma (G4) và để kiểm tra tràn ngang trên mobile.
- Script đặt trong page settings của template (`customScriptsBodyFooter`), không dùng element `code` (`bricks_rules.md` §20, §26c).
- Chỉ khi user duyệt mới đổi điều kiện gán sang toàn bộ bài. Template V4 giữ lại để quay về ngay nếu cần.
- **Ưu điểm**: không ảnh hưởng bài đang chạy, quay lại được, so được với Figma.
- **Nhược điểm**: nhiều việc hơn ở bước chuẩn bị (bài test, quét markup).

### B. Sửa thẳng template V4 (275356 / 275381)

- Nhanh hơn, nhưng mọi bài đổi ngay khi lưu.
- Hai template này có nhiều element `code` dựng tay trong builder. Ghi đè JSON qua bridge không xử lý an toàn được các element này (`bricks_rules.md` §20), dễ làm mất script mục lục và đánh giá.
- **Không khuyến nghị.**

### Chọn dạng bảng (dùng chung cho cả A và B)

- CSS tự nhận dạng theo số cột làm mặc định.
- Thêm class để biên tập viên ép dạng khi cần, ví dụ `vnx-table--scroll`.

## 5. Kế hoạch theo phương án A

| Giai đoạn              | Nội dung                                                                                                                                                                                                                                                                                          | Kết quả                                 |
| ------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| **0. Chuẩn bị**  | Quét khoảng 30 bài để thống kê class và block, chốt từng component trong Figma ứng với markup nào. Đọc chi tiết Figma từng phần (`get_design_context` + `get_variable_defs`). Viết `todo/plans/single-post-2026.md` có bảng thông số theo breakpoint. Tạo bài test. | Plan chờ user duyệt                     |
| **1. Khung trang** | Template mới: thanh tiến trình, breadcrumb, H1, cụm tác giả/đánh giá mới, nội dung 852 + cột phải 300 (mục lục dính và bài tiếp theo), cuộn mượt có trừ chiều cao menu (`scroll-margin-top`)                                                                            | Khung trang đạt khi so với Figma       |
| **2. Thân bài**  | CSS cho đoạn văn, heading, danh sách, ảnh, code, FAQ, video; sửa giao diện các GutenBricks block (Key points, VNX Blockquote, Expert Tips, Featured Snippet…)                                                                                                                             | Bài test giống Figma                    |
| **3. Bảng**       | CSS 4 dạng bảng, JS chuyển dòng thành thẻ trên mobile, bảng coupon                                                                                                                                                                                                                         | Đạt cả 3 breakpoint                    |
| **4. Cuối bài**  | Hộp đánh giá, hộp tác giả, bài liên quan, chia sẻ, bình luận (wpDiscuz), modal feedback                                                                                                                                                                                                | Modal hoạt động                        |
| **5. Nghiệm thu** | Tablet và mobile, kiểm tra tràn ngang ở 390px (`validate_mobile_overflow.py`), đối chiếu checklist `800:26577`, thử thêm 3–5 bài cũ thật                                                                                                                                          | Báo cáo, chờ user cho chuyển cả site |

Mỗi phần chạy đủ các gate G1 → G2 → G2.5 → G3 → G4 theo `AGENTS.md` mục 3.

## 6. Cần user quyết định

1. **Phạm vi**: áp dụng cho mọi bài, hay chỉ các bài đang dùng V4? Các template Lập trình, Case Studies, Ebook giữ nguyên hay làm theo luôn?
   Ssinglepost mới này dùng cho bài viết giống với  v4.
2. **Modal feedback lưu vào đâu?** Đề xuất dùng Bricks Form trong popup, bật lưu bài gửi (Save submission), xem được trong wp-admin. Hay đã có hệ thống đánh giá khác cần nối vào?
   Theo cách template model đã làm trước đó
3. **Sao đánh giá trên đầu bài**: giữ kk Star Ratings và chỉ làm lại giao diện, đúng không?
   Bỏ phần vote và comment
4. **Huy hiệu "Đã kiểm duyệt nội dung"**: khi rê chuột thì hiện quy trình kiểm duyệt và reviewer. Thông tin reviewer lấy từ đâu (author meta, ACF hay ghi cố định)?
   Sẽ gắn cứng cố định
5. **Link demo** `blog-vps-2026.kieutrantt08.chatgpt.site`: có dùng làm mẫu cho hiệu ứng (cuộn mục lục, thanh tiến trình) không?
   Có xem hiệu ứng và dùng cho thiết kế hiện tại

Sau khi user chọn phương án và trả lời 5 câu trên, bước tiếp theo là Giai đoạn 0: quét markup và viết plan chi tiết để duyệt trước khi dựng.

## Chú ý:

- Các template được tạo mới không điều chỉnh các template đã có.
- Tên template đặt theo mẫu sau: SinglePost - 2026 - tên template
- Các link không có thì sẽ để "#".
- Các blog gutenberg có thể tìm cách tạo template bằng gutenbricks không khả thi thì css dùng css như "Singlepost - v4".
