import { useState } from "react";
import { adminLogin } from "../api/backend";

export default function AdminPanel() {
  const [user, setUser] = useState("");
  const [pass, setPass] = useState("");
  const [token, setToken] = useState("");

  async function login() {
    const res = await adminLogin(user, pass);
    if (res.access_token) {
      setToken(res.access_token);
      alert("Admin logged in successfully!");
    } else {
      alert("Login failed");
    }
  }

  return (
    <div className="flex flex-col items-center justify-center h-[80vh] text-center">
      <h2 className="text-2xl font-bold mb-4">Admin Login</h2>
      {!token ? (
        <div className="flex flex-col gap-3 w-64">
          <input
            value={user}
            onChange={(e) => setUser(e.target.value)}
            placeholder="Username"
            className="p-2 rounded bg-gray-800"
          />
          <input
            value={pass}
            onChange={(e) => setPass(e.target.value)}
            placeholder="Password"
            type="password"
            className="p-2 rounded bg-gray-800"
          />
          <button onClick={login} className="bg-blue-600 py-2 rounded hover:bg-blue-700">
            Login
          </button>
        </div>
      ) : (
        <div>
          <p className="text-green-400 mt-4">✅ Logged in successfully!</p>
        </div>
      )}
    </div>
  );
}
