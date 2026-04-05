import { useState, useRef, useEffect } from "react";
import { motion } from "framer-motion";
import GlassPanel from "@/components/GlassPanel";

interface Message {
  role: "user" | "assistant";
  content: string;
}

const WELCOME = "👋 Welcome aboard, Space Cadet! I'm your Zero-G AI Assistant. Ask me anything about space, astronomy, rockets, or the cosmos. Note: AI integration requires a configured API key.";

export default function AssistantPage() {
  const [messages, setMessages] = useState<Message[]>([{ role: "assistant", content: WELCOME }]);
  const [input, setInput] = useState("");
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: "smooth" }); }, [messages]);

  const send = () => {
    if (!input.trim()) return;
    const userMsg: Message = { role: "user", content: input.trim() };
    setMessages(prev => [...prev, userMsg, {
      role: "assistant",
      content: "🛰️ AI integration is not yet configured. Connect a backend with an API key to enable intelligent responses. For now, I'm just a placeholder orbiting silently."
    }]);
    setInput("");
  };

  return (
    <div className="flex flex-col h-[calc(100vh-4rem)] max-h-[800px]">
      <h1 className="text-3xl font-heading font-bold gradient-text mb-4">Zero-G AI Assistant</h1>

      <GlassPanel className="border-warning/30 mb-4 py-3">
        <p className="text-warning text-xs">⚠️ No AI key configured. Connect a backend to enable intelligent responses.</p>
      </GlassPanel>

      <div className="flex-1 overflow-y-auto scrollbar-custom space-y-3 mb-4">
        {messages.map((m, i) => (
          <motion.div
            key={i}
            initial={{ opacity: 0, y: 12 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
            className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}
          >
            <div className={`glass-panel max-w-[80%] text-sm ${m.role === "user" ? "bg-primary/10 border-primary/20" : ""}`}>
              {m.content}
            </div>
          </motion.div>
        ))}
        <div ref={bottomRef} />
      </div>

      <div className="flex gap-2">
        <input
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === "Enter" && send()}
          placeholder="Type a question or paste an image URL…"
          className="flex-1 glass-panel px-4 py-3 text-sm text-foreground bg-transparent rounded-lg focus:outline-none focus:ring-2 focus:ring-primary/50"
        />
        <button onClick={send} className="glass-panel px-6 py-3 text-sm font-medium text-primary hover:bg-primary/10 transition-colors">Send</button>
        <button onClick={() => setMessages([{ role: "assistant", content: WELCOME }])} className="glass-panel px-4 py-3 text-sm text-muted-foreground hover:text-foreground transition-colors">Clear</button>
      </div>
    </div>
  );
}
