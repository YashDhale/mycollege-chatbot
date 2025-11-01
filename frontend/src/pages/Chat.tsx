import { useState } from "react";
import ChatBubble from "../components/ChatBubble";
import ChatInput from "../components/ChatInput";

export default function Chat() {
  const [messages, setMessages] = useState([
    { sender: "bot", text: "Hello! How can I assist you today?" },
  ]);
  const [loading, setLoading] = useState(false);

  const handleSend = async (text: string) => {
    if (!text.trim()) return;

    // add user message
    const newMessages = [...messages, { sender: "user", text }];
    setMessages(newMessages);
    setLoading(true);

    try {
      // 👇 send to backend
      const res = await fetch("http://localhost:8000/chat/query", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: text }),
      });

      const data = await res.json();

      // 👇 extract answer (fallback if error)
      const botReply =
        data.answer ||
        "Sorry, I couldn’t generate a response. Please try again later.";

      setMessages([...newMessages, { sender: "bot", text: botReply }]);
    } catch (err) {
      console.error("Error sending message:", err);
      setMessages([
        ...newMessages,
        { sender: "bot", text: "Oops! Something went wrong." },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-[calc(100vh-4rem)] bg-gray-900 border border-gray-800 rounded-xl p-4">
      <div className="flex-1 overflow-y-auto space-y-4 mb-2">
        {messages.map((msg, idx) => (
          <ChatBubble key={idx} sender={msg.sender} text={msg.text} />
        ))}

        {loading && (
          <div className="text-gray-400 text-sm italic animate-pulse">
            Thinking...
          </div>
        )}
      </div>

      <ChatInput onSend={handleSend} />
    </div>
  );
}
