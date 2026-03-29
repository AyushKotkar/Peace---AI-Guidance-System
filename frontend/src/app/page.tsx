"use client";

import { useState } from "react";
import axios from "axios";
import { MessageCircle, Compass, RefreshCw, Sun, Loader2, Send } from "lucide-react";

export default function Home() {
  const [mode, setMode] = useState<"Free Chat" | "Decision Engine" | "Daily Guidance" | "Reflection Tool">("Free Chat");
  const [problem, setProblem] = useState("");
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState<any>(null);

  const API_URL = "http://localhost:8000/api";

  const fetchResponse = async (inputProblem?: string) => {
    if (mode !== "Daily Guidance" && !inputProblem && !problem) return;
    
    setLoading(true);
    setResponse(null);
    try {
      let res;
      if (mode === "Daily Guidance") {
        res = await axios.post(`${API_URL}/daily`);
      } else if (mode === "Decision Engine") {
        res = await axios.post(`${API_URL}/decision`, { problem: inputProblem || problem, mode });
      } else if (mode === "Reflection Tool") {
        res = await axios.post(`${API_URL}/reflection`, { problem: inputProblem || problem, mode });
      } else {
        res = await axios.post(`${API_URL}/ask`, { problem: inputProblem || problem, mode });
      }
      setResponse(res.data);
    } catch (error) {
      console.error(error);
      setResponse({
        teaching: "Error connecting to the API.",
        meaning: "Ensure the backend server is running and accessible.",
        story: "Once upon a time, a server was offline. The end.",
        connection: "Like a server disconnected, we all sometimes need to reconnect.",
        actionable_steps: ["Start the FastAPI backend", "Start the MongoDB and Qdrant docker containers"]
      });
    }
    setLoading(false);
  };

  const getModeIcon = (m: string) => {
    switch (m) {
      case "Decision Engine": return <Compass className="w-5 h-5" />;
      case "Daily Guidance": return <Sun className="w-5 h-5" />;
      case "Reflection Tool": return <RefreshCw className="w-5 h-5" />;
      default: return <MessageCircle className="w-5 h-5" />;
    }
  };

  return (
    <main className="min-h-screen bg-neutral-950 text-neutral-100 flex flex-col md:flex-row relative overflow-hidden font-sans">
      
      {/* Dynamic Background Element */}
      <div className="absolute inset-0 bg-[radial-gradient(circle_at_50%_0%,rgba(181,87,61,0.15),transparent_70%)] pointer-events-none" />

      {/* Sidebar Navigation */}
      <nav className="w-full md:w-72 bg-neutral-900/50 backdrop-blur-xl border-r border-neutral-800 p-6 flex flex-col z-10">
        <div className="mb-10">
          <h1 className="text-2xl font-bold bg-gradient-to-br from-orange-400 to-red-600 bg-clip-text text-transparent">Gita Modern</h1>
          <p className="text-sm text-neutral-400 mt-1">Timeless wisdom for today's chaos.</p>
        </div>

        <div className="flex flex-col gap-3 flex-1">
          {["Free Chat", "Decision Engine", "Reflection Tool", "Daily Guidance"].map((m) => (
            <button
              key={m}
              onClick={() => { setMode(m as any); setResponse(null); setProblem(""); }}
              className={`flex items-center gap-3 px-4 py-3 rounded-xl transition-all ${
                mode === m 
                  ? "bg-orange-500/10 text-orange-400 border border-orange-500/20 shadow-[0_0_15px_rgba(234,88,12,0.1)]" 
                  : "text-neutral-400 hover:bg-neutral-800 hover:text-neutral-200"
              }`}
            >
              {getModeIcon(m)}
              <span className="font-medium">{m}</span>
            </button>
          ))}
        </div>
        
        <div className="mt-auto text-xs text-neutral-600">
          Built with FastAPI, Qdrant & Next.js
        </div>
      </nav>

      {/* Main Content Area */}
      <section className="flex-1 p-6 md:p-12 h-screen overflow-y-auto z-10 relative">
        <div className="max-w-3xl mx-auto w-full flex flex-col h-full">
          
          <header className="mb-8 animate-fade-in">
            <h2 className="text-3xl font-light text-neutral-200">
              {mode === "Free Chat" && "What burdens your mind?"}
              {mode === "Decision Engine" && "Facing a crossroad?"}
              {mode === "Reflection Tool" && "Look inward."}
              {mode === "Daily Guidance" && "A moment of clarity."}
            </h2>
            <p className="text-neutral-500 mt-2 text-sm">
              {mode === "Free Chat" && "Share your struggle, and receive guidance based on ancient teachings."}
              {mode === "Decision Engine" && "Let dharma (duty) guide your toughest choices."}
              {mode === "Reflection Tool" && "Ask deep introspective questions to understand yourself."}
              {mode === "Daily Guidance" && "Receive today's verse to carry you through the day."}
            </p>
          </header>

          {/* Input Area */}
          {mode !== "Daily Guidance" ? (
            <div className="relative mb-8 animate-fade-in delay-100">
              <textarea
                value={problem}
                onChange={(e) => setProblem(e.target.value)}
                placeholder={mode === "Decision Engine" ? "Describe the two choices you are torn between..." : "I feel lost about..."}
                className="w-full bg-neutral-900/60 border border-neutral-800 rounded-2xl p-5 text-neutral-200 focus:outline-none focus:border-orange-500/50 focus:ring-1 focus:ring-orange-500/30 transition-all min-h-[120px] resize-none"
              />
              <button 
                onClick={() => fetchResponse()}
                disabled={loading || !problem.trim()}
                className="absolute bottom-4 right-4 bg-orange-600 hover:bg-orange-500 text-white p-3 rounded-xl transition-colors disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center"
              >
                {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Send className="w-5 h-5" />}
              </button>
            </div>
          ) : (
            <div className="mb-8 animate-fade-in delay-100">
               <button 
                onClick={() => fetchResponse()}
                disabled={loading}
                className="bg-orange-600/20 border border-orange-500/30 hover:bg-orange-600/30 text-orange-400 py-4 px-8 rounded-2xl transition-all shadow-[0_0_20px_rgba(234,88,12,0.1)] hover:shadow-[0_0_30px_rgba(234,88,12,0.2)] flex items-center gap-3 mx-auto"
              >
                {loading ? <Loader2 className="w-5 h-5 animate-spin" /> : <Sun className="w-5 h-5" />}
                Receive Daily Wisdom
              </button>
            </div>
          )}

          {/* Response Area */}
          {response && (
            <div className="flex-1 overflow-y-auto pr-2 custom-scrollbar pb-10 space-y-6 animate-fade-in delay-200">
              
              {/* Teaching Card */}
              <div className="gla-card p-6 md:p-8 relative overflow-hidden group">
                <div className="absolute top-0 right-0 w-32 h-32 bg-orange-500/5 rounded-bl-full -mr-4 -mt-4 transition-transform group-hover:scale-110" />
                <h3 className="text-orange-400 text-sm font-semibold tracking-wider uppercase mb-3 flex items-center gap-2">
                  <span className="w-2 h-2 rounded-full bg-orange-500"></span> The Teaching
                </h3>
                <blockquote className="text-xl md:text-2xl font-serif leading-relaxed text-neutral-200 italic border-l-2 border-orange-500/30 pl-5 mb-4">
                  "{response.teaching.split(/:|-/).slice(1).join('-') || response.teaching}"
                </blockquote>
                <p className="text-sm text-neutral-500">Source: {response.teaching.split(':')[0] || "Bhagavad Gita"}</p>
                <div className="mt-6 pt-5 border-t border-neutral-800">
                  <h4 className="text-neutral-300 font-medium mb-2">Meaning</h4>
                  <p className="text-neutral-400 leading-relaxed text-sm md:text-base">{response.meaning}</p>
                </div>
              </div>

              {/* Story Array (Grid) */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div className="bg-neutral-900/80 border border-neutral-800 rounded-2xl p-6">
                  <h3 className="text-blue-400 text-sm font-semibold mb-3 flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-blue-500"></span> Modern Parable
                  </h3>
                  <p className="text-neutral-400 text-sm leading-relaxed">{response.story}</p>
                </div>
                
                <div className="bg-neutral-900/80 border border-neutral-800 rounded-2xl p-6">
                   <h3 className="text-emerald-400 text-sm font-semibold mb-3 flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-emerald-500"></span> Connection to You
                  </h3>
                  <p className="text-neutral-400 text-sm leading-relaxed">{response.connection}</p>
                </div>
              </div>

              {/* Actionable Steps */}
              <div className="bg-neutral-900/40 border border-orange-500/10 rounded-2xl p-6 md:p-8">
                <h3 className="text-orange-400 text-sm font-semibold mb-5 flex items-center gap-2">
                  <span className="w-2 h-2 rounded-full bg-orange-500"></span> Actionable Path Forward
                </h3>
                <ul className="space-y-4">
                  {response.actionable_steps?.map((step: string, i: number) => (
                    <li key={i} className="flex gap-4 items-start group">
                      <div className="flex-shrink-0 w-8 h-8 rounded-full bg-orange-500/10 border border-orange-500/20 text-orange-400 flex items-center justify-center text-sm font-bold mt-0.5 group-hover:bg-orange-500 group-hover:text-white transition-colors">
                        {i + 1}
                      </div>
                      <p className="text-neutral-300 leading-relaxed pt-1 text-sm md:text-base">{step}</p>
                    </li>
                  ))}
                </ul>
              </div>
              
            </div>
          )}

        </div>
      </section>
    </main>
  );
}
