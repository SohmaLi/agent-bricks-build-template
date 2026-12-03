# FLOW BẢNG GIÁ (PRICING_FLOW.MD)

Quy trình bắt buộc khi build **bất kỳ section nào có bảng giá / gói dịch vụ / chu kỳ thanh toán** (hosting, VPS, email, server...). Áp dụng cho cả chế độ `figma` lẫn `prompt`. Figma/prompt quyết định **giao diện**. **Số liệu** (gói, giá, chu kỳ, mã giảm, link đăng ký, thông số) lấy từ tool **Service Price Manager** của plugin `vietnix-center` và hiển thị bằng dynamic data của tool. Không gõ giá vào template, không đọc giá từ ảnh Figma, không đọc từ file CSV.

> **Lịch sử (2026-11-26)**: trước đây giá nằm trong file CSV mà widget `vnx-service-price-v2` / `vnx-tab-service-price` đọc. Từ nay **bảng giá mới lấy dữ liệu từ tool Service Price Manager** (quyết định của user). CSV và các widget cũ vẫn còn trên những trang đang chạy, nhưng **không còn là nguồn cho template mới**.

---

## 1. Tool Service Price Manager hoạt động thế nào (đọc từ source plugin, nhánh `stag`)

Source: `~/Documents/vietnix/wordpress/vietnix.vn/wp-content/plugins/vietnix-center-plugin/`, nhánh `origin/stag`. Bản local có thể đang checkout nhánh khác, nên đọc bằng `git show "origin/stag:<path>"`, đừng checkout đè working tree.

| Thành phần | File | Vai trò |
|---|---|---|
| Admin tool | `tools/vietnix-service-price-manager.php` + `views/tools/partials/price_service_manager.php` | Marketing nhập gói, giá theo chu kỳ, badge, chu kỳ/gói phổ biến, thông số. **Chỉ lưu số liệu.** Giao diện do layout Bricks lo. |
| Dữ liệu | `tools/inc/vietnix-service-price/class-price-service-table.php` | Bảng DB `{prefix}manager_price_service` (1 dòng = 1 gói × 1 chu kỳ) + `_info` (tag %, mã giảm, mô tả, thông số theo `pid`). |
| Tích hợp Bricks | `tools/inc/vietnix-service-price/class-service-price-bricks.php` | Query type cho Query Loop, tag `{vnx_sp_*}`, script phụ (copy mã, mở chu kỳ phổ biến, dropdown). |
| REST API | `api/VietnixApi_ServicePrice.php` | `GET /wp-json/vnx_api/service-price` (danh sách) · `GET /wp-json/vnx_api/service-price/{id}` (1 bảng + `bricks` = bảng tra cứu query type + tag kèm giá trị mẫu). Chỉ đọc. Gói đang ẩn không được trả về. |

**Định danh**: id bảng giá = category viết thường không dấu (`MaxSpeed` → `maxspeed`, `VPS LINUX` → `vps-linux`). Id chu kỳ = billingcycle của portal (`monthly`, `quarterly`, `semiannually`, `annually`, `biennially`, `triennially`).

**Trạng thái triển khai (kiểm 2026-11-26)**:
- `stag.vietnix.dev`: route **có**, nhưng trả 403 "IP not allowed" vì máy build chưa được whitelist.
- `vietnix.vn` (production, `.env` hiện tại): route **chưa có** (404 `rest_no_route`), tool chưa deploy.

→ Chỉ build bảng giá trên site **đã có tool**. Template dùng query type `vnxsp_*`, đem lên site chưa có tool sẽ không lặp gì. Nếu `.env` đang trỏ site chưa có tool thì **dừng lại hỏi user** (đổi `WP_URL` + `.mcp.json` sang stag, hay chờ deploy prod). Không tự đổi.

## 2. Cấu hình truy cập API (một lần)

API dùng chung cơ chế xác thực của plugin (`api/register-api.php → authenticate`):
1. IP máy build phải nằm trong **Allow IP** (option `vnx_api_allow_ip`, nhập ở WP Admin → Vietnix Center → Tools → Portal API).
2. Header `api-key` = API key của plugin (cùng trang trên).

