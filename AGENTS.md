# AGENTS.md — Bản đồ hệ thống ANV_mcp

> Hệ thống chuyển **Figma → Bricks Builder** (WordPress) qua MCP. Quy tắc phiên và vùng cấm: xem `CLAUDE.md` (đọc trước).
> Phiên bản Bricks và site đích: đọc từ `get_site_info` đầu phiên, đừng tin số ghi cứng. Site đích chỉ đọc từ `.env` (`WP_URL`).
> Lịch sử quyết định, ghi chú Bricks 2.x, script cố ý không xây: `todo/rules/appendix_history.md` (không cần đọc khi làm việc thường).

---

## 1. Đọc gì (chỉ đọc đúng dòng cần)

| Cần biết | Đọc file |
|----------|----------|
| Nhiệm vụ phiên (Figma URL, Title, trạng thái) | `infor_todo.md` ← entry point |
| Master plan nhiều template + mục của mình | `todo/plans/<job>-master (.md)` (mẫu: `todo/templates/master-plan.md`) |
| Pipeline PLAN→DO→DONE | Mục 3 bên dưới |
| DOM, naming, cleanup, session | `todo/rules/general_rules.md` |
| Shape JSON Bricks, build theo phase, bẫy CSS | `todo/rules/bricks_rules.md` (lớn: `grep -n '^## '` rồi đọc đúng mục) |
| Figma Auto Layout → CSS/Bricks | `todo/rules/figma_rules.md` |
| Chế độ `prompt` (không Figma) | `todo/rules/prompt_mode_rules.md` |
| Bảng giá/gói/chu kỳ | `todo/rules/pricing_flow.md` |
| GutenBricks (block trong bài viết) | `bricks_rules.md` §34 + skill `skills/workflows/build-gutenbricks-block` |
| LiteSpeed/cache | `bricks_rules.md` §26 (bảng quy tắc ngắn: mục 6 dưới) |
| Đọc Figma qua MCP | `skills/figma-skills/SKILL.md` |
| Element/control keys Bricks | `skills/bricks-skills/SKILL.md` + `references/` |
| Chấm điểm G4 (≥98đ) | `skills/bricks-skills/review-skill/rubric.md` |
| Lỗi thường gặp | `skills/TROUBLESHOOTING.md` |
| Form Bricks / tệp đính kèm / tool Sync Discord / test không gửi thật | `bricks_rules.md` §36 |
| Trạng thái template, ai build, nhật ký gate | `todo/state/template_mapping.json` + `python3 todo/scripts/build_log.py status` |
| Mẫu Playwright cho script tạm | `todo/rules/playwright_pattern.md` |

> `skills/**/SKILL.md` là định dạng Claude Code; Cursor không tự nạp, phải chủ động đọc.

---

## 2. Quy tắc vàng

- **Element ID** khớp `^[a-z0-9]{6}$`, duy nhất; `parent`/`children` ràng buộc 2 chiều.
- **Đơn vị `px`** là chủ đạo (giữ nguyên từ Figma); tỷ lệ dùng `%`. Giá trị luôn là chuỗi kèm đơn vị.
- **Ảnh**: lúc build dùng URL Figma cache (`localhost:3845/assets/...`), KHÔNG dùng WP media ID trần. Trước khi công bố cho khách: `rehost_assets.py --apply` rồi re-upload JSON.
- **DOM phẳng, ngữ nghĩa**: `section > container > block/element`; 1 `<h1>`/trang; không lồng `section`.
- **Header/Footer toàn trang**: bỏ qua. Menu: cần duyệt (`[MENU DETECTED]`).
- **Form Bricks**: ghim ID form bằng `B.pin_id()`, `submissionFormName` + `name` field duy nhất; script test luôn chặn gửi form (`new_wp_page` mặc định), không gửi thật lên prod khi chưa được Linh đồng ý (`bricks_rules.md` §36).
- **Ưu tiên ô cài đặt widget**; `_cssCustom` chỉ cho thứ không có ô, mỗi khối ghi lý do (`bricks_rules.md` §35). Template đã làm chưa cần sửa.
- **Global Classes** cho style lặp; chỉ dùng CSS variable đã có trên site.
- **Sửa lệch ở G4**: sửa trực tiếp `bricks-json/<sec>.json` theo delta rồi re-upload.
- **`sync_css=True`** sau mỗi upload (site dùng External CSS files).
- Style bị đè "vô cớ" trên Bricks 2.x → nghi `@layer` (`bricks_rules.md` §0).

---

## 3. Luồng thực thi

```
PLAN ──⏸ Linh duyệt──▶ DO (từng section, 4 phase) ──▶ DONE
```

- **PLAN**: đọc `infor_todo.md` (nếu yêu cầu được đưa qua chat thì ghi vào đó TRƯỚC khi PLAN) → quét Figma (`get_metadata`) → viết plan (mẫu có mục: mục tiêu, ràng buộc, template mẫu, ID sẽ tạo/sửa, node + token, tiêu chí xong) → tạo 1 page thật (draft) + 1 template mỗi section. Không tạo page tạm cho từng section (`bricks_rules.md` §14).
- **Context**: user gõ `/clear` trước khi đặt `Do`; sau khi duyệt plan gõ `/compact` rồi `Tiếp tục`. Plan phải đủ bảng token theo breakpoint, cấu trúc element, node Figma để đọc lại sau compact. Không `/compact` giữa vòng sửa G4. Phát hiện mới ghi ngay vào delta log.
- **DO** (mỗi section): đọc sâu Figma (`get_design_context` + `get_variable_defs`), ghi số liệu vào plan; build 4 phase **Skeleton → Content → Styling → Responsive** qua gate:
  - **G1** `validate_template_json.py` → (G1.5 `service_price.py check` nếu có bảng giá) → Upload `set_template_content` (sync_css) → **G2** `validate_css_compiled.py`
  - **G2.5** `validate_section_structure.py` → **G3** `screenshot_templates.py` → **G4** theo `rubric.md` (≥98%)
  - **G4 preflight** `validate_g4_preflight.py` PASS trước khi tuyên bố ≥98%; zoom-checklist bắt buộc (`capture_zoom_evidence.py`). Chạy `diff_screenshots.py` trước và truyền `--diff-report-*`.
  - Sau khi assemble page thật: `validate_mobile_overflow.py --page-id <id> --viewport 390` (mọi chế độ).
