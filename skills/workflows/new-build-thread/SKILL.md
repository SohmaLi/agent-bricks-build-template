---
name: new-build-thread
description: Bắt đầu một thread build cho MỘT template trong master plan nhiều template chạy song song. Dùng khi nhận lệnh "build template X theo master plan".
---

# Thread build song song

1. Đọc `CLAUDE.md`, `infor_todo.md`, rồi `todo/plans/<job>-master (.md)`: chỉ mục 0–1 và MỤC CỦA TEMPLATE MÌNH. Không đọc mục template khác.
2. `python3 todo/scripts/build_log.py status` xem template nào đã có người nhận. `get_site_info` xác nhận site/phiên bản. Kiểm tra bảng template: template mình đang `todo` và chưa có thread khác nhận; ghi tên thread/phiên + ngày + `doing` vào hàng của mình trước khi làm, và `build_log.py add --action claim`.
3. Figma: dùng node + token đã có trong master plan. Chỉ gọi `get_design_context` cho node con còn thiếu; ghi ngay token mới vào mục của mình.
4. Build bằng file riêng (`csb-<n>-<slug>.json`, build script riêng). Không ghi vào file của thread khác.
5. Việc ghi dùng chung (CSS template bao ngoài, `template_mapping.json`, bài test): kiểm tra mục 3 của master plan; chỉ ghi khi tới lượt hoặc khi được giao, backup trước, ghi vào delta log.
6. Chạy skill `run-template-gates` (và `build-gutenbricks-block` nếu là block GB).
7. Xong: cập nhật hàng của mình (ID, trạng thái `done`, ngày, backup) và báo kết quả ngắn. Template bỏ đi → `trashed` kèm lý do, không empty Trash.

Mô hình: một thread phân tích master plan (Opus), các thread build theo batch ~3 (Sonnet).
