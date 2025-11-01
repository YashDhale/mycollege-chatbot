import React from "react";
import { Link, useLocation } from "react-router-dom";

const Sidebar: React.FC = () => {
  const location = useLocation();

  const linkClass = (path: string) =>
    `block py-2 px-4 rounded-md text-gray-300 hover:bg-gray-800 hover:text-white ${
      location.pathname === path ? "bg-gray-800 text-white" : ""
    }`;

  return (
    <div className="w-64 bg-gray-900 p-4 flex flex-col space-y-2">
      <h2 className="text-xl font-semibold mb-4 text-blue-400">Menu</h2>
      <Link to="/" className={linkClass("/")}>Chat</Link>
      <Link to="/admin" className={linkClass("/admin")}>Admin Panel</Link>
      <Link to="/analytics" className={linkClass("/analytics")}>Analytics</Link>
    </div>
  );
};

export default Sidebar;