Thêm vào `.env` của ANV_mcp (user tự điền, không commit):
```
VNX_API_URL=https://stag.vietnix.dev     # site có bật tool; bỏ trống = dùng WP_URL
VNX_API_KEY=<api key của vietnix-center>
```
**Chưa có API key/IP?** Đọc bằng phiên WP đã đăng nhập (chỉ đọc, admin-ajax `vnx_service_price_tags` + `vnx_price_service_list` của tool): `../.venv/bin/python scripts/service_price.py get <id> --via-admin --out ...`. Output cùng shape chính với API, dùng được cho `--format md` và `check --data`. Đã dùng thật 2026-11-26 trên stag.

Kiểm nhanh: `python3 scripts/service_price.py list`. Script đọc mã lỗi và báo nguyên nhân: 404 là tool chưa deploy hoặc sai id, 403 là IP chưa whitelist, 401 là sai key.

## 3. Flow thực hiện

Chèn vào PLAN/DO hiện có (`AGENTS.md` mục 3). Không thay thế G1–G4.

**P1. Xác định bảng giá** (PLAN). `service_price.py list`, rồi chọn id theo sản phẩm trong yêu cầu/Figma. Không có bảng phù hợp thì **báo user tạo bảng trong tool trước**. Agent không có quyền ghi vào tool và không được tự bịa dữ liệu.

**P2. Lấy dữ liệu** (PLAN). Chạy từ `todo/`:
```bash
python3 scripts/service_price.py get <id> --out ../scratch/pricing/<id>.json
python3 scripts/service_price.py get <id> --format md --out ../scratch/pricing/<id>.md
```
Output gồm chu kỳ (badge, ⭐ phổ biến), gói đang hiện (⭐ phổ biến, pid), giá × chu kỳ, mã giảm, link, thông số, cùng **danh sách query type + tag kèm giá trị mẫu** (`bricks.queries`, `bricks.tags`).

**P3. Ghi vào plan** (PLAN, trước khi xin duyệt). Plan `todo/plans/<page>.md` phải có:
- Id bảng giá, site lấy dữ liệu, ngày lấy, `updated_at` của bảng.
- Bảng dữ liệu (copy từ `<id>.md`). Bảng này dùng để đối chiếu khi review, **không** dùng để chép số vào template.
- Cấu trúc loop (mục 4) và tag dùng cho từng phần tử.
- Khác biệt giữa Figma và dữ liệu tool (số gói, tên, giá...): **tool thắng**. Liệt kê ra để user biết, vì layout phải chịu được số gói/chu kỳ thay đổi.

**P4. Build** (DO, 4 phase `bricks_rules.md` §12). Theo cấu trúc mục 4. **Mọi số liệu là tag `{vnx_sp_*}`**: tên gói, giá, badge, mã, link, thông số. Chữ cố định của layout (vd "Đăng ký ngay", "/tháng") thì gõ thẳng.

**P5. Gate G1.5** (DO, ngay sau G1, trước upload):
```bash
python3 scripts/service_price.py check bricks-json/<sec>.json --data ../scratch/pricing/<id>.json
```
Lỗi (exit 1, cấm DONE):
- tag không tồn tại;
- tag cần gói/dòng mà không nằm trong loop tương ứng (và không có `p=`/`r=`);
- tag nằm ngoài mọi loop `vnxsp_*` mà không có `t=`;
- query type trỏ bảng khác `--data`;
- có `query.objectType` nhưng thiếu `hasLoop`;
- **giá ghi cứng** (số tiền của bảng xuất hiện dạng chữ thường).

Cảnh báo:
- tag giá/link không nằm trong loop Chu kỳ (luôn ra chu kỳ đầu);
- loop Dòng thông tin không nằm trong loop Gói;
- nút `{vnx_sp_link}` thiếu tracking.

**P6. Kiểm trên page thật** (sau upload, ngoài các gate thường lệ `validate_mobile_overflow.py`, `validate_line_clamp.py`):
- Giá trị render khớp bảng `<id>.md`: số card = số gói đang hiện, giá/link đúng chu kỳ. Zoom từng card.
- Chu kỳ phổ biến (⭐) mở sẵn khi tải trang. Click từng tab ngay **lần đầu** (LiteSpeed, §26a).
- Nút copy mã chạy, link nút đúng `pid` + `billingcycle`.

