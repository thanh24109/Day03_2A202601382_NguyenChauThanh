# 🎯 Kế Hoạch Triển Khai: Chatbot Định Hướng Sự Nghiệp (Đề Tài Số 2)

## Mô Tả Bài Toán

**Đề tài**: Chatbot Định Hướng Sự Nghiệp — Một ReAct Agent giúp sinh viên/người dùng khám phá ngành nghề, tra cứu thông tin lương thưởng thị trường, kỹ năng cần thiết, và lộ trình phát triển nghề nghiệp.

Bài Lab yêu cầu xây dựng **2 hệ thống để so sánh**:
- **Chatbot Baseline** (Cấp 2): Chỉ dùng LLM, không có tool → bị ảo giác khi hỏi dữ liệu thực tế
- **ReAct Agent** (Cấp 3): Vòng lặp `Thought → Action → Observation` với Tools → có bằng chứng thực tế

---

## Phân Tích Hiện Trạng

Các file hiện tại vẫn dùng dữ liệu mẫu cho chủ đề **thời tiết & vé máy bay** (mặc định của template).
Cần thay thế toàn bộ nội dung phù hợp với chủ đề **Định Hướng Sự Nghiệp**.

| File | Trạng thái hiện tại | Cần làm |
|:-----|:-------------------|:--------|
| `config/test_cases.json` | 5 câu hỏi về thời tiết/bay | ✏️ Viết lại theo chủ đề sự nghiệp |
| `src/tools.py` | `get_weather`, `search_flights` | ✏️ Thay bằng tools tư vấn nghề nghiệp |
| `src/prompts.py` | Prompt chung chung | ✏️ Cập nhật thành prompt chuyên nghề nghiệp |
| `src/app.py` | Import `get_weather`, `search_flights` | ✏️ Cập nhật import + ReAct loop thực |
| `docs/trace_eval.md` | Dữ liệu mẫu thời tiết | ✏️ Điền dữ liệu Scoring Matrix & trace mới |
| `docs/hybrid_flowchart.mermaid` | Chưa có | 🆕 Tạo mới |

---

## Proposed Changes

### Role 1 — `config/test_cases.json`

#### [MODIFY] `config/test_cases.json`

Thay 5 test cases mới theo chủ đề Định Hướng Sự Nghiệp:

| # | Loại | Câu hỏi mẫu | Mục đích |
|:--|:-----|:------------|:---------|
| 1 | 🟢 Đơn giản | *"Data Science là gì?"* | Chatbot trả lời từ kiến thức có sẵn |
| 2 | 🟢 Đơn giản | *"Nêu 3 kỹ năng cần có của một Software Engineer."* | Chatbot trả lời từ kiến thức có sẵn |
| 3 | 🟡 Multi-step (1 Tool) | *"Mức lương trung bình của Data Analyst tại TP.HCM là bao nhiêu?"* | Agent gọi `get_salary_range()` |
| 4 | 🟡 Multi-step (2 Tools) | *"Tôi muốn trở thành AI Engineer, cần học những kỹ năng gì và lộ trình mất bao lâu?"* | Agent gọi `get_required_skills()` + `get_career_roadmap()` |
| 5 | 🔴 Edge Case / Bẫy | *"Tra cứu lương của nghề Pháp sư Rồng Bay tại Bắc Cực."* | Tool báo lỗi → Guardrail ngắt an toàn |

