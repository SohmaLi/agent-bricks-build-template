# Master plan — <tên job>

> Mẫu: sao chép sang `todo/plans/<job>-master.md`. Một thread phân tích đầu tiên điền mục 1–3; các thread build chỉ đọc mục 1–2 và mục của template mình.
> Quy tắc: mỗi thread build CHỈ ghi vào hàng/mục của template mình. Việc ghi dùng chung (mục 3) làm tuần tự, không song song.

## 0. Mục tiêu và ràng buộc
- Mục tiêu:
- Site đích / môi trường (prod hay staging):
- Ràng buộc (không sửa template nào, backup, không purge LiteSpeed, cần duyệt gì):
- Template mẫu để bắt chước:
- Tiêu chí xong (gate nào, ngưỡng nào):

## 1. Token và style dùng chung (điền một lần, các thread đọc lại)
| Token | Desktop | Tablet | Mobile |
|---|---|---|---|

## 2. Bảng template (nguồn sự thật)
| # | Tên template | Node Figma (D/T/M) | Loại | Batch | Trạng thái | Thread/phiên phụ trách | Template ID | Ngày | Backup | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|---|
Trạng thái: `todo` → `doing` → `g1` → `g2` → `g4` → `done` | `trashed`.
Batch: nhóm ~3 template chạy song song một lượt.

## 3. Việc ghi dùng chung (tuần tự, một thread điều phối)
- CSS trên template bao ngoài (ID, scope, ai được ghi):
- `template_mapping.json`:
- Page/bài test (ID, ai chèn block vào, backup `post_content`):

## 4. Mục theo template
### <#> <tên template>
- Cấu trúc, token chi tiết theo breakpoint:
- Quyết định (Khung+Thẻ hay cố định, variant…):
- Delta log (ngày, việc, ID tạo/sửa, đường backup, kết quả gate):

## 5. Câu hỏi mở / mặc định đã chọn
