# THÔNG TIN THỰC THI (INFOR_TODO.MD)

_Người dùng điền các thông tin thiết kế và yêu cầu vào đây để AI đọc ở đầu mỗi quy trình._

> ⚠️ **Quy tắc ghi nhận**: mọi thông tin yêu cầu Linh đưa trong chat (link Figma từng breakpoint, tên template, số lượng/hành vi, site đích, ràng buộc) AI phải GHI vào file này TRƯỚC khi bắt đầu PLAN, và ghi thêm khi Linh bổ sung/đổi yêu cầu giữa chừng.

---

## 📌 THÔNG TIN THIẾT KẾ & TRANG ĐÍCH

- **Chế độ thiết kế**: figma _(chọn: `figma` hoặc `prompt` — quyết định đọc mục nào bên dưới)_
- **Figma Desktop Node URL**: https://www.figma.com/design/OqSdTqd0ZdwGsUsKKbKPMi/LDP-t%C6%B0-v%E1%BA%A5n-gi%E1%BA%A3i-ph%C3%A1p?node-id=99-6480&m=dev
- **Figma Tablet Node URL**: https://www.figma.com/design/OqSdTqd0ZdwGsUsKKbKPMi/LDP-t%C6%B0-v%E1%BA%A5n-gi%E1%BA%A3i-ph%C3%A1p?node-id=103-6627&m=dev
- **Figma Mobile Node URL**: https://www.figma.com/design/OqSdTqd0ZdwGsUsKKbKPMi/LDP-t%C6%B0-v%E1%BA%A5n-gi%E1%BA%A3i-ph%C3%A1p?node-id=103-9267&m=dev
- **Tên trang / Template (Title)**: LDP Tư Vấn Giải Pháp
- **Loại nội dung**: page (trạng thái bản nháp / draft)
- **Site đích**: vietnix.vn — PRODUCTION (xác nhận bằng get_site_info 2026-12-21, Bricks 1.12.3). Chỉ tạo mới, không sửa page/template có sẵn; backup trước khi ghi; Linh duyệt mọi lần ghi; không purge LiteSpeed; page phải để draft.
- **Yêu cầu bổ sung (Linh nêu trong chat)**: tạo page "LDP Tư Vấn Giải Pháp" (bản nháp), phân tích từ 3 Figma desktop/tablet/mobile ở trên. Ưu tiên ô widget Bricks thay vì _cssCustom (vd. Divider cho đường kẻ); slider dùng key `options`. Kết quả (page ID): 492932 (draft, https://vietnix.vn/?page_id=492932)
- **Kết quả (2026-12-22, Linh duyệt "LDP đã ổn")**: trang nháp 492932; template 492933 Hero, 492934 Khảo sát, 492935 Quy trình, 492936 Năng lực, 492937 Giá trị, 492938 FAQ. 3 form (mã ghim pr2vxe, dm6lm4, svdmr9) lưu Bricks submissions, tệp vào Media; link tệp trong tool Sync Discord & Sheets sửa trên nhánh feat/add-type-file-in-tool-sync-discord của vietnix-center-plugin (chưa commit). Còn: Linh xoá template thừa 492939–492944 và 3 bản ghi "[No name]"; snippet link tệp chưa cài. Tên field: todo/plans/ldp-tu-van-giai-phap-form-fields.md.

---

## ✍️ THIẾT KẾ KHÔNG DÙNG FIGMA (Prompt-based)

_Chỉ điền mục này khi **Chế độ thiết kế = prompt** (không có file Figma, build trực tiếp từ mô tả bên dưới). Bỏ trống nếu dùng Figma. Dán nguyên văn prompt/mô tả thiết kế vào đây — không cần chia field, AI sẽ tự đọc và hỏi lại nếu thiếu thông tin quan trọng (trang cần tạo, section, nội dung...)._

```
```

> 📖 **Đọc `todo/rules/prompt_mode_rules.md` trước khi PLAN** — quy trình + mốc nghiệm thu đầy đủ cho chế độ này.
>
> 💡 Vì không có Figma làm mốc so khớp pixel, gate review cuối sẽ dựa trên: đúng yêu cầu mô tả ở trên + nhất quán giữa các trang + gate kỹ thuật (JSON hợp lệ, không lỗi cắt chữ/line-clamp, không tràn ngang mobile — chạy `validate_mobile_overflow.py --page-id <id> --viewport 390` trên từng page thật trước khi báo DONE, xem `bricks_rules.md` §21/§23) — không có bước "so khớp pixel" như quy trình Figma.

---

## ⚙️ TRẠNG THÁI & HÀNH ĐỘNG HỆ THỐNG

- **Quy trình yêu cầu thực thi**: Wait
- **Trạng thái công việc hiện tại**: Ready
- **Dọn dẹp phiên làm việc cũ (Cleanup)**: yes

> 📖 **Giá trị hợp lệ** (AI chỉ nhận các giá trị này, không suy diễn):
>
> - Quy trình yêu cầu thực thi: `Wait` (chờ, không làm gì) | `Do` (bắt đầu thực thi — user đặt sau khi điền đủ thông tin)
> - Trạng thái công việc hiện tại: `Ready` (sẵn sàng nhận việc) | `Doing` (AI đang thực thi) | `Done` (đã xong, chờ user review) — AI cập nhật, user chỉ đọc
> - Cleanup: `yes` | `no`

> 💡 **Khi Cleanup = yes**: Đọc và thực hiện theo `skills/bricks-skills/CLEANUP.md`
> — Xóa các file output phiên cũ, giữ lại công cụ/kiến thức, sau đó reset file này.

> ⏱️ **Giữ phiên nhanh (user tự gõ — AI không chạy được 2 lệnh này)**:
>
> 1. **Trước khi đặt `Do`**: gõ `/clear` để bắt đầu với context sạch (hội thoại cũ không liên quan làm mọi lượt sau chậm hơn — phiên 2026-11-06 mang theo 88k token thừa).
> 2. **Khi AI xin xác nhận plan**: kiểm tra plan, gõ `/compact` rồi trả lời `Tiếp tục`. Số liệu Figma đã nằm trong file plan nên không mất gì.
>
> Ngoài 2 điểm này **không** `/compact` (nhất là giữa vòng sửa lỗi G4).

---

## 📝 GHI CHÚ THÊM CỦA NGƯỜI DÙNG

_(Nếu có các lưu ý đặc biệt về font chữ, màu sắc, hoặc các yêu cầu logic phức tạp, vui lòng ghi tại đây)
