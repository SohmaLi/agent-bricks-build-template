# ANV_mcp — Figma → Bricks Builder (WordPress) qua MCP

Ngắn có chủ đích. Chi tiết nằm trong `AGENTS.md` (bản đồ) và `todo/rules/` — chỉ đọc file bản đồ chỉ tới khi cần.

## Bắt đầu phiên
1. Đọc `infor_todo.md` (yêu cầu + trạng thái Wait/Do). Chỉ làm khi trạng thái là `Do`. Nếu Linh đưa yêu cầu qua chat (link Figma, tên template, hành vi, site đích, ràng buộc…): GHI đầy đủ vào `infor_todo.md` TRƯỚC khi bắt đầu PLAN, và cập nhật khi Linh đổi/bổ sung yêu cầu; DONE thì ghi kết quả (template ID) vào đó.
2. Nếu việc thuộc master plan nhiều template: đọc `todo/plans/<job>-master (.md)` và CHỈ mục của template mình phụ trách.
3. `get_site_info` để xác nhận site đích và phiên bản Bricks (đừng tin số ghi cứng trong tài liệu).
4. Nạp tài liệu theo nhu cầu, không đọc hết: bảng "Đọc gì" ở `AGENTS.md` §1.

## Lệnh hay dùng (chạy từ thư mục nào cũng được, dạng `python3 todo/scripts/<tên>.py`, dùng `.venv`)
- G1 `scripts/validate_template_json.py` · G2 `validate_css_compiled.py` · G2.5 `validate_section_structure.py`
- G3 `screenshot_templates.py` · diff `diff_screenshots.py` · G4 `validate_g4_preflight.py`
- Mobile `validate_mobile_overflow.py --page-id <id> --viewport 390` (bắt buộc trước DONE) · Font `check_computed_fonts.py --page-id <id> --trigger-forms`
- Kiểm tra tài liệu/script: `check_docs_links.py`, `smoke_test_scripts.py`

## Form Bricks và test an toàn
Mọi form: ghim ID bằng `B.pin_id()`, đặt `submissionFormName`, `name` snake_case duy nhất cho từng field (G1 kiểm). Script Playwright dùng `new_wp_page()` (mặc định chặn gửi form); KHÔNG gửi form thật lên prod khi Linh chưa đồng ý. Phần tử do JS tạo không đặt `font-family` trong CSS: copy computed font; kiểm bằng `check_computed_fonts.py`. Chi tiết: `bricks_rules.md` §36.

## Style: ô widget trước, CSS sau
Thuộc tính widget có ô (chữ, màu, padding, gap, nền, viền) thì dùng ô theo breakpoint. `_cssCustom` chỉ cho thứ không có ô; ghi lý do trong plan; tránh `!important`. Xem `bricks_rules.md` §35. Template đã làm giữ nguyên.

## Quy trình
PLAN → ⏸ Linh duyệt → DO (Skeleton → Content → Styling → Responsive, qua G1→G4) → DONE.
Plan phải có: mục tiêu, ràng buộc, template mẫu để bắt chước, danh sách ID sẽ tạo/sửa, node Figma + token, tiêu chí xong.

Dựng từng section, so và sửa xong mới sang section tiếp; so bằng số đo (bo góc, viền theo cạnh, chữ) chứ không chỉ độ giống ảnh; hành vi hover/chạm không đoán — xem `bricks_rules.md` §37.

## Vùng cấm và đường lui (BẮT BUỘC)
- Site đích có thể là PRODUCTION: mọi lần ghi cần plan đã duyệt. Chỉ TẠO template mới, KHÔNG sửa template có sẵn.
- Backup (`get_template` → `scratch/backup/<id>-<ts>.json`) trước mỗi lần ghi; ghi đường backup vào log plan để hoàn tác.
- KHÔNG purge LiteSpeed; sau khi sửa template block/script dùng chung thì báo Linh tự purge.
- Header/Footer toàn trang và Menu: bỏ qua; có Menu thì gắn `[MENU DETECTED]` chờ duyệt.
- Bí mật (`.env`, `.mcp.json`, `.claude/settings.local.json`): không đọc ra, không in, không commit.
- Không xóa file ngoài danh sách `skills/bricks-skills/CLEANUP.md`.

## Ghi nhận khi thực thi (BẮT BUỘC)
Dữ liệu chung nằm ở `todo/state/` (dùng chung giữa các thread trong 1 job; BỊ RESET ở bước Cleanup — xem `CLEANUP.md`):
- `template_mapping.json`: mỗi template có `template_id`, `status`, `built_by`, `date`, `plan`, `figma_node`, `backup`.
- `build_log.jsonl` qua `python3 todo/scripts/build_log.py add ...`: ghi một dòng khi nhận việc (`claim`), backup, upload, mỗi gate (kèm PASS/FAIL), bỏ template (`trash`). Xem nhanh: `build_log.py status` / `show`.
Thread mới đọc `build_log.py status` để biết template nào đang do ai làm, tới đâu.

## Tiết kiệm token
Mỗi lần gọi công cụ, cả hội thoại bị gửi lại; một kết quả lớn nằm trong context sẽ bị tính lại ở MỌI lần gọi sau. Vì vậy:
- Figma: `get_metadata` một lần cho cả cây rồi quyết định node cần đọc. KHÔNG gọi `get_design_context` cho cả section có phần lặp (nhiều thẻ, nhiều sao, nhiều logo): gọi cho MỘT phần tử đại diện + các khối khác nhau (tiêu đề, khung bao ngoài). Tablet/mobile: chỉ gọi node con khác desktop (bố cục, cỡ chữ), không đọc lại khối giống desktop. Ghi token vào plan ngay để phiên sau không gọi lại. `get_screenshot` chỉ lúc G4.
- Kiểm tra kết nối site: chỉ `get_site_info`. KHÔNG gọi `list_pages`/`list_templates` để thử kết nối; nếu cần liệt kê thì truyền `per_page` nhỏ (1–5) hoặc `search`.
- Ảnh: chạy `diff_screenshots.py` trước; chỉ mở crop vùng lệch, không mở full-page nếu similarity ≥ 95%. Chụp đúng section (clip), không chụp full-page có header/footer.
- Vòng sửa: gộp nhiều phép đo vào một script (kích thước, class, computed style) thay vì mỗi lần một lệnh; chỉ chụp ảnh khi đã đo số liệu xong.
- Plan lớn: tách `<plan>` (token, node, trạng thái) và `<plan>.log` (nhật ký, chỉ đọc khi cần).
- Rules lớn (`bricks_rules.md`): tra mục theo `grep -n '^## '`, đọc đúng mục, không đọc nguyên file.
- Mỗi template/việc lớn = một thread riêng; không gộp kiểm tra hệ thống, đổi site và build vào chung một thread.

## GutenBricks
Phần tử lặp 2+ lần dùng Khung (`gb-inner-blocks`) + Thẻ (`_gb_innerblock_parent`); chỉ làm cứng khi số lượng cố định thật sự. Chi tiết: `bricks_rules.md` §34 và skill `skills/workflows/build-gutenbricks-block`.

## Song song nhiều thread
Một master plan; mỗi thread chỉ build template của mình và chỉ ghi vào mục của mình. Việc ghi dùng chung (CSS template bao ngoài, `template_mapping.json`) làm tuần tự. Skill: `skills/workflows/new-build-thread` (gate: `skills/workflows/run-template-gates`).
