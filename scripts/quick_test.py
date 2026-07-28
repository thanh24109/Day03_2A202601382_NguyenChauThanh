"""
Script kiểm thử nhanh app — không có input() pause, chạy test case #3 và #5.
Dùng để lấy trace output điền vào docs/trace_eval.md (Role 5).
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tools import AVAILABLE_TOOLS
from prompts import CHATBOT_BASELINE_PROMPT, REACT_SYSTEM_PROMPT, MAX_ITERATIONS, GUARDRAIL_FALLBACK_MESSAGE
from providers import get_llm_provider
import json
import re

def load_test_cases():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(base, "config", "test_cases.json"), encoding="utf-8") as f:
        return json.load(f)

def run_baseline(query, provider):
    print(f"\n[BASELINE] Q: {query}")
    resp = provider.generate(query, system_prompt=CHATBOT_BASELINE_PROMPT)
    print(f"[BASELINE] A: {resp}")
    return resp

def run_react(query, provider):
    print(f"\n[REACT] Q: {query}")
    history = f"{REACT_SYSTEM_PROMPT}\n\nCâu hỏi: {query}\n"
    tool_calls = 0
    for step in range(1, MAX_ITERATIONS + 1):
        print(f"\n--- Step {step} ---")
        out = provider.generate(history)
        print(f"LLM: {out}")

        # Check Final Answer
        fa = re.search(r'Final Answer\s*:\s*(.+)', out, re.DOTALL | re.IGNORECASE)
        if fa:
            print(f"\n[FINAL ANSWER]: {fa.group(1).strip()}")
            return out, tool_calls

        # Parse Action
        act = re.search(r'Action\s*:\s*(\w+)\s*\[([^\]]*)\]', out, re.IGNORECASE)
        if act:
            tool = act.group(1).strip().lower()
            args = [a.strip().strip('"').strip("'") for a in act.group(2).split(",") if a.strip().strip('"').strip("'")]
            if tool in AVAILABLE_TOOLS:
                obs = AVAILABLE_TOOLS[tool](*args)
                tool_calls += 1
            else:
                obs = f"LỖI: Tool '{tool}' không tồn tại. Hợp lệ: {list(AVAILABLE_TOOLS.keys())}"
            print(f"[OBSERVATION]: {obs}")
            history += f"\n{out}\nObservation: {obs}\n"
        else:
            obs = "LỖI PARSE: Không tìm thấy Action hợp lệ."
            print(f"[OBSERVATION]: {obs}")
            history += f"\n{out}\nObservation: {obs}\n"

    print(f"\n[GUARDRAIL]: {GUARDRAIL_FALLBACK_MESSAGE}")
    return None, tool_calls

if __name__ == "__main__":
    provider = get_llm_provider()
    print(f"Provider: {provider.__class__.__name__} | Model: {getattr(provider, 'model_name', 'N/A')}")

    tests = load_test_cases()

    # Chỉ chạy test #3 (multi-step 1 tool) và #5 (edge case)
    for idx in [2, 4]:  # index 2 = test #3, index 4 = test #5
        tc = tests[idx]
        print(f"\n{'='*60}")
        print(f"TEST #{tc['id']} [{tc['category']}]")
        print(f"Q: {tc['question']}")
        print(f"{'='*60}")
        run_baseline(tc['question'], provider)
        result, tools_called = run_react(tc['question'], provider)
        print(f"\nTool calls: {tools_called}")

    print("\nDONE")
