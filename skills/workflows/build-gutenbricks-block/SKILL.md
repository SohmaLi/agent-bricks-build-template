---
name: build-gutenbricks-block
description: Dựng template GutenBricks (block trong bài viết) linh hoạt số phần tử theo mẫu Khung (gb-inner-blocks) + Thẻ. Dùng khi một block có phần tử lặp 2+ lần hoặc cần biên tập viên thêm/bớt.
---

# Build block GutenBricks: Khung + Thẻ

Quy tắc đầy đủ: `todo/rules/bricks_rules.md` §34 (đọc đúng mục, đừng đọc cả file).

## Quyết định cấu trúc
- Phần tử lặp 2+ lần → **Khung** (container `gb-inner-blocks`) + **Thẻ** (template con). Chỉ làm cứng khi số lượng cố định thật sự.
- Khác nhau chỉ về màu/bố cục → dùng **variant** (§34a mục 9), không thêm template.
- Tên: `<Tên dự án> - <Block> - Khung` / `- Thẻ`. Block: `default/gutenb-<post_name>`.

## Các bước
1. Khảo sát site (§34a mục 0): bản GutenBricks, CSS bài của theme, độ rộng cột chữ, template bao nội dung bài.
2. Sinh JSON: root `block` đặt `align-items:stretch` (mặc định `flex-start` làm thẻ không cao bằng nhau). Ảnh/icon: element ảnh bật `_gb_enable_native_editor`; KHÔNG đặt `link` trên ảnh (bọc `block tag:a`).
3. G1 → tạo template qua wp-admin (bridge không tạo được type `gutenbricks_block`) → `set_template_content`. Template settings (`_gb_innerblock_parent`, variant…) ghi qua builder bằng `$_state.templateSettings`.
4. CSS: viết `#brxe-ROOT #brxe-EL` (specificity 2,0,0) để thắng CSS bài của theme; ≤767 là `_cssCustom:mobile_landscape`. Thêm 2 rule cho Khung rỗng (ẩn ngoài bài, khung nét đứt trong editor) §34b mục 7.
5. Test: chèn vào bài nháp, kiểm editor (thêm/xoá thẻ, thẻ không chèn được ngoài khung, placeholder) và frontend. Test editor xong phải kiểm `content.raw` và `/autosaves` (autosave ghi thẳng vào post).
6. Chạy skill `run-template-gates`. Ghi template ID, thread build, ngày vào bảng template trong master plan và `template_mapping.json`.

Nhớ: sửa template GB ảnh hưởng mọi bài đang dùng; so bản live với bản local trước khi upload đè.
