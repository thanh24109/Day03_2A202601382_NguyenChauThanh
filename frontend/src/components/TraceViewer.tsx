"use client";

import React from "react";

type TraceStep = {
  step: number;
  type: "action" | "final" | "guardrail";
  thought: string;
  action?: string;
  observation?: string;
  final_answer?: string;
};

interface TraceViewerProps {
  trace: TraceStep[];
  isLoading: boolean;
}

export default function TraceViewer({ trace, isLoading }: TraceViewerProps) {
  if (trace.length === 0 && !isLoading) {
    return (
      <div className="h-full flex flex-col items-center justify-center text-slate-500 opacity-60">
        <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1" strokeLinecap="round" strokeLinejoin="round" className="mb-4">
          <circle cx="12" cy="12" r="10"></circle>
          <polyline points="12 16 16 12 12 8"></polyline>
          <line x1="8" y1="12" x2="16" y2="12"></line>
        </svg>
        <p className="text-sm text-center px-6">Gửi tin nhắn trong chế độ ReAct Agent để xem luồng suy nghĩ tại đây.</p>
      </div>
    );
  }

  return (
    <div className="space-y-6 relative before:absolute before:inset-0 before:ml-5 before:-translate-x-px md:before:mx-auto md:before:translate-x-0 before:h-full before:w-0.5 before:bg-gradient-to-b before:from-transparent before:via-slate-700 before:to-transparent">
      {trace.map((stepData, idx) => (
        <div key={idx} className="relative flex items-center justify-between md:justify-normal md:odd:flex-row-reverse group is-active">
          
          {/* Timeline Icon */}
          <div className="flex items-center justify-center w-10 h-10 rounded-full border-4 border-slate-900 bg-slate-800 shrink-0 md:order-1 md:group-odd:-translate-x-1/2 md:group-even:translate-x-1/2 shadow-[0_0_15px_rgba(0,0,0,0.5)] z-10 relative">
            {stepData.type === "action" && (
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#a855f7" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"></path>
              </svg>
            )}
            {stepData.type === "final" && (
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#22c55e" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round">
                <polyline points="20 6 9 17 4 12"></polyline>
              </svg>
            )}
            {stepData.type === "guardrail" && (
              <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#ef4444" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round">
                <path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path>
                <line x1="12" y1="9" x2="12" y2="13"></line>
                <line x1="12" y1="17" x2="12.01" y2="17"></line>
              </svg>
            )}
          </div>
          
          {/* Card */}
          <div className="w-[calc(100%-4rem)] md:w-[calc(50%-2.5rem)] bg-slate-800/80 border border-slate-700 rounded-xl p-4 shadow-lg hover:border-slate-500 transition-colors">
            <div className="flex items-center justify-between mb-2">
              <span className={`text-[10px] font-bold tracking-wider uppercase px-2 py-0.5 rounded-full ${
                stepData.type === "action" ? "bg-purple-500/20 text-purple-300" :
                stepData.type === "final" ? "bg-green-500/20 text-green-300" :
                "bg-red-500/20 text-red-300"
              }`}>
                Bước {stepData.step}
              </span>
            </div>
            
            {/* Thought */}
            <div className="mb-3">
              <h4 className="text-xs font-semibold text-slate-400 mb-1 flex items-center gap-1">
                <svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M9.5 2A2.5 2.5 0 0 1 12 4.5v15a2.5 2.5 0 0 1-4.96.44 2.5 2.5 0 0 1-2.96-3.08 3 3 0 0 1-.34-5.58 2.5 2.5 0 0 1 1.32-4.24 2.5 2.5 0 0 1 1.98-3A2.5 2.5 0 0 1 9.5 2Z"/><path d="M14.5 2A2.5 2.5 0 0 0 12 4.5v15a2.5 2.5 0 0 0 4.96.44 2.5 2.5 0 0 0 2.96-3.08 3 3 0 0 0 .34-5.58 2.5 2.5 0 0 0-1.32-4.24 2.5 2.5 0 0 0-1.98-3A2.5 2.5 0 0 0 14.5 2Z"/></svg>
                THOUGHT
              </h4>
              <p className="text-sm text-slate-200 italic border-l-2 border-slate-600 pl-2 leading-relaxed">
                "{stepData.thought}"
              </p>
            </div>

            {/* Action */}
            {stepData.type === "action" && (
              <div className="mb-3">
                <h4 className="text-xs font-semibold text-purple-400 mb-1">ACTION</h4>
                <code className="block bg-slate-900 text-purple-200 p-2 rounded-md text-xs border border-purple-500/30 overflow-x-auto whitespace-nowrap">
                  {stepData.action}
                </code>
              </div>
            )}

            {/* Observation */}
            {stepData.type === "action" && (
              <div>
                <h4 className="text-xs font-semibold text-blue-400 mb-1">OBSERVATION</h4>
                <div className="bg-slate-900 text-blue-100 p-2 rounded-md text-xs border border-blue-500/30 max-h-24 overflow-y-auto">
                  {stepData.observation}
                </div>
              </div>
            )}
            
            {/* Final Answer inside trace */}
            {stepData.type === "final" && (
              <div>
                <h4 className="text-xs font-semibold text-green-400 mb-1">FINAL ANSWER READY</h4>
              </div>
            )}

            {/* Guardrail */}
            {stepData.type === "guardrail" && (
              <div>
                <h4 className="text-xs font-semibold text-red-400 mb-1">GUARDRAIL TRIGGERED</h4>
                <div className="bg-red-900/30 text-red-200 p-2 rounded-md text-xs border border-red-500/50">
                  {stepData.final_answer}
                </div>
              </div>
            )}
          </div>
        </div>
      ))}
      
      {isLoading && (
        <div className="relative flex items-center justify-between md:justify-normal md:odd:flex-row-reverse group">
          <div className="flex items-center justify-center w-10 h-10 rounded-full border-4 border-slate-900 bg-slate-800 shrink-0 md:order-1 md:group-odd:-translate-x-1/2 md:group-even:translate-x-1/2 z-10 relative">
            <span className="w-4 h-4 rounded-full border-2 border-indigo-500 border-t-transparent animate-spin"></span>
          </div>
          <div className="w-[calc(100%-4rem)] md:w-[calc(50%-2.5rem)] bg-slate-800/40 border border-slate-700/50 rounded-xl p-4 opacity-70">
            <div className="h-4 w-1/4 bg-slate-700 rounded animate-pulse mb-3"></div>
            <div className="h-3 w-full bg-slate-700 rounded animate-pulse mb-2"></div>
            <div className="h-3 w-3/4 bg-slate-700 rounded animate-pulse"></div>
          </div>
        </div>
      )}
    </div>
  );
}
