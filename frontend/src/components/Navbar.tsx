import { Menu } from "lucide-react";
import ThemeToggle from "./ThemeToggle";

interface Props {
  onMenuClick: () => void;
}

export default function Navbar({ onMenuClick }: Props) {
  return (
    <div className="flex items-center justify-between p-4 bg-gray-900 shadow-md border-b border-gray-800">
      <div className="flex items-center gap-2">
        <button onClick={onMenuClick} className="md:hidden">
          <Menu className="w-6 h-6" />
        </button>
        <h1 className="text-xl font-bold">MyCollege Chatbot</h1>
      </div>
      <ThemeToggle />
    </div>
  );
}
