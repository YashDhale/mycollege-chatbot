const API = import.meta.env.VITE_API_URL;

export async function askChat(query: string, userId?: string) {
  const res = await fetch(`${API}/chat/query`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query, user_id: userId }),
  });
  return res.json();
}

export async function adminLogin(username: string, password: string) {
  const res = await fetch(`${API}/admin/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  return res.json();
}

export async function getAnalyticsSummary() {
  const res = await fetch(`${API}/analytics/summary`);
  return res.json();
}