- **DONE**: chụp full-page, báo %, cập nhật `infor_todo.md`. Cấm ghi DONE nếu G4 preflight FAIL (chế độ `figma`) hoặc overflow FAIL.
- **Chế độ `prompt`**: không G4/diff; mốc nghiệm thu là checklist trong plan đã duyệt (`prompt_mode_rules.md`). Cấm viết số kiểu "98%".
- **Trước khi bàn giao cho khách**: `rehost_assets.py --apply` → re-upload → chụp xác nhận.

---

## 4. Kết nối & cấu hình

- **`.env`**: `WP_URL`, `WP_USER`, `WP_PASS`, `BRICKS_MCP_URL`, `BRICKS_MCP_TOKEN`, `FIGMA_ACCESS_TOKEN`, `FIGMA_FILE_KEY` (tùy chọn); site có lớp bảo vệ login: `WP_FIREWALL`, `WP_FIREWALL_USER`, `WP_FIREWALL_PASS`. Đổi site chỉ cần đổi `.env` (+ `.mcp.json`).
- **Đổi site giữa phiên**: MCP client chỉ nạp `.mcp.json` lúc mở phiên; trong phiên đó dùng client Python `lib/bricks_mcp.py`.
- **bricks-mcp**: plugin `plugins/bricks-mcp-bridge/` (Active, ≥ 1.3.0 để có `upload_media`). Token đổi tại WP Admin → Bricks MCP Bridge, sau đó cập nhật `.env` + `.mcp.json`.
- **Figma MCP**: cần Figma Desktop mở trên máy build (ảnh serve tại `localhost:3845`).
- **Screenshot**: Playwright trong `.venv`, login WP tự động, phiên lưu ở `scratch/.wp_session/` (6h). Script Playwright tạm tự viết: theo `todo/rules/playwright_pattern.md` (1 browser cho mọi viewport, không `wait_for_timeout` cố định).
- **Chạy script từ thư mục nào cũng được** (đường dẫn mapping tính theo vị trí file); khuyến nghị `python3 todo/scripts/<tên>.py` từ gốc repo.

---

## 5. Công cụ (`todo/scripts/`)

Gate: `validate_template_json.py` (G1) · `validate_css_compiled.py` (G2) · `validate_section_structure.py` (G2.5) · `screenshot_templates.py` (G3) · `validate_g4_preflight.py` + `capture_zoom_evidence.py` (G4) · `diff_screenshots.py` (tín hiệu diff, không hard-block) · `review_gates.py` (chạy gộp G1+G2+G2.5) · `validate_mobile_overflow.py` · `validate_line_clamp.py`
Dữ liệu/tài nguyên: `rehost_assets.py` · `service_price.py` (`list`/`get`/`check`, cần `VNX_API_KEY`) · `upload_section.py`
Figma: `inspect_figma_nodes.py` · `inspect_figma_children.py` · `dump_figma_spacings.py` (nhận `--file-key`/`--node` hoặc `FIGMA_FILE_KEY`)
Bảo trì: `build_log.py` (nhật ký thực thi + trạng thái) · `check_docs_links.py` (sau mỗi lần dọn/đổi tên) · `smoke_test_scripts.py` · `generate_random_id.py`
Thư viện: `lib/bricks_mcp.py` · `lib/wp_login.py` · `lib/brix.py`

Luồng trực tiếp là chuẩn duy nhất (sinh JSON theo `bricks_rules.md`, không có tầng spec trung gian). Chi tiết: `appendix_history.md`.

---

## 6. LiteSpeed Cache — quy tắc ngắn

| Việc | Quy tắc |
|------|---------|
| Purge | KHÔNG tự purge. Sau khi sửa template block/script dùng chung: báo Linh tự purge. |
| Test | Luôn test lúc đã đăng nhập; kiểm tra thêm bằng phiên ẩn danh nếu cần xem HTML cache. |
| JS | LiteSpeed hoãn JS → click đầu mất; tương tác quan trọng dùng listener ủy quyền trong script `data-no-optimize` (§26a). |
| Font | Thẻ Google Fonts bị gỡ → self-host (§26b); kiểm bằng so bề rộng với `serif`, không dùng `document.fonts.check`. |
| Script đi kèm template | Đặt ở `customScriptsBodyFooter`, không đặt ở `customScriptsHeader` (§26c). |

---

## 7. Cleanup

Khi `infor_todo.md` có `Cleanup: yes` → theo `skills/bricks-skills/CLEANUP.md`: chỉ xóa output phiên (`todo/plans/*`, `todo/bricks-json/*`, `scratch/*`); giữ `todo/rules/`, `skills/`, `plugins/`, công cụ chung; rồi reset `infor_todo.md`.
