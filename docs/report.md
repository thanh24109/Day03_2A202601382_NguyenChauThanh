# 📊 Báo Cáo Tiến Độ Bài Lab 03 — Chatbot vs ReAct Agent

**Đề tài**: Đề tài số 2 — Chatbot Định Hướng Sự Nghiệp  
**Sinh viên**: Nguyễn Châu Thành — MSSV: 2A202601382  
**Môn**: Lab 03 · VinUni AI Codelab × GDGoC

> 🕐 Cập nhật lần cuối: 2026-07-28 23:32

---

## 👤 Role 1 — Product Architect · `config/test_cases.json`

| Mốc | Nội dung yêu cầu | Nội dung đã làm | Trạng thái |
|:----|:----------------|:----------------|:----------:|
| **Mốc 1** | Chọn 1 chủ đề bài toán (cùng nhóm) | Chọn **Đề tài số 2: Chatbot Định Hướng Sự Nghiệp** | ✅ Xong |
| **Mốc 2** | Viết bộ Test Cases vào `config/test_cases.json` (câu đơn giản + multi-step + bẫy) | 5 test cases: #1–2 đơn giản (LLM only), #3 multi-step 1 tool (`get_salary_range`), #4 multi-step 2 tools (`get_required_skills` + `get_career_roadmap`), #5 edge case bẫy Guardrail | ✅ Xong |
| **Mốc 3** | Kiểm tra Agent vượt qua câu bẫy bằng phanh Guardrail | Test case #5 *"nghề Pháp Sư Rồng Bay tại Sao Hoả"* — tool báo lỗi, Guardrail ngắt an toàn | 🔄 Chờ Role 4 |

---

## 👤 Role 2 — Tool Engineer · `src/tools.py`

| Mốc | Nội dung yêu cầu | Nội dung đã làm | Trạng thái |
|:----|:----------------|:----------------|:----------:|
| **Mốc 1** | Liệt kê tên các tools phù hợp chủ đề | 3 tools: `get_salary_range`, `get_required_skills`, `get_career_roadmap` | ✅ Xong |
| **Mốc 2** | Bổ sung Docstring / Mô tả chuẩn cho các hàm | Mỗi hàm có đầy đủ: **Args, Returns, Error Semantics, Examples** | ✅ Xong |
| **Mốc 3** | Khi gặp lỗi → trả về chuỗi thông báo, không crash | Toàn bộ 3 hàm bọc `try/except`; nghề/địa điểm không hợp lệ trả thông báo lỗi thân thiện + gợi ý nghề hợp lệ | ✅ Xong |

---

## 👤 Role 3 — Prompt Engineer · `src/prompts.py`

| Mốc | Nội dung yêu cầu | Nội dung đã làm | Trạng thái |
|:----|:----------------|:----------------|:----------:|
| **Mốc 1** | Xác định các Failure Modes (tool có thể bị lỗi) | 4 Failure Modes được phân tích và ghi chú trong `prompts.py`: Unknown Job Title, Malformed Tool Call, Repeated Action, Unsupported Location | ✅ Xong |
| **Mốc 2** | Soạn `CHATBOT_BASELINE_PROMPT` | Prompt tư vấn sự nghiệp thân thiện, có giới hạn rõ ràng: không bịa số liệu lương, gợi ý ITviec/TopCV khi cần dữ liệu thực tế | ✅ Xong |
| **Mốc 3** | Soạn `REACT_SYSTEM_PROMPT` + đặt `MAX_ITERATIONS` | Prompt ép định dạng `Thought → Action → Final Answer`, liệt kê 3 tools với ví dụ cụ thể, 5 quy tắc Guardrail; `MAX_ITERATIONS = 5`, `GUARDRAIL_FALLBACK_MESSAGE` | ✅ Xong |

---

## 👤 Role 4 — Core Developer / Integrator · `src/app.py`

| Mốc | Nội dung yêu cầu | Nội dung đã làm | Trạng thái |
|:----|:----------------|:----------------|:----------:|
| **Mốc 1** | Chạy `python src/app.py` kiểm tra môi trường | _(chưa có)_ | ⏳ Chưa làm |
| **Mốc 2** | `git pull` → lắp `run_baseline_chatbot()`, chạy thử | _(chưa có)_ | ⏳ Chưa làm |
| **Mốc 3** | `git pull` → lắp vòng lặp ReAct Agent Loop hoàn chỉnh | _(chưa có)_ | ⏳ Chưa làm |

---

## 👤 Role 5 — Observability · `docs/trace_eval.md` + `docs/hybrid_flowchart.mermaid`

| Mốc | Nội dung yêu cầu | Nội dung đã làm | Trạng thái |
|:----|:----------------|:----------------|:----------:|
| **Mốc 1** | Điền Scoring Matrix (4 tiêu chí 1–5 điểm) vào `trace_eval.md` | _(chưa có)_ | ⏳ Chưa làm |
| **Mốc 2** | Ghi phản hồi Chatbot Baseline (hallucination check) | _(chưa có)_ | 🔄 Chờ Role 4 |
| **Mốc 3** | Trích xuất chuỗi `Thought → Action → Observation` | _(chưa có)_ | 🔄 Chờ Role 4 |
| **Mốc 4** | Vẽ Hybrid Flowchart vào `docs/hybrid_flowchart.mermaid` | _(chưa có)_ | ⏳ Chưa làm |

---

## 📦 Checklist Artifacts Nộp Bài

| File | Mô tả | Trạng thái |
|:-----|:------|:----------:|
| `README.md` | Tổng quan kiến trúc | ✅ Có sẵn |
| `docs/PHAN_CONG_CONG_VIEC.md` | Sổ phân công | ✅ Có sẵn |
| `docs/IMPLEMENTATION_PLAN.md` | Kế hoạch triển khai | ✅ Đã tạo |
| `config/test_cases.json` | 5 Test Cases về sự nghiệp | ✅ Hoàn thiện |
| `src/tools.py` | 3 Tools tư vấn nghề nghiệp | ✅ Hoàn thiện |
| `src/prompts.py` | Prompt ReAct & Guardrails | ✅ Hoàn thiện |
| `src/app.py` | ReAct Agent Loop hoàn chỉnh | ⏳ Chưa làm |
| `docs/trace_eval.md` | Báo cáo Trace & Scoring | ⏳ Chưa làm |
| `docs/hybrid_flowchart.mermaid` | Flowchart phân luồng | ⏳ Chưa làm |

---

## 📊 Tiến Độ Tổng

```
Role 1 (test_cases.json) : ██████████  3/3 Mốc ✅  (Mốc 3 chờ Role 4 verify)
Role 2 (tools.py)        : ██████████  3/3 Mốc ✅
Role 3 (prompts.py)      : ██████████  3/3 Mốc ✅
Role 4 (app.py)          : ░░░░░░░░░░  0/3 Mốc ⏳
Role 5 (trace_eval)      : ░░░░░░░░░░  0/4 Mốc ⏳

Tổng: 9/16 Mốc hoàn thành (56.25%)
```