## 4. Dựng bằng element Bricks gốc + Query Loop

> ⚠️ **Chưa verify trên build thật** (viết 2026-11-26 từ source tool + §30). Lần build đầu tiên phải kiểm từng điểm rồi ghi vào mục 6.

**Query Loop** (đã xác nhận shape trong `includes/query.php` 1.12.3: `$element['settings']['query']['objectType']`):
```json
"settings": { "hasLoop": true, "query": { "objectType": "vnxsp_pkg__maxspeed" } }
```
3 kiểu loop mỗi bảng: `vnxsp_pkg__<id>` (Gói, bỏ gói ẩn), `vnxsp_cycle__<id>` (Chu kỳ), `vnxsp_row__<id>` (Dòng thông tin của gói đang lặp). Tag tự lấy gói/chu kỳ/dòng từ loop bao quanh gần nhất. Muốn chỉ định thì dùng tham số: `t=<id>`, `p=<vị trí|id>`, `c=<vị trí|id>`, `r=<vị trí|id>`, `raw` (số không có dấu chấm). Ví dụ: `{vnx_sp_sale:c=2}`, `{vnx_sp_link:t=maxspeed:p=1:c=3}`.

**Cấu trúc khuyến nghị** (khớp các hook script của tool):
```
section
└─ container
   ├─ heading (h2) + mô tả                        ← chữ của layout
   └─ tabs-nested  (§30: khung con + 3 bẫy + vá LiteSpeed)
      ├─ block .tab-menu   [_attributes data-vnx-sp-dropdown nếu cần dropdown mobile]
      │   └─ div .tab-title   LOOP vnxsp_cycle__<id>
      │        _attributes: data-vnx-sp-open-tab = {vnx_sp_cycle_popular}
      │        text {vnx_sp_cycle} · badge {vnx_sp_cycle_badge}
      └─ block .tab-content
          └─ block .tab-pane   LOOP vnxsp_cycle__<id>
              └─ block .pricing-grid
                  └─ block .pricing-card   LOOP vnxsp_pkg__<id>
                       _attributes: data-popular = {vnx_sp_popular}
                     ├─ heading {vnx_sp_name} · text {vnx_sp_description}
                     ├─ giá gốc {vnx_sp_regular} (gạch) · giá {vnx_sp_sale} · tag {vnx_sp_tag}
                     ├─ tạm tính {vnx_sp_total}
                     ├─ mã: {vnx_sp_promo_text} + {vnx_sp_code}  [_attributes data-vnx-sp-copy = {vnx_sp_code}]
                     ├─ block .pricing-specs   LOOP vnxsp_row__<id>
                     │    icon class {vnx_sp_info_icon_class} · {vnx_sp_info} · {vnx_sp_info_extra} · tooltip {vnx_sp_row_desc}
                     └─ button "Đăng ký ngay"  link external = {vnx_sp_link}
```
- **Tab chu kỳ**: tool đã có sẵn script (`printScript`, in ở `wp_footer`, chỉ trên trang có tag `{vnx_sp_*}`). Script mở tab có `data-vnx-sp-open-tab="1"` và set `data-open-tab` *trước* khi Bricks khởi tạo. Vì vậy **không** set cứng `openTab`. Copy mã dùng `data-vnx-sp-copy` (bấm vào thêm class `is-copied` 1,5 giây). Dropdown mobile dùng `data-vnx-sp-dropdown` trên `.tab-menu` + CSS `--vnx-sp-dropdown: 1` ở breakpoint cần dùng (giao diện dropdown do CSS layout tự làm). **Không viết lại các script này**, chỉ gắn attribute.
- **Gói nổi bật / phần trống**: `{vnx_sp_popular}` trả `1` hoặc rỗng. Style card qua `[data-popular="1"]` trong `_cssCustom`. Phần có thể rỗng (giá gốc, tag, mã, mô tả) phải ẩn được khi rỗng (`:empty{display:none}` hoặc `_conditions` dynamic data). Cách nào chạy đúng thì ghi vào mục 6.
- **Script tool bị LiteSpeed hoãn?** Thẻ `<script id="vnx-sp-helpers">` không có `data-no-optimize`. Nếu LiteSpeed hoãn, mở tab phổ biến vẫn có nhánh dự phòng (`window.load` → click). Cần kiểm thực tế cùng 3 bẫy §30.
- **Nút đăng ký, giữ tracking của widget cũ** (listener không nằm trong code plugin, nhiều khả năng ở GTM `GTM-MWQ7DN4`): class `vnx-btn-conversion`, `rel="nofollow"`, `_attributes`: `data-price` = `{vnx_sp_total:raw}`, `data-period` = `{vnx_sp_cycle}`, `data-product-name` = `{vnx_sp_name}`, `data-product-category` (widget cũ lấy tên gói chỉ giữ chữ Latin, tag không làm được; hỏi user giá trị cố định cho từng bảng). Tag trong attribute được tool render qua `bricks/dynamic_data/render_content` (theo comment source). Cần xác nhận trên HTML thật.
- **Đơn vị**: `{vnx_sp_sale}` là giá **mỗi tháng**, `{vnx_sp_total}` là tổng cả chu kỳ (trống thì bằng sale × số tháng). Tag tiền trả số đã format `490.000`, không kèm `đ`. Chữ `đ`, `/tháng` là của layout.

