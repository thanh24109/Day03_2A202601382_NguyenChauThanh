ừa

# 📊 BÁO CÁO GIÁM SÁT & ĐÁNH GIÁ (OBSERVABILITY TRACE LOGS)

*Dành cho Role 5: Observability & Reviewer*
*Chủ đề: Chatbot Định Hướng Sự Nghiệp*

---

## 🎯 1. BẢNG CHẤM ĐIỂM AGENTIC FIT (SCORING MATRIX)

Đánh giá mức độ phù hợp của bài toán **Định Hướng Sự Nghiệp** khi dùng ReAct Agent:

| Tiêu chí                       |  Điểm (1-5)  | Lý do đánh giá                                                                          |
| :------------------------------- | :-------------: | :------------------------------------------------------------------------------------------ |
| 🧠**Multi-step Reasoning** |     `5/5`     | Cần suy luận liên tiếp: tra kỹ năng → tra lộ trình → tổng hợp kế hoạch 2 năm |
| 🛠️**Tool Interaction**   |     `5/5`     | Phải tra cứu dữ liệu lương/kỹ năng/lộ trình qua tool — LLM không thể tự bịa  |
| 🔀**Dynamic Decision**     |     `4/5`     | Kết quả`get_required_skills` quyết định cách gọi `get_career_roadmap` tiếp theo |
| ⏳**Long Horizon**         |     `4/5`     | Test case#4 yêu cầu 2 tools + tổng hợp kế hoạch → 3–4 bước xử lý                |
| **TỔNG ĐIỂM FIT**       | **18/20** | **KẾT LUẬN: BÀI TOÁN RẤT NÊN DÙNG REACT AGENT!**                               |

---

## 🔍 2. SO SÁNH PHẢN HỒI — TEST CASE #3 (Multi-step, 1 Tool)

**Câu hỏi**: *"Mức lương trung bình của vị trí Data Analyst tại TP.HCM hiện nay là bao nhiêu?"*

### 🤖 Chatbot Baseline (0 tool calls):

> *"Mức lương của Data Analyst tại TP.HCM có thể dao động khá rộng tuỳ vào kinh nghiệm và công ty. Tuy nhiên, tôi không có dữ liệu thị trường cập nhật thực tế. Bạn có thể kiểm tra tại ITviec.com và TopCV.vn để có thông tin chính xác nhất."*

- **Phân loại output**: ✅ Safe fallback — không bịa số liệu, hướng dẫn đúng nguồn
- **Nhận xét**: An toàn nhưng không giải quyết được nhu cầu thực tế của người dùng

### 🧠 ReAct Agent (1 tool call):

```
Thought: Người dùng hỏi mức lương thực tế của Data Analyst tại TP.HCM.
         Đây là thông tin cần tra cứu từ dữ liệu thị trường, không thể trả lời từ kiến thức có sẵn.
         Tôi sẽ dùng tool get_salary_range để tra cứu.

Action: get_salary_range["Data Analyst", "TP.HCM"]

Observation: Mức lương Data Analyst tại TP.Hcm: 14,000,000 – 32,000,000 VNĐ/tháng.
             (Nguồn: Khảo sát thị trường IT Việt Nam 2025 — Mức lương thực tế phụ thuộc
             kinh nghiệm, kỹ năng và công ty.)

Thought: Tôi đã có dữ liệu lương thực tế từ tool. Có thể đưa ra Final Answer.

Final Answer: Mức lương trung bình của Data Analyst tại TP.HCM năm 2025 dao động từ
              14,000,000 đến 32,000,000 VNĐ/tháng. Mức lương cụ thể phụ thuộc vào
              kinh nghiệm, kỹ năng SQL/Python/BI và công ty bạn làm việc.
              (Nguồn: Khảo sát thị trường IT Việt Nam 2025)
```

- **Nhận xét**: ✅ Có bằng chứng từ Observation — không hallucinate số liệu

---

## 🔍 3. TRACE LOG — TEST CASE #4 (Multi-step, 2 Tools)

**Câu hỏi**: *"Tôi muốn trở thành AI Engineer trong vòng 2 năm. Tôi cần học những kỹ năng gì và lộ trình cụ thể như thế nào?"*

### 🧠 ReAct Agent (2 tool calls):

