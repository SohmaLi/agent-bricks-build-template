# Lưu trữ — SinglePost 2026 (Blog-2026)

Lưu ngày 2026-12-15 để chuyển sang thiết kế khác. Thư mục này nằm ngoài phạm vi Cleanup (`skills/bricks-skills/CLEANUP.md`) và được commit vào git — **không xoá khi dọn phiên**.

## Nguồn thiết kế

- Figma file `p1CtXcV3TbVsq2coC3l6ix` (Blog-2026)
  - 191-5601: layout single post (phân tích trong `vison.md`)
  - 800-26577: checklist component blog
  - 881-38264: layout scroll / mục lục dính
  - 1470-45971: nội dung bài mẫu

## Có gì trong thư mục

| Đường dẫn | Nội dung |
|---|---|
| `vison.md` | Phân tích yêu cầu Figma 191-5601 (bản gốc vẫn ở thư mục gốc dự án) |
| `plan/single-post-2026.md` | Plan đầy đủ + delta log mọi lần sửa (đọc phần cuối để biết trạng thái mới nhất) |
| `plan/template_mapping.json` | key → template ID → file JSON |
| `bricks-json/sp26-*.json` | JSON Bricks đã upload lần cuối của từng template |
| `scripts/` | Bản sao `scratch/sp2026/` (script dựng template, probe, map ký code, rehost map) |
| `scripts/prod/backup_*.json` | Bản sao lưu template prod trước mỗi lần sửa — dùng để khôi phục |
| `scripts/prod/p454970/` | Bản sao lưu bài 454970 trước khi gắn nội dung |

Không lưu: ảnh chụp kiểm tra, file `.bak` của script, và các file dump Figma > 1 MB (`audit/designs_full.json`, `figrest/nodes.json`, `figrest/promo_nodes.json`, `post2/figma_1470_45971.json`, `p0/dl/app.js`, `p0/demo.html`) — lấy lại được từ Figma/site khi cần.

## Template trên prod vietnix.vn

| Template | ID |
|---|---|
| shell | 492478 |
| header | 492479 |
| body | 492480 |
| sidebar (mục lục) | 492481 |
| related | 492482 |
| popup-rate | 492483 |
| popup-thanks | 492484 |
| GB Quảng cáo dịch vụ | 492485 |
| GB Banner CTA | 492487 |
| GB Thông tin liên hệ | 492489 |
| Bài nháp gắn điều kiện | post 454970 |

Bản stag (stag.vietnix.dev) cũ hơn prod: chưa có các sửa sapo/selector expert, list spacing, kích thước ảnh, mục lục active đúng mục.

## Cách quay lại làm tiếp

1. Chép script về chỗ cũ (script dùng đường dẫn `scratch/sp2026/` và `todo/bricks-json/`, `todo/plans/`):
   ```bash
   mkdir -p scratch/sp2026 todo/bricks-json todo/plans
   rsync -a archive/single-post-2026/scripts/ scratch/sp2026/
   cp archive/single-post-2026/bricks-json/*.json todo/bricks-json/
   cp archive/single-post-2026/plan/* todo/plans/
   ```
2. Kiểm tra `.env` / `.mcp.json` trỏ đúng site (prod vietnix.vn hoặc stag); `sp26site.py` tự chọn map ảnh/ký code theo host.
3. Đọc phần cuối `plan/single-post-2026.md` (delta log) trước khi sửa.
4. Build: `cd todo && ../.venv/bin/python ../scratch/sp2026/build_<x>.py` → G1 `scripts/validate_template_json.py` → upload qua `lib.bricks_mcp.set_template_content(tid, els, sync_css=True)`.
5. Prod = mọi thao tác ghi cần user duyệt; sao lưu template trước khi sửa; không tự purge LiteSpeed (nhắc user purge + Cmd+Shift+R).

## Việc còn treo (chờ user quyết)

- Tiêu đề cố định "Example Block" + đường kẻ bằng CSS.
- Có xoá `vnx/note-block` bị trùng trong bài 454970 không.
- Tag pill trong template body.
- GB Process Overview.
- JS sửa lỗi editor GutenBricks cài toàn site (cần duyệt).
- Đóng gói script vào git theo cấu hình từng site.
- Cập nhật bản stag (sapo/selector, selector expert theo cấu trúc, fix mục lục offsetTop) — cần đổi `.env` về stag.
