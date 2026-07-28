"""
🚀 CORE AGENT APP (Dành cho Role 4: Core Agent Developer)
File chính ghép nối tất cả các thành phần: Tools + Prompts + Test Cases + Multi-Provider.

Chủ đề: Chatbot Định Hướng Sự Nghiệp
"""

import json
import os
import re
import sys
from dotenv import load_dotenv

# Đảm bảo import các module cùng thư mục src/ hoạt động mượt mà
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Đảm bảo in ra Tiếng Việt và Emojis không bị lỗi trên Windows Console
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# Import các thành phần từ Role 1, Role 2, Role 3 & Multi-Provider Adapter
from tools import AVAILABLE_TOOLS, get_salary_range, get_required_skills, get_career_roadmap
from prompts import (
    CHATBOT_BASELINE_PROMPT,
    REACT_SYSTEM_PROMPT,
    MAX_ITERATIONS,
    GUARDRAIL_FALLBACK_MESSAGE,
)
from providers import get_llm_provider

load_dotenv()


# ===========================================================================
# 📂 LOAD TEST CASES
# ===========================================================================

def load_test_cases():
    """Đọc bộ test cases từ config/test_cases.json của Role 1"""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(base_dir, "config", "test_cases.json")

    # Fallback nếu file ở thư mục hiện tại
    if not os.path.exists(config_path):
        config_path = "test_cases.json"

    with open(config_path, "r", encoding="utf-8") as f:
        return json.load(f)


# ===========================================================================
# 💬 DEMO 1: CHATBOT BASELINE (Không có Tool)
# ===========================================================================

def run_baseline_chatbot(user_query: str, provider):
    """
    Chatbot gốc (Baseline) — KHÔNG gọi Tool, chỉ dùng kiến thức LLM sẵn có.
    Đây là đường cơ sở để so sánh với ReAct Agent.

    Args:
        user_query (str): Câu hỏi của người dùng
        provider: LLM Provider đang sử dụng
    """
    print(f"\n{'=' * 60}")
    print(f"💬 [CHATBOT BASELINE]")
    print(f"{'=' * 60}")
    print(f"❓ Câu hỏi: {user_query}")
    print(f"{'─' * 60}")

    response = provider.generate(user_query, system_prompt=CHATBOT_BASELINE_PROMPT)

    print(f"🤖 Chatbot trả lời:\n{response}")
    print(f"{'─' * 60}")
    print(f"📊 Thống kê: Tool calls = 0 | LLM calls = 1")
    return response


def run_baseline_chatbot_api(user_query: str, provider):
    """
    Chatbot gốc trả về dạng dict cho API tiêu thụ.
    """
    response = provider.generate(user_query, system_prompt=CHATBOT_BASELINE_PROMPT)
    return {
        "final_answer": response,
        "steps": [{
            "step": 1,
            "type": "final",
            "thought": "Dùng kiến thức có sẵn (không tool).",
            "final_answer": response
        }]
    }


# ===========================================================================
# 🧠 DEMO 2: REACT AGENT LOOP (Có Tool — Thought → Action → Observation)
# ===========================================================================

def _parse_action(llm_output: str):
    """
    Parse output của LLM để tìm Action (tên tool + tham số).

    Định dạng hỗ trợ:
        Action: get_salary_range["Data Analyst", "TP.HCM"]
        Action: get_required_skills["AI Engineer"]
        Action: get_career_roadmap["Software Engineer"]

    Returns:
        tuple: (tool_name: str, args: list[str]) hoặc (None, None) nếu không parse được
    """
    # Tìm dòng bắt đầu bằng "Action:"
    action_match = re.search(
        r'Action\s*:\s*(\w+)\s*\[([^\]]*)\]',
        llm_output,
        re.IGNORECASE
    )
    if not action_match:
        return None, None

    tool_name = action_match.group(1).strip().lower()
    raw_args  = action_match.group(2).strip()

    # Parse từng tham số (loại bỏ dấu ngoặc kép/đơn, split theo dấu phẩy)
    args = [
        a.strip().strip('"').strip("'")
        for a in raw_args.split(",")
        if a.strip().strip('"').strip("'")
    ]

    return tool_name, args


