interface Props {
  sender: "user" | "bot";
  text: string;
}

export default function ChatBubble({ sender, text }: Props) {
  const isUser = sender === "user";
  return (
    <div
      className={`flex ${
        isUser ? "justify-end" : "justify-start"
      } items-start`}
    >
      <div
        className={`max-w-xs p-3 rounded-2xl text-sm ${
          isUser
            ? "bg-blue-600 text-white rounded-br-none"
            : "bg-gray-800 text-gray-200 rounded-bl-none"
        }`}
      >
        {text}
      </div>
    </div>
  );
}
