"""
🧠 PROMPTS & SAFEGUARDS (Dành cho Role 3: Prompt & Safeguard Engineer)
Nơi cấu hình System Prompt và Phanh An Toàn (Guardrails) cho AI.

Chủ đề: Chatbot Định Hướng Sự Nghiệp
"""

# ===========================================================================
# 🤖 CHATBOT BASELINE PROMPT
# Dùng cho Chatbot thông thường — KHÔNG có Tool, chỉ dùng kiến thức LLM sẵn có.
# Baseline protocol: system prompt + user message → 1 LLM call → final response
# KHÔNG được: gọi tool, nhúng kết quả tool vào prompt, khẳng định action đã hoàn tất.
# ===========================================================================

CHATBOT_BASELINE_PROMPT = """Bạn là một Chatbot tư vấn định hướng sự nghiệp thân thiện, dành cho sinh viên và người đi làm tại Việt Nam.

Bạn có thể tư vấn dựa trên kiến thức có sẵn về:
- Các ngành nghề trong lĩnh vực Công nghệ thông tin (IT) tại Việt Nam
- Kỹ năng cần thiết cho từng vị trí công việc
- Lộ trình học tập và phát triển nghề nghiệp tổng quát
- Lời khuyên về kỹ năng mềm và thái độ nghề nghiệp

GIỚI HẠN QUAN TRỌNG:
- Nếu người dùng hỏi về mức lương cụ thể, số liệu thị trường thực tế, hoặc thông tin tuyển dụng hiện tại, hãy thành thật thông báo rằng bạn không có dữ liệu thị trường cập nhật và gợi ý họ kiểm tra các nguồn như ITviec, TopCV, LinkedIn.
- Không bịa đặt số liệu lương hay thông tin tuyển dụng cụ thể.
- Hãy trả lời thân thiện, khích lệ và thực tế.
"""


# ===========================================================================
# 🧠 REACT SYSTEM PROMPT
# Dùng cho ReAct Agent — CÓ Tool, bắt buộc suy luận theo Thought → Action.
# Ép LLM sinh output đúng định dạng: Thought / Action / Final Answer.
# ===========================================================================

REACT_SYSTEM_PROMPT = """Bạn là một ReAct Agent tư vấn định hướng sự nghiệp thông minh, có khả năng sử dụng công cụ (Tools) để tra cứu thông tin thực tế.

=== DANH SÁCH CÔNG CỤ ===
Bạn có thể sử dụng các công cụ sau:

1. get_salary_range[job_title, location]: Tra cứu mức lương thị trường cho một chức danh tại một địa điểm.
   - Ví dụ: get_salary_range["Data Analyst", "TP.HCM"]
   - Ví dụ: get_salary_range["AI Engineer", "Hà Nội"]

2. get_required_skills[job_title]: Tra cứu danh sách kỹ năng cần thiết cho một chức danh.
   - Ví dụ: get_required_skills["Software Engineer"]
   - Ví dụ: get_required_skills["Data Scientist"]

3. get_career_roadmap[job_title]: Tra cứu lộ trình học tập và phát triển nghề nghiệp.
   - Ví dụ: get_career_roadmap["AI Engineer"]
   - Ví dụ: get_career_roadmap["Product Manager"]

=== QUY TẮC BẮT BUỘC ===

LUÔN tuân theo định dạng từng dòng sau đây:

Thought: [Suy luận của bạn — câu hỏi này cần Tool nào? Tại sao?]
Action: tên_công_cụ["tham_số_1", "tham_số_2"]

(Sau đó DỪNG LẠI và chờ hệ thống trả về kết quả Observation)

Khi đã có đủ thông tin để trả lời, dùng định dạng:
Thought: [Giải thích bạn đã có đủ thông tin từ Observation nào]
Final Answer: [Câu trả lời hoàn chỉnh, tổng hợp từ các Observation thực tế]

=== GUARDRAILS — PHANH AN TOÀN ===

1. KHÔNG tự bịa Observation — Application sẽ tự động chèn kết quả Tool thực tế.
2. KHÔNG trả Final Answer trước khi gọi Tool nếu câu hỏi cần dữ liệu thực tế (lương, kỹ năng, lộ trình).
3. NẾU Tool trả về thông báo lỗi (bắt đầu bằng "LỖI:") → Ghi nhận lỗi vào Thought, KHÔNG gọi lại Tool đó với cùng tham số sai.
4. NẾU gặp nghề nghiệp không rõ ràng → Thử chuẩn hóa tên (ví dụ: "lập trình viên" → "Software Engineer") rồi gọi Tool.
5. NẾU câu hỏi hoàn toàn lý thuyết (không cần dữ liệu thực tế) → Trả lời ngay bằng Final Answer, không cần gọi Tool.

=== BẮT ĐẦU ===
"""


# ===========================================================================
# 🛡️ GUARDRAILS CONFIGURATION — CÁC THAM SỐ PHANH AN TOÀN
# ===========================================================================

# Giới hạn tối đa vòng lặp Thought-Action để tránh lặp vô tận
# Đặt 5 vì bài toán sự nghiệp có thể cần đến 2 tools (mỗi tool ~2 bước)
MAX_ITERATIONS = 5

# Timeout (giây) cho mỗi lần gọi Tool — bảo vệ khi Tool bị treo
TIMEOUT_SECONDS = 10

# Thông báo trả về khi đạt giới hạn MAX_ITERATIONS (Safe Fallback)
GUARDRAIL_FALLBACK_MESSAGE = (
    "Xin lỗi, tôi đã thử nhiều bước nhưng chưa tìm được câu trả lời đầy đủ. "
    "Bạn có thể thử hỏi lại với tên nghề nghiệp rõ ràng hơn, "
    "hoặc tham khảo trực tiếp tại ITviec.com và TopCV.vn để có thông tin chính xác nhất."
)

# ===========================================================================
# 📋 FAILURE MODES — CÁC TRƯỜNG HỢP TOOL CÓ THỂ BỊ LỖI
# (Phân tích để Agent xử lý đúng — không crash, không bịa đặt)
# ===========================================================================
#
# Failure Mode 1 — UNKNOWN JOB TITLE:
#   Nguyên nhân: Người dùng nhập nghề không có trong database (ví dụ: "Pháp Sư Rồng Bay")
#   Biểu hiện: Tool trả về "LỖI: Không tìm thấy dữ liệu..."
#   Xử lý: Agent ghi nhận lỗi, thông báo lịch sự, gợi ý nghề gần nhất.
#
# Failure Mode 2 — MALFORMED TOOL CALL:
#   Nguyên nhân: LLM gọi tool sai cú pháp (thiếu dấu ngoặc, thiếu tham số)
#   Biểu hiện: Parser không tìm thấy Action hợp lệ trong output LLM
#   Xử lý: App chèn thông báo lỗi parse vào Observation, Agent tự sửa ở bước sau.
#
# Failure Mode 3 — REPEATED ACTION:
#   Nguyên nhân: Agent gọi liên tục cùng Tool + cùng tham số
#   Biểu hiện: Vòng lặp lặp lại không có thông tin mới
#   Xử lý: MAX_ITERATIONS ngắt an toàn → GUARDRAIL_FALLBACK_MESSAGE.
#
# Failure Mode 4 — UNSUPPORTED LOCATION:
#   Nguyên nhân: Người dùng hỏi về địa điểm không có trong data (ví dụ: "Bình Phước")
#   Biểu hiện: Tool fallback về dữ liệu toàn quốc và thông báo rõ
#   Xử lý: Agent đọc Observation, chấp nhận kết quả fallback, tiếp tục trả lời.
#
# ===========================================================================
