---
name: run-template-gates
description: Chạy chuỗi gate G1→G4 cho MỘT template Bricks đã build (validate JSON, upload, CSS, cấu trúc, chụp, diff, preflight, overflow mobile). Dùng khi build xong một section/template cần nghiệm thu.
---

# Chạy gate cho một template

Chạy bằng `.venv`, từ thư mục nào cũng được (`python3 todo/scripts/<tên>.py`). `<sec>` = key trong `todo/state/template_mapping.json`; chưa có thì thêm mục `{"<sec>": {"template_id": <ID>, "type": "section", "json": "todo/bricks-json/<sec>.json", "status": "doing", "built_by": "<thread>", "date": "<YYYY-MM-DD>"}}` trước khi chạy G2/G3. `<ID>` = template ID.
Sau MỖI bước dưới đây ghi nhật ký: `python3 todo/scripts/build_log.py add --who <thread> --job <job> --key <sec> --action <backup|upload|gate> [--gate G1] --result PASS|FAIL [--template-id <ID>] [--backup <path>]`.

1. **Backup trước khi ghi**: `get_template <ID>` → `scratch/backup/<ID>-<timestamp>.json`; ghi đường backup vào log plan.
2. **G1** `python3 todo/scripts/validate_template_json.py todo/bricks-json/<sec>.json` → sửa tới PASS.
3. **Upload** `set_template_content` với `sync_css=True` (bridge hoặc `lib/bricks_mcp.py`).
4. **G2** `todo/scripts/validate_css_compiled.py --template-id <ID>`; **G2.5** `python3 todo/scripts/validate_section_structure.py <sec> todo/plans/<plan>.md todo/bricks-json/<sec>.json`.
5. **G3** `todo/scripts/screenshot_templates.py --section <sec>` (chụp thẳng template). Block GutenBricks: chèn vào bài nháp test rồi chụp `?p=<id>&preview=true`.
6. **Diff** `todo/scripts/diff_screenshots.py ...` trước. Similarity ≥ 95% thì không cần mở full-page; chỉ xem crop vùng lệch.
7. **G4** `todo/scripts/capture_zoom_evidence.py --template-id <ID> --viewport desktop|mobile --out-dir scratch/g3/zoom` (chạy cho cả hai viewport) → `todo/scripts/validate_g4_preflight.py --zoom-dir ... --diff-report-desktop ... --diff-report-mobile ...`, rồi chấm theo `skills/bricks-skills/review-skill/rubric.md` (≥ 98).
8. **Mobile** `todo/scripts/validate_mobile_overflow.py --page-id <id> --viewport 390` (thêm 768 nếu có tablet).
9. Ghi kết quả gate + ID + backup vào delta log của mục mình trong master plan; cập nhật trạng thái trong bảng template.

Cấm ghi DONE khi G4 preflight hoặc overflow FAIL. Không purge LiteSpeed; sau khi sửa template block thì báo Linh tự purge.