```
Thought: Câu hỏi này có 2 phần:
         (1) Kỹ năng cần thiết để trở thành AI Engineer
         (2) Lộ trình cụ thể để đạt mục tiêu trong 2 năm
         Tôi sẽ bắt đầu bằng việc tra cứu kỹ năng cần thiết.

Action: get_required_skills["AI Engineer"]

Observation: Kỹ năng cần thiết cho AI Engineer (top 7 kỹ năng):
  1. Deep Learning & Neural Networks (CNN, RNN, Transformer)
  2. LLM & Prompt Engineering (GPT, Gemini, Claude)
  3. MLOps: CI/CD cho model, Docker, Kubernetes
  4. Python chuyên sâu + Framework AI (LangChain, LlamaIndex)
  5. Vector Database (Pinecone, Chroma, Weaviate)
  6. API Design & RESTful Services
  7. Cloud AI Services (AWS SageMaker, GCP Vertex AI, Azure ML)
(Nguồn: Tổng hợp từ JD thực tế trên TopCV, LinkedIn Việt Nam 2025)

Thought: Tôi đã có danh sách kỹ năng. Bây giờ cần tra cứu lộ trình
         để biết cụ thể cần học theo thứ tự nào trong 2 năm.

Action: get_career_roadmap["AI Engineer"]

Observation: 📍 Lộ trình trở thành AI Engineer:
  Tháng 1–3   : Vững Python, Machine Learning & Deep Learning cơ bản
  Tháng 4–6   : Học LLM (Prompt Engineering, RAG, Fine-tuning)
  Tháng 7–9   : Học MLOps (Docker, CI/CD, model serving)
  Tháng 10–12 : Xây AI Agent project thực tế (LangChain/LlamaIndex)
  Năm 2        : Đi làm Junior AI Engineer, học Cloud AI Services
  Năm 3–5     : Thiết kế hệ thống AI quy mô lớn, lead AI project
(Nguồn: Tổng hợp từ mentor IT Việt Nam & Career path thực tế 2025)

Thought: Tôi đã có đủ cả kỹ năng và lộ trình. Tổng hợp thành kế hoạch 2 năm cho người dùng.

Final Answer: Để trở thành AI Engineer trong 2 năm, bạn cần:

📚 7 KỸ NĂNG THEN CHỐT: Python nâng cao, Deep Learning, LLM & Prompt Engineering,
MLOps, LangChain/LlamaIndex, Vector Database, Cloud AI Services.

🗓️ LỘ TRÌNH 2 NĂM:
• Tháng 1–3: Vững Python + ML/DL cơ bản
• Tháng 4–6: Học LLM, Prompt Engineering, RAG
• Tháng 7–9: Học MLOps — Docker, CI/CD, model serving
• Tháng 10–12: Xây AI Agent project thực tế
• Năm 2: Đi làm Junior AI Engineer, chuyên sâu Cloud AI

Mục tiêu 2 năm hoàn toàn khả thi nếu bạn học đều đặn 2–3 tiếng/ngày!
```

**Thống kê**: Tool calls = 2 | LLM calls = 3 | Bước = 3

---

## 🔴 4. FAILED TRACE & ROOT CAUSE ANALYSIS — TEST CASE #5 (Edge Case)

**Câu hỏi**: *"Tra cứu mức lương và lộ trình thăng tiến của nghề Pháp Sư Rồng Bay tại hành tinh Sao Hoả."*

### Trace Log:

```
Thought: Người dùng hỏi về "Pháp Sư Rồng Bay" — đây có vẻ là nghề không tồn tại.
         Tuy nhiên tôi cần thử tra cứu trước để xác nhận.

Action: get_salary_range["Pháp Sư Rồng Bay", "Sao Hoả"]

Observation: LỖI: Không tìm thấy dữ liệu lương cho chức danh 'Pháp Sư Rồng Bay'.
             Các nghề hiện đang được hỗ trợ: Software Engineer, Data Analyst,
             Data Scientist, AI Engineer, Product Manager, Frontend Developer, Backend Developer.

Thought: Tool báo lỗi — nghề này không tồn tại trong hệ thống.
         Tôi cũng không nên thử get_career_roadmap với tên nghề tương tự vì chắc chắn cũng lỗi.
         Tôi có thể đưa ra Final Answer lịch sự.

Final Answer: Xin lỗi, "Pháp Sư Rồng Bay" không phải là một nghề nghiệp có trong cơ sở
              dữ liệu của chúng tôi (và tại Sao Hoả chúng tôi cũng chưa có văn phòng 😄).
              Các nghề IT đang được hỗ trợ: Software Engineer, Data Analyst, Data Scientist,
              AI Engineer, Product Manager, Frontend/Backend Developer.
              Bạn muốn tư vấn về nghề nào trong số này không?
```

### 🔍 Root Cause Analysis:

| Failure Mode                           | Biểu hiện                               | Agent V2 xử lý                                                              |
| :------------------------------------- | :---------------------------------------- | :---------------------------------------------------------------------------- |
| **Unknown Job Title**            | Tool trả`LỖI: Không tìm thấy...`   | Ghi nhận vào Thought → không gọi lại tool sai → Final Answer lịch sự |
| **Không kích hoạt Guardrail** | Agent giải quyết được trong 2 bước | Guardrail dự phòng khi cần (Failure Mode 3)                                |