## 5. Khi giá thay đổi

Marketing sửa trong tool. Template **tự cập nhật** khi render, không cần build lại. Sau khi lưu, tool **không tự purge cache**, nên nhắc user xoá cache LiteSpeed của trang. Chỉ build lại khi layout đổi hoặc số chu kỳ/gói vượt quá thiết kế.

## 6. Nhật ký verify (cập nhật sau mỗi lần build bảng giá)

| Ngày | Site / Template | Điểm đã verify / bẫy mới |
|---|---|---|
| 2026-11-26 | — | Shape `hasLoop` + `query.objectType` khớp source Bricks 1.12.3. Route API: stag có (403 IP), prod chưa có (404). Các điểm còn lại ở mục 4 **chưa verify**. |
| 2026-11-26 | stag / template **494678** "LDP - Bảng giá Quản trị v3" (page tạm 494679), build theo flow này | **Đã verify trên trang render thật:** (1) `.tab-title` + `.tab-pane` cùng LOOP `vnxsp_cycle` trong tabs-nested chạy đúng, script `vnx-sp-helpers` của tool mở sẵn chu kỳ phổ biến qua `data-vnx-sp-open-tab`. (2) `_conditions` dynamic_data `empty_not`, `== "1"` và `!= "1"` (khớp cả giá trị rỗng) hoạt động trong loop. (3) Tag trong `_attributes` và `link.url` render đúng (`data-price={vnx_sp_total:raw}` → `14250000`). (4) `div` `tag:custom` + `customTag:i` + `class={vnx_sp_info_icon_class}` hiển thị icon: stag tải sẵn **Font Awesome 6 Pro**, `font-weight:400` cho bản regular giống icon nét mảnh của Figma. (5) CSS của phần trong loop đặt ở `_cssCustom` của section (`#brxe-{section} .class`) ổn định. (6) Chặn toàn bộ JS: fallback CSS `:not(:has(.brx-open))` giữ 1 pane + tô tab đầu. **Bẫy mới:** `.brxe-block` mặc định `flex-direction:column`, nên khối chỉ có `justify-content:center` sẽ không căn giữa ngang, phải ghi `flex-direction:row`. `capture_zoom_evidence.py` nay tự fallback `.brxe-{id}` cho element trong loop. |
| 2026-11-26 | stag / template **493708** (người khác dựng, publish) | Mẫu tham chiếu, chưa tự kiểm render. Pattern dùng: tabs-nested với `.tab-title` + `.tab-pane` đều LOOP `vnxsp_cycle`. Pane chứa LOOP `vnxsp_pkg`, card chứa LOOP `vnxsp_row`. Ẩn/hiện bằng `_conditions` `[[{"key":"dynamic_data","dynamic_data":"{vnx_sp_tag}","compare":"empty_not"}]]` hoặc `"compare":"==","value":"1"`. Icon thông số: `div` `tag:"custom"` + `_attributes` `class={vnx_sp_info_icon_class}`. `service_price.py check` PASS. Lỗi của mẫu cần tránh: mô tả/note gõ cứng text của 1 gói cho mọi gói. |
