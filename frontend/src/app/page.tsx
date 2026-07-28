import ChatInterface from "@/components/ChatInterface";

export default function Home() {
  return (
    <main className="min-h-screen p-4 md:p-8 flex items-center justify-center relative overflow-hidden">
      {/* Decorative background elements */}
      <div className="absolute top-0 left-0 w-full h-full overflow-hidden -z-10">
        <div className="absolute -top-[20%] -left-[10%] w-[50%] h-[50%] rounded-full bg-indigo-600/10 blur-[120px]"></div>
        <div className="absolute top-[60%] -right-[10%] w-[40%] h-[40%] rounded-full bg-purple-600/10 blur-[100px]"></div>
      </div>
      
      <div className="w-full flex flex-col items-center">
        <div className="mb-8 text-center">
          <h1 className="text-3xl md:text-5xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-indigo-400 to-purple-400 mb-2">
            Career AI Agent
          </h1>
          <p className="text-slate-400 text-sm md:text-base max-w-xl mx-auto">
            Hệ thống tư vấn nghề nghiệp ứng dụng kiến trúc ReAct Agent. Có khả năng tự suy luận và tra cứu dữ liệu thị trường theo thời gian thực.
          </p>
        </div>
        
        <ChatInterface />
      </div>
    </main>
  );
}
