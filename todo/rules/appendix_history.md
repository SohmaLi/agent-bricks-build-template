# Phụ lục lịch sử (KHÔNG cần đọc khi làm việc thường)

Nội dung chuyển từ `AGENTS.md` (2026-12-18) để giảm token đầu phiên.

## Phiên bản Bricks
- 2026-10-12: site đích (production) chạy Bricks 1.12.3, đúng phiên bản gốc của bộ rules.
- 2026-07-23 (site cũ, Bricks 2.3.9): re-verify xong (`bricks_rules.md` §0). Mọi trap then chốt (`_gap`, `_borderRadius`, `_minWidth`, `_color`, `objectFit`, `%root%`, default width container/block) hành xử y hệt 1.12.3. Khác biệt 2.x duy nhất đã ghi nhận: CSS Bricks nằm trong `@layer bricks`.
- Vẫn sinh JSON shape 1.x; KHÔNG dùng key 2.x-only (`slots`, `styleVariants`, utility classes của Style Manager) cho tới khi có rule verified.

## Flow 1B (SPEC-driven) — đã ngưng (quyết định 2026-07-20)
Flow Figma → `spec.json` → `validate_spec.py` → `spec_to_elements.py` không đáng xây: nút thắt thật là review G4 bằng mắt, không phải bước viết JSON; một compiler spec→JSON tốn công ngang việc AI đọc `bricks_rules.md` rồi viết JSON, lại thêm một tầng code phải bảo trì. Schema IR (`skills/figma-bricks/schema/`) giữ làm tài liệu lịch sử.

Script cố ý KHÔNG xây: `setup_page_with_templates.py`, `upload_assets.py`, `check_assets.py`, `validate_plan_g0.py`, `section_autofix_loop.py`, `sanitize_json_ids.py`, `upload_single_section.py`, `validate_spec.py`, `spec_to_elements.py`, `visual_critic.py`. Việc của chúng (tạo page/template qua MCP, upload ảnh, vòng auto-fix) do agent làm trong phiên; vai trò chống false-PASS của `visual_critic.py` đã do `validate_g4_preflight.py` + `capture_zoom_evidence.py` + rubric HARD GATE thay thế.

Script đã xoá 2026-07-14 (trùng chức năng): `validate_json.py`, `validate_structure.py`, `capture_screenshot.py`. Tài liệu nào còn nhắc là tham chiếu lỗi thời.

## `diff_screenshots.py` (2026-07-20)
G4 trước đây 100% do agent tự nhìn ảnh và tự chấm. Script này thêm một con số khách quan (% pixel lệch + heatmap + top vùng lệch), KHÔNG thay rubric (không hiểu ngữ nghĩa), luôn exit 0.
```bash
python3 scripts/diff_screenshots.py --figma scratch/g3/figma-<sec>-desktop.png \
    --wp scratch/g3/<sec>-desktop.png --out-dir scratch/g3/diff --label <sec>-desktop
# → <label>-report.json (cho validate_g4_preflight.py --diff-report-desktop/-mobile), <label>-heatmap.png
```
Nếu similarity < 90% (`--diff-warn-below`) preflight in cảnh báo kèm toạ độ vùng lệch.

## G3 cho template
`screenshot_templates.py --section <key>` mở thẳng `?post_type=bricks_template&p=<ID>` với phiên admin, ẩn header/footer. KHÔNG tạo page tạm cho từng section (sửa 2026-12-11, `bricks_rules.md` §14). KHÔNG dùng `?bricks_template_preview=<ID>` (query var không tồn tại). Tạo template thủ công qua MCP.

## Mốc thời gian một số script
`rehost_assets.py` (2026-07-23), `validate_mobile_overflow.py` (2026-07-22, sau sự cố layout mobile), `service_price.py` (2026-11-26), `lib/brix.py` (2026-07-22, helper dựng element tree cho chế độ `prompt`), `lib/wp_login.py` hỗ trợ `WP_FIREWALL*`.
