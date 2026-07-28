# Template Mẫu — Mỗi Dòng Trong Bảng report.md

## Cú pháp một dòng bảng Role

```markdown
| **Mốc N** | [Nội dung yêu cầu] | [Nội dung cụ thể đã implement] | [icon] [Nhãn] |
```

## Các nhãn trạng thái hợp lệ

| Nhãn | Ý nghĩa | Dùng khi |
|:-----|:--------|:---------|
| `✅ Xong` | Đã hoàn thiện | Nội dung đã được implement đúng yêu cầu |
| `⏳ Chưa làm` | Chưa có nội dung | File chưa được chỉnh sửa / chưa có nội dung |
| `🔄 Chờ Role X` | Phụ thuộc | Cần Role khác hoàn thành trước mới verify được |

## Ví dụ điền đúng

```markdown
| **Mốc 2** | Viết bộ Test Cases (đơn giản + multi-step + bẫy) | 5 test cases: #1–2 LLM only, #3 gọi `get_salary_range`, #4 gọi 2 tools, #5 edge case Guardrail | ✅ Xong |
| **Mốc 1** | Xác định Failure Modes | _(chưa có)_ | ⏳ Chưa làm |
| **Mốc 3** | Kiểm tra Agent qua câu bẫy | Test case #5 thiết kế sẵn, cần Role 4 chạy để verify | 🔄 Chờ Role 4 |
```

## Quy trình cập nhật sau mỗi Role

1. Mở `docs/report.md`
2. Tìm đúng bảng Role vừa hoàn thiện
3. Cập nhật từng dòng Mốc: điền "Nội dung đã làm" + đổi trạng thái
4. Cập nhật bảng **Checklist Artifacts** tương ứng
5. Cập nhật **thanh tiến độ tổng** ở cuối file (tính lại X/16 Mốc)
6. Cập nhật dòng `> 🕐 Cập nhật lần cuối:` với timestamp hiện tại (định dạng: `YYYY-MM-DD HH:mm`)

## Công thức tính tiến độ thanh

```
Role 1: N/3 Mốc  (tổng 3 mốc)
Role 2: N/3 Mốc  (tổng 3 mốc)
Role 3: N/3 Mốc  (tổng 3 mốc)
Role 4: N/3 Mốc  (tổng 3 mốc)
Role 5: N/4 Mốc  (tổng 4 mốc)
TỔNG  : ?/16 Mốc
```

Thanh tiến độ: mỗi `█` = 10% (10 ký tự = 100%)
- 0 mốc  = `░░░░░░░░░░`
- 1/3 mốc = `███░░░░░░░`
- 2/3 mốc = `██████░░░░`
- 3/3 mốc = `██████████`
- 1/4 mốc = `██░░░░░░░░`
- 2/4 mốc = `█████░░░░░`
- 3/4 mốc = `███████░░░`
- 4/4 mốc = `██████████`
