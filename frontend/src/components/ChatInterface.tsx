"use client";

import React, { useState, useRef, useEffect } from "react";
import TraceViewer from "./TraceViewer";

type Message = {
  id: string;
  sender: "user" | "bot";
  text: string;
  isError?: boolean;
};

type TraceStep = {
  step: number;
  type: "action" | "final" | "guardrail";
  thought: string;
  action?: string;
  observation?: string;
  final_answer?: string;
};

export default function ChatInterface() {
  const [messages, setMessages] = useState<Message[]>([
    {
      id: "1",
      sender: "bot",
      text: "Xin chào! Tôi là AI Hướng nghiệp. Bạn muốn hỏi gì về kỹ năng, lộ trình hoặc mức lương ngành IT?",
    },
  ]);
  const [input, setInput] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [mode, setMode] = useState<"baseline" | "react">("react");
  const [currentTrace, setCurrentTrace] = useState<TraceStep[]>([]);

  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, currentTrace, isLoading]);

  const handleSend = async (e?: React.FormEvent) => {
    e?.preventDefault();
    if (!input.trim() || isLoading) return;

    const userText = input.trim();
    setInput("");
    
    // Add user message
    const userMsg: Message = { id: Date.now().toString(), sender: "user", text: userText };
    setMessages((prev) => [...prev, userMsg]);
    
    setIsLoading(true);
    setCurrentTrace([]); // Clear old trace when new question is asked

    try {
      const endpoint = mode === "react" ? "/api/chat/react" : "/api/chat/baseline";
      const res = await fetch(`http://localhost:8000${endpoint}`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userText }),
      });

      if (!res.ok) {
        throw new Error(`API Error: ${res.status}`);
      }

      const data = await res.json();
      
      // Update trace viewer
      if (data.steps) {
        setCurrentTrace(data.steps);
      }

      // Update chat
      const botMsg: Message = { 
        id: (Date.now() + 1).toString(), 
        sender: "bot", 
        text: data.final_answer || "Lỗi: Không nhận được câu trả lời cuối cùng." 
      };
      setMessages((prev) => [...prev, botMsg]);
    } catch (err: any) {
      const errorMsg: Message = {
        id: (Date.now() + 1).toString(),
        sender: "bot",
        text: `Đã xảy ra lỗi kết nối: ${err.message}. Hãy chắc chắn rằng Backend đang chạy.`,
        isError: true,
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col md:flex-row h-[calc(100vh-4rem)] gap-6 w-full max-w-7xl mx-auto p-4 md:p-6">
      
      {/* LEFT COLUMN - CHAT */}
      <div className="flex-1 flex flex-col glass-panel rounded-2xl overflow-hidden shadow-2xl relative transition-all duration-300">
        
        {/* Chat Header */}
        <div className="p-4 border-b border-white/10 flex justify-between items-center bg-white/5">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-indigo-500 to-purple-500 flex items-center justify-center text-white font-bold text-lg shadow-lg">
              AI
            </div>
            <div>
              <h2 className="font-semibold text-white tracking-wide">Career AI</h2>
              <p className="text-xs text-indigo-300 flex items-center gap-1">
                <span className="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span> Online
              </p>
            </div>
          </div>
          
          {/* Mode Switcher */}
          <div className="flex bg-slate-900/50 rounded-lg p-1 border border-white/10">
            <button
              onClick={() => setMode("baseline")}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-all ${
                mode === "baseline" ? "bg-slate-700 text-white shadow" : "text-slate-400 hover:text-white"
              }`}
            >
              Baseline
            </button>
            <button
              onClick={() => setMode("react")}
              className={`px-3 py-1.5 text-xs font-medium rounded-md transition-all flex items-center gap-1 ${
                mode === "react" ? "bg-indigo-600 text-white shadow" : "text-slate-400 hover:text-white"
              }`}
            >
              ReAct Agent
              <span className="flex h-2 w-2 relative">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-indigo-300 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-2 w-2 bg-indigo-400"></span>
              </span>
            </button>
          </div>
        </div>

        {/* Chat Messages */}
        <div className="flex-1 overflow-y-auto p-4 space-y-6">
          {messages.map((msg) => (
            <div key={msg.id} className={`flex ${msg.sender === "user" ? "justify-end" : "justify-start"} group`}>
              <div
                className={`max-w-[85%] md:max-w-[75%] rounded-2xl p-4 shadow-md ${
                  msg.sender === "user"
                    ? "bg-gradient-to-br from-indigo-600 to-blue-600 text-white rounded-tr-sm"
                    : msg.isError
                    ? "bg-red-500/20 border border-red-500/50 text-red-200 rounded-tl-sm"
                    : "bg-slate-800/80 border border-white/5 text-slate-100 rounded-tl-sm"
                }`}
              >
                <p className="whitespace-pre-wrap leading-relaxed text-sm md:text-base">{msg.text}</p>
              </div>
            </div>
          ))}
          
          {/* Typing Indicator */}
          {isLoading && (
            <div className="flex justify-start">
              <div className="bg-slate-800/80 border border-white/5 rounded-2xl rounded-tl-sm p-4 flex gap-1 items-center h-[52px]">
                <div className="w-2 h-2 rounded-full bg-indigo-400 typing-dot"></div>
                <div className="w-2 h-2 rounded-full bg-indigo-400 typing-dot"></div>
                <div className="w-2 h-2 rounded-full bg-indigo-400 typing-dot"></div>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Input Area */}
        <div className="p-4 bg-slate-900/60 border-t border-white/10">
          <form onSubmit={handleSend} className="relative flex items-center">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={isLoading ? "AI đang suy nghĩ..." : "Nhập câu hỏi của bạn..."}
              disabled={isLoading}
              className="w-full bg-slate-800/50 border border-slate-700 text-white rounded-xl pl-4 pr-12 py-3.5 focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500 transition-all placeholder-slate-400"
            />
            <button
              type="submit"
              disabled={!input.trim() || isLoading}
              className="absolute right-2 p-2 rounded-lg bg-indigo-600 text-white hover:bg-indigo-500 disabled:opacity-50 disabled:hover:bg-indigo-600 transition-colors"
            >
              <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                <line x1="22" y1="2" x2="11" y2="13"></line>
                <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
              </svg>
            </button>
          </form>
          <div className="mt-2 text-center">
             <span className="text-[10px] text-slate-500 uppercase tracking-widest">Powered by ReAct Architecture</span>
          </div>
        </div>
      </div>

      {/* RIGHT COLUMN - TRACE VIEWER */}
      {mode === "react" && (
        <div className="w-full md:w-[400px] lg:w-[450px] shrink-0 h-[400px] md:h-full flex flex-col gap-4">
          <div className="glass-panel rounded-2xl overflow-hidden shadow-2xl h-full flex flex-col">
            <div className="p-4 border-b border-white/10 bg-white/5 flex items-center gap-2">
              <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" className="text-purple-400">
                <polyline points="4 17 10 11 4 5"></polyline>
                <line x1="12" y1="19" x2="20" y2="19"></line>
              </svg>
              <h3 className="font-semibold text-white tracking-wide">Agent Trace Logs</h3>
            </div>
            
            <div className="flex-1 overflow-y-auto p-4">
              <TraceViewer trace={currentTrace} isLoading={isLoading} />
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
