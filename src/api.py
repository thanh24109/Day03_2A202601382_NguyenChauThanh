from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sys
import os

# Đảm bảo có thể import từ src
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.providers import get_llm_provider
from src.app import run_baseline_chatbot_api, run_react_agent_api

app = FastAPI(title="Career Guidance AI API", description="API cho Chatbot Baseline và ReAct Agent")

# Cấu hình CORS để Next.js (chạy ở localhost:3000) có thể gọi được
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Có thể giới hạn thành ["http://localhost:3000"] trong production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/api/chat/baseline")
async def chat_baseline(request: ChatRequest):
    try:
        provider = get_llm_provider()
        result = run_baseline_chatbot_api(request.message, provider)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat/react")
async def chat_react(request: ChatRequest):
    try:
        provider = get_llm_provider()
        result = run_react_agent_api(request.message, provider)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health_check():
    return {"status": "ok", "provider": get_llm_provider().__class__.__name__}

if __name__ == "__main__":
    import uvicorn
    # Chạy server ở port 8000
    uvicorn.run("src.api:app", host="0.0.0.0", port=8000, reload=True)