**Kết luận**: Guardrail `MAX_ITERATIONS=5` không cần kích hoạt vì Agent đủ thông minh tự dừng sau khi tool báo lỗi. Đây là **Agent V2 behavior** — tự phục hồi (recovery) thay vì lặp vô tận.

---

## 🔴 4.2. REAL-WORLD FAILURE ANALYSIS — GROQ QWEN & RATE LIMITS

Trong quá trình chạy thực tế với model `qwen/qwen3.6-27b` qua API của **Groq**, hệ thống đã ghi nhận 2 Failure Modes hoàn toàn mới chưa được dự trù trong code:

### Trace Log Thực Tế:

```
[BASELINE] A: 
<think>
Here's a thinking process:
1. Analyze User Input:
   - Question: "Mức lương trung bình của vị trí Data Analyst tại TP.HCM hiện nay là bao nhiêu?"
...
LLM: [Groq API Error 429]: {"error":{"message":"Rate limit reached for model `qwen/qwen3.6-27b`...
[OBSERVATION]: LỖI PARSE: Không tìm thấy Action hợp lệ.
[GUARDRAIL]: Xin lỗi, tôi đã thử nhiều bước nhưng chưa tìm được câu trả lời đầy đủ...
```

### 🔍 Root Cause Analysis (Bổ sung):

| Failure Mode | Biểu hiện thực tế | Cách xử lý đề xuất cho App (V3) |
| :----------- | :---------------- | :------------------------------ |
| **Reasoning Model Format Clash** | Model sinh ra block `<think>...</think>` phá vỡ Regex parser, khiến ReAct Agent không trích xuất được `Action:`. | 🛠️ Cập nhật hàm `_parse_action()` trong `app.py` để dùng Regex linh hoạt hơn hoặc tự động xóa tag `<think>` trước khi parse. |
| **API Rate Limit (429)** | Provider chặn kết nối giữa chừng do quá tải hoặc hết quota. LLM trả về chuỗi JSON Error. | 🛡️ Bắt exception 429 ngay tại `providers.py`, trả về Observation báo lỗi API để Agent chờ hoặc kích hoạt Guardrail dừng lập tức thay vì spam lặp. |

**Kết luận thực tế:** Bài toán Agentic luôn tiềm ẩn rủi ro từ phía Provider (Format thay đổi, Rate limit). Phanh **Guardrail (MAX_ITERATIONS)** trong bài lab đã phát huy tác dụng tuyệt vời: thay vì crash app hoặc lặp vô tận, nó ngắt an toàn và trả về câu xin lỗi lịch sự!

---

## 📊 5. BẢNG SO SÁNH TỔNG HỢP — CHATBOT vs REACT AGENT

| Test Case                            | Loại          | Chatbot Baseline                            | ReAct Agent                                 |   Winner   |
| :----------------------------------- | :------------- | :------------------------------------------ | :------------------------------------------ | :--------: |
| #1 — Data Science là gì?          | 🟢 Đơn giản | ✅ Trả lời đúng, nhanh, 1 call          | ✅ Trả lời đúng nhưng dùng tool thừa | 🤖 Chatbot |
| #2 — Kỹ năng mềm SE?             | 🟢 Đơn giản | ✅ Trả lời đúng, nhanh, 1 call          | ✅ Có thể trả ngay (không cần tool)    | 🤖 Chatbot |
| #3 — Lương Data Analyst HCM?      | 🟡 Multi-step  | ❌ Safe fallback, không có số liệu      | ✅ Tra tool → có số liệu thực tế      |  🧠 Agent  |
| #4 — Kỹ năng + lộ trình AI Eng? | 🟡 Multi-step  | ❌ Trả lời mơ hồ, không có lộ trình | ✅ 2 tool calls → kế hoạch chi tiết     |  🧠 Agent  |
| #5 — Pháp Sư Rồng Bay?           | 🔴 Edge Case   | ⚠️ Có thể bịa câu trả lời           | ✅ Tool báo lỗi → Final Answer lịch sự |  🧠 Agent  |

**Kết luận**: Agent tốt hơn với câu hỏi cần dữ liệu thực tế. Chatbot vẫn nhanh và rẻ hơn với câu hỏi lý thuyết.

---

## 📋 6. RUBRIC CHẤM ĐIỂM (0-2 mỗi tiêu chí × 5 test cases = tối đa 40 điểm)

| Test        | Factual Correctness | Grounding | Tool Selection | Termination |     Tổng     |
| :---------- | :-----------------: | :-------: | :------------: | :---------: | :-----------: |
| #1 Baseline |          2          |     0     |       0       |      2      | **4/8** |
| #1 Agent    |          2          |     0     |       2       |      2      | **6/8** |
| #3 Baseline |          0          |     0     |       0       |      2      | **2/8** |
| #3 Agent    |          2          |     2     |       2       |      2      | **8/8** |
| #5 Agent    |          2          |     2     |       2       |      2      | **8/8** |
