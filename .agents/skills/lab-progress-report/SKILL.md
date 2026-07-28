v



---
name: lab-progress-report
description: >
  Skill dùng để cập nhật báo cáo tiến độ bài lab vào file docs/report.md.
  Được kích hoạt sau mỗi lần hoàn thiện một Role (1–5) trong bài Lab 03.
  Skill sẽ đọc trạng thái hiện tại từ các file dự án và cập nhật bảng
  báo cáo theo mốc vào đúng vị trí trong report.md.
---
# Skill: lab-progress-report

## Mục đích

Sau mỗi lần hoàn thiện một Role, cập nhật file `docs/report.md` trong dự án với:

- Trạng thái ✅/⏳ cho từng Mốc của từng Role
- Timestamp cập nhật
- Ghi chú nội dung đã làm

## Quy tắc cập nhật

1. **Đọc trạng thái thực tế** từ các file dự án trước khi báo cáo:

   - `config/test_cases.json` → Role 1
   - `src/tools.py` → Role 2
   - `src/prompts.py` → Role 3
   - `src/app.py` → Role 4
   - `docs/trace_eval.md` + `docs/hybrid_flowchart.mermaid` → Role 5
2. **Cập nhật bảng trạng thái** theo mẫu trong `docs/report.md`:

   - Dùng `✅ Xong` khi nội dung đã được implement đúng yêu cầu
   - Dùng `⏳ Chưa làm` khi chưa có nội dung
   - Dùng `🔄 Chờ Role X` khi phụ thuộc Role khác hoàn thành trước
3. **Luôn cập nhật dòng** `> 🕐 Cập nhật lần cuối:` với thời gian hiện tại.
4. **Cập nhật thanh tiến độ tổng** ở cuối file.
5. **Không xóa lịch sử** — chỉ cập nhật trạng thái, không xóa nội dung cũ.

## Định dạng báo cáo Role (dùng khi điền vào bảng)

```
| Mốc X | [Nội dung yêu cầu từ PHAN_CONG_CONG_VIEC.md] | [Nội dung cụ thể đã làm] | ✅/⏳ |
```

## Tham chiếu file checklist gốc

Nguồn sự thật cho từng Mốc của từng Role:
`docs/PHAN_CONG_CONG_VIEC.md`