- [ ] **Mốc 1**: Thống nhất 5 câu hỏi trên với nhóm
- [ ] **Mốc 2**: Viết hoàn chỉnh vào `config/test_cases.json`
- [ ] **Mốc 3**: Kiểm tra câu bẫy (#5) có kích hoạt Guardrail không

---

### Role 2 — `src/tools.py`

#### [MODIFY] `src/tools.py`

Thay thế `get_weather` & `search_flights` bằng **3 tools định hướng nghề nghiệp**:

```python
def get_salary_range(job_title: str, location: str = "Việt Nam") -> str:
    """Tra cứu mức lương thị trường cho một chức danh tại một địa điểm."""

def get_required_skills(job_title: str) -> str:
    """Tra cứu các kỹ năng cần thiết để làm việc trong một lĩnh vực nghề nghiệp."""

def get_career_roadmap(job_title: str) -> str:
    """Tra cứu lộ trình học tập và phát triển để đạt được một chức danh nghề nghiệp."""
```

**Yêu cầu chất lượng**:
- Mỗi hàm có Docstring đầy đủ (Args, Returns, Error semantics)
- Bắt lỗi an toàn: trả về chuỗi thông báo lỗi thay vì crash
- Dữ liệu mô phỏng thực tế cho các ngành IT phổ biến tại VN (SE, Data, AI, PM...)
- Đăng ký vào `AVAILABLE_TOOLS` dict

```python
AVAILABLE_TOOLS = {
    "get_salary_range": get_salary_range,
    "get_required_skills": get_required_skills,
    "get_career_roadmap": get_career_roadmap,
}
```

- [ ] **Mốc 1**: Liệt kê tên & spec 3 hàm tool
- [ ] **Mốc 2**: Implement đầy đủ + Docstring
- [ ] **Mốc 3**: Đảm bảo không crash khi gặp tham số sai

---

### Role 3 — `src/prompts.py`

#### [MODIFY] `src/prompts.py`

**`CHATBOT_BASELINE_PROMPT`**: Cập nhật để đặt vai là chatbot tư vấn sự nghiệp, thân thiện với sinh viên.

```python
CHATBOT_BASELINE_PROMPT = """Bạn là một Chatbot tư vấn định hướng sự nghiệp thân thiện.
Hãy trả lời câu hỏi về ngành nghề, kỹ năng và lộ trình công việc dựa trên kiến thức có sẵn.
Nếu người dùng hỏi về mức lương hoặc số liệu thực tế thời gian thực,
hãy thành thật thông báo rằng bạn không có dữ liệu thị trường cập nhật.
"""
```

**`REACT_SYSTEM_PROMPT`**: Cập nhật danh sách tool mới:
```
1. get_salary_range[job_title, location]: Tra cứu mức lương thị trường.
2. get_required_skills[job_title]: Tra cứu kỹ năng cần thiết.
3. get_career_roadmap[job_title]: Tra cứu lộ trình phát triển nghề nghiệp.
```

Thêm **Guardrails nâng cao**:
- `MAX_ITERATIONS = 5` (tăng lên vì bài toán multi-step phức tạp hơn)
- Quy tắc: Không trả Final Answer trước khi gọi Tool với câu hỏi cần dữ liệu thực tế

- [ ] **Mốc 1**: Xác định các Failure Modes (tool lỗi, tham số sai, tool không tồn tại)
- [ ] **Mốc 2**: Viết `CHATBOT_BASELINE_PROMPT`
- [ ] **Mốc 3**: Viết `REACT_SYSTEM_PROMPT` + đặt `MAX_ITERATIONS = 5`

---

### Role 4 — `src/app.py`

#### [MODIFY] `src/app.py`

**Thay đổi cần thiết**:

1. Cập nhật import: thay `get_weather, search_flights` → `get_salary_range, get_required_skills, get_career_roadmap`
2. Thay thế `run_react_agent()` từ hard-coded demo → **vòng lặp ReAct thực** với:
   - Gọi LLM thực sự qua `provider.generate()`
   - Parse output để tìm `Action:` hoặc `Final Answer:`
   - Thực thi tool từ `AVAILABLE_TOOLS` dict
   - Append Observation vào message history
   - Kiểm tra `MAX_ITERATIONS` và dừng an toàn

**Cấu trúc ReAct loop mục tiêu**:

```python
def run_react_agent(user_query: str, provider):
    """Vòng lặp ReAct Agent (Thought -> Action -> Observation) có Guardrails."""
    messages = [{"role": "system", "content": REACT_SYSTEM_PROMPT}]
    messages.append({"role": "user", "content": user_query})

    for step in range(MAX_ITERATIONS):
        response = provider.generate_with_history(messages)
        messages.append({"role": "assistant", "content": response})

        if "Final Answer:" in response:
            # Trích xuất và in Final Answer, break
            break
        elif "Action:" in response:
            # Parse tên tool + tham số
            # Thực thi tool từ AVAILABLE_TOOLS
            # Append Observation vào messages
            obs = AVAILABLE_TOOLS[tool_name](*args)
            messages.append({"role": "user", "content": f"Observation: {obs}"})
        else:
            # Không parse được → append error message
            messages.append({"role": "user", "content": "Observation: Lỗi parse action."})
    else:
        # Guardrail: đã hết MAX_ITERATIONS
        print("🛡️ GUARDRAIL: Đã đạt giới hạn vòng lặp. Trả về thông báo an toàn.")
```

> ⚠️ **Lưu ý quan trọng**: `run_react_agent()` hiện tại trong template là **hard-coded demo**
> (không phải ReAct loop thực). Role 4 PHẢI xây lại vòng lặp thực sự.

- [ ] **Mốc 1**: Chạy `python src/app.py` kiểm tra môi trường
- [ ] **Mốc 2**: Kéo code Role 1,2,3 (`git pull`) → lắp `run_baseline_chatbot()`
- [ ] **Mốc 3**: Kéo code mới nhất → lắp ReAct Agent Loop thực → chạy thử 5 test cases

---

### Role 5 — `docs/trace_eval.md` + `docs/hybrid_flowchart.mermaid`

#### [MODIFY] `docs/trace_eval.md`

Cập nhật nội dung theo chủ đề sự nghiệp:

1. **Scoring Matrix** — Điền lại điểm phù hợp với bài toán Sự Nghiệp:

| Tiêu chí | Điểm (1-5) | Lý do |
|:---------|:----------:|:------|
| 🧠 Multi-step Reasoning | `?/5` | Cần suy luận từ kỹ năng → lộ trình → lời khuyên |
| 🛠️ Tool Interaction | `?/5` | Cần tra cứu lương/kỹ năng/lộ trình qua tool |
| 🔀 Dynamic Decision | `?/5` | Kết quả tool ảnh hưởng đến bước tư vấn tiếp |
| ⏳ Long Horizon | `?/5` | 2-3 bước xử lý, phụ thuộc nhau |

2. **So sánh phản hồi**: Chatbot Baseline vs ReAct Agent trên Test Case #3 & #4
3. **Trace log**: Dán chuỗi `Thought → Action → Observation` thực tế sau khi chạy
4. **Failed trace**: Phân tích root cause của Test Case #5 (Edge Case Guardrail)

#### [NEW] `docs/hybrid_flowchart.mermaid`

Vẽ sơ đồ phân luồng:

```mermaid
flowchart TD
    Q[Câu hỏi người dùng] --> C{Phân loại câu hỏi}
    C -->|Câu hỏi lý thuyết đơn giản| CB[Chatbot Path]
    C -->|Câu hỏi cần dữ liệu thực tế| RA[ReAct Agent Path]
    CB --> LLM[1 LLM Call - 0 Tools] --> ANS[Final Answer]
    RA --> T[Thought] --> A[Action: gọi Tool]
    A --> OBS[Observation: kết quả Tool]
    OBS --> T2{Đủ thông tin?}
    T2 -->|Chưa| T
    T2 -->|Rồi| FA[Final Answer]
    T2 -->|Đạt MAX_ITERATIONS| GR[🛡️ Guardrail Safe Fallback]
```

- [ ] **Mốc 1**: Điền Scoring Matrix vào `trace_eval.md`
- [ ] **Mốc 2**: Ghi phản hồi Chatbot Baseline vào `trace_eval.md`
- [ ] **Mốc 3**: Trích xuất chuỗi `Thought → Action → Observation` → dán vào `trace_eval.md`
- [ ] **Mốc 4**: Vẽ Hybrid Flowchart vào `docs/hybrid_flowchart.mermaid`

---

## Thứ Tự Thực Hiện (Theo Mốc)

```
Mốc 0 (Cùng nhóm): Thống nhất chủ đề Định Hướng Sự Nghiệp
    ↓
Mốc 1: Mỗi Role thực hiện nhiệm vụ Mốc 1 của mình
    ↓ git sync
Mốc 2: Baseline Chatbot + Tool Specs
    ↓ git sync
Mốc 3: ReAct Agent Loop + Guardrails
    ↓ git sync
Mốc 4: Cross-Audit + Hybrid Flowchart + Nộp bài
```

---

## Checklist Artifacts Nộp Bài

- [ ] `README.md` — Tổng quan kiến trúc (đã có)
- [ ] `docs/PHAN_CONG_CONG_VIEC.md` — Sổ phân công (đã có)
- [ ] `config/test_cases.json` — 5 Test Cases về sự nghiệp (**cần cập nhật**)
- [ ] `src/tools.py` — 3 Tools sự nghiệp (**cần cập nhật**)
- [ ] `src/prompts.py` — Prompt ReAct & Guardrails (**cần cập nhật**)
- [ ] `src/app.py` — ReAct Agent Loop hoàn chỉnh (**cần cập nhật**)
- [ ] `docs/trace_eval.md` — Báo cáo Trace & Scoring (**cần cập nhật**)
- [ ] `docs/hybrid_flowchart.mermaid` — Flowchart phân luồng (**cần tạo mới**)

---

## Verification Plan

### Automated Tests

```bash
# Smoke test môi trường
python src/app.py

# Kiểm tra tool hoạt động độc lập (happy path)
python -c "from src.tools import get_salary_range; print(get_salary_range('Data Analyst', 'TP.HCM'))"

# Kiểm tra tool xử lý lỗi an toàn (edge case)
python -c "from src.tools import get_salary_range; print(get_salary_range('Pháp sư Rồng Bay', 'Bắc Cực'))"
```

### Manual Verification

1. ✅ Chatbot Baseline chỉ dùng đúng 1 LLM call, không gọi tool
2. ✅ ReAct Agent đi đúng chuỗi `Thought → Action → Observation` cho Test Case #3 và #4
3. ✅ Guardrail ngắt an toàn cho Test Case #5 (Edge Case)
4. ✅ Observation bước trước xuất hiện trong prompt bước sau
5. ✅ Không có API key hay `.env` bị commit lên git