def _parse_thought(llm_output: str) -> str:
    """Trích xuất nội dung Thought từ output LLM."""
    match = re.search(r'Thought\s*:\s*(.+?)(?=\nAction|\nFinal Answer|$)', llm_output, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else llm_output.strip()


def _parse_final_answer(llm_output: str):
    """Trích xuất Final Answer từ output LLM. Trả về None nếu chưa có."""
    match = re.search(r'Final Answer\s*:\s*(.+)', llm_output, re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else None


def run_react_agent(user_query: str, provider):
    """
    Vòng lặp ReAct Agent thực (Thought → Action → Observation).

    Nguyên tắc bất biến:
    1. Không lặp vô hạn: bắt buộc có phanh MAX_ITERATIONS
    2. Mỗi Action → đúng 1 Observation từ Tool thực tế (không để LLM tự bịa)
    3. Observation được append vào conversation history → LLM đọc ở bước sau
    4. Không Final Answer trước khi có Observation từ Tool

    Args:
        user_query (str): Câu hỏi của người dùng
        provider: LLM Provider đang sử dụng
    """
    print(f"\n{'=' * 60}")
    print(f"🤖 [REACT AGENT]")
    print(f"{'=' * 60}")
    print(f"❓ Câu hỏi: {user_query}")

    # ── Khởi tạo conversation history ──────────────────────────────────────
    # Ghép toàn bộ lịch sử thành một prompt text (tương thích mọi provider)
    conversation_history = f"{REACT_SYSTEM_PROMPT}\n\nCâu hỏi: {user_query}\n"
    tool_call_count = 0
    llm_call_count  = 0
    final_answer     = None

    for step in range(1, MAX_ITERATIONS + 1):
        print(f"\n{'─' * 60}")
        print(f"🔄 Vòng lặp ReAct — Bước {step}/{MAX_ITERATIONS}")
        print(f"{'─' * 60}")

        # ── Gọi LLM ────────────────────────────────────────────────────────
        llm_output = provider.generate(conversation_history)
        llm_call_count += 1
        print(f"📤 LLM Output:\n{llm_output}")

        # ── Kiểm tra Final Answer ───────────────────────────────────────────
        final_answer = _parse_final_answer(llm_output)
        if final_answer:
            thought = _parse_thought(llm_output)
            print(f"\n🧠 Thought: {thought}")
            print(f"\n🏁 Final Answer:\n{final_answer}")
            break

        # ── Parse Action ────────────────────────────────────────────────────
        tool_name, args = _parse_action(llm_output)

        if tool_name is None:
            # Không parse được Action → thông báo lỗi, để LLM thử lại
            thought = _parse_thought(llm_output)
            print(f"🧠 Thought: {thought}")
            print(f"⚠️  Không tìm thấy Action hợp lệ trong output LLM.")
            observation = (
                "LỖI PARSE: Không tìm thấy lệnh Action hợp lệ trong output. "
                "Hãy sử dụng đúng định dạng: Action: tên_tool[\"tham_số\"]"
            )
        elif tool_name not in AVAILABLE_TOOLS:
            # Tool không tồn tại trong registry
            thought = _parse_thought(llm_output)
            print(f"🧠 Thought: {thought}")
            print(f"🛠️  Action: {tool_name}{args}")
            print(f"❌ Tool '{tool_name}' không tồn tại!")
            valid_tools = list(AVAILABLE_TOOLS.keys())
            observation = (
                f"LỖI: Tool '{tool_name}' không tồn tại trong hệ thống. "
                f"Các tool hợp lệ: {valid_tools}"
            )
        else:
            # ── Thực thi Tool ────────────────────────────────────────────────
            thought = _parse_thought(llm_output)
            print(f"🧠 Thought: {thought}")
            print(f"🛠️  Action: {tool_name}{args}")

            tool_fn = AVAILABLE_TOOLS[tool_name]
            try:
                observation = tool_fn(*args)
                tool_call_count += 1
            except TypeError as e:
                observation = f"LỖI GỌI TOOL: Tham số không khớp — {str(e)}"

        print(f"👁️  Observation: {observation}")

        # ── Append Observation vào history ──────────────────────────────────
        conversation_history += f"\n{llm_output}\nObservation: {observation}\n"

    else:
        # Guardrail: đã hết MAX_ITERATIONS mà chưa có Final Answer
        print(f"\n{'─' * 60}")
        print(f"🛡️  GUARDRAIL TRIGGERED: Đã đạt giới hạn {MAX_ITERATIONS} bước!")
        print(f"💬 Safe Fallback:\n{GUARDRAIL_FALLBACK_MESSAGE}")
        print(f"{'─' * 60}")
        final_answer = GUARDRAIL_FALLBACK_MESSAGE

    print(f"\n{'─' * 60}")
    print(f"📊 Thống kê: Tool calls = {tool_call_count} | LLM calls = {llm_call_count} | Bước = {step}")
    return final_answer


def run_react_agent_api(user_query: str, provider):
    """
    Vòng lặp ReAct Agent trả về dữ liệu có cấu trúc (JSON) để API tiêu thụ.
    """
    conversation_history = f"{REACT_SYSTEM_PROMPT}\n\nCâu hỏi: {user_query}\n"
    steps = []
    final_answer = None

    for step_num in range(1, MAX_ITERATIONS + 1):
        llm_output = provider.generate(conversation_history)
        
        # Parse Final Answer
        final_answer_match = _parse_final_answer(llm_output)
        if final_answer_match:
            thought = _parse_thought(llm_output)
            steps.append({
                "step": step_num,
                "type": "final",
                "thought": thought,
                "final_answer": final_answer_match
            })
            final_answer = final_answer_match
            break

        # Parse Action
        tool_name, args = _parse_action(llm_output)
        thought = _parse_thought(llm_output)
        
        step_data = {
            "step": step_num,
            "type": "action",
            "thought": thought,
            "action": f"{tool_name}{args}" if tool_name else "LỖI PARSE",
            "observation": ""
        }

        if tool_name is None:
            observation = "LỖI PARSE: Không tìm thấy lệnh Action hợp lệ trong output."
        elif tool_name not in AVAILABLE_TOOLS:
            observation = f"LỖI: Tool '{tool_name}' không tồn tại trong hệ thống."
        else:
            try:
                observation = AVAILABLE_TOOLS[tool_name](*args)
            except Exception as e:
                observation = f"LỖI GỌI TOOL: Tham số không khớp — {str(e)}"

        step_data["observation"] = observation
        steps.append(step_data)

        # Cập nhật lịch sử
        conversation_history += f"\n{llm_output}\nObservation: {observation}\n"

    else:
        # Hết vòng lặp
        final_answer = GUARDRAIL_FALLBACK_MESSAGE
        steps.append({
            "step": MAX_ITERATIONS + 1,
            "type": "guardrail",
            "thought": "Đã đạt giới hạn số bước.",
            "final_answer": final_answer
        })

    return {
        "final_answer": final_answer,
        "steps": steps
    }


# ===========================================================================
# 🚀 MAIN — Chạy demo 5 Test Cases
# ===========================================================================

if __name__ == "__main__":
    SEPARATOR = "=" * 60

    print(SEPARATOR)
    print("🏫 ĐẠI HỌC VINUNI — BÀI LAB 3: CHATBOT VS REACT AGENT")
    print("📌 Chủ đề: Chatbot Định Hướng Sự Nghiệp")
    print(SEPARATOR)

    # ── Khởi tạo Provider ───────────────────────────────────────────────────
    provider = get_llm_provider()
    model_name = getattr(provider, "model_name", "N/A")
    print(f"\n🔌 LLM Provider: {provider.__class__.__name__} (Model: {model_name})")

    # ── Load Test Cases ─────────────────────────────────────────────────────
    tests = load_test_cases()
    print(f"✅ Đã tải {len(tests)} Test Cases từ config/test_cases.json\n")

    # ── Hiển thị danh sách Test Cases ──────────────────────────────────────
    print(SEPARATOR)
    print("📋 DANH SÁCH TEST CASES:")
    print(SEPARATOR)
    for tc in tests:
        print(f"  #{tc['id']} [{tc['category']}]")
        print(f"     Q: {tc['question']}")
    print()

    # ── Chạy từng Test Case ─────────────────────────────────────────────────
    for tc in tests:
        print(f"\n{SEPARATOR}")
        print(f"🧪 TEST CASE #{tc['id']} — {tc['category']}")
        print(f"📌 Kỳ vọng: {tc['expected_behavior']}")
        print(SEPARATOR)

        query = tc["question"]

        # Chạy Chatbot Baseline
        print("\n▶ CHATBOT BASELINE:")
        run_baseline_chatbot(query, provider)

        # Chạy ReAct Agent
        print("\n▶ REACT AGENT:")
        run_react_agent(query, provider)

        input("\n⏎  Nhấn Enter để tiếp tục test case tiếp theo...\n")

    print(SEPARATOR)
    print("✅ HOÀN THÀNH TẤT CẢ TEST CASES!")
    print(SEPARATOR)
