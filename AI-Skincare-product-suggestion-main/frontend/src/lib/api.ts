const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("access_token");
}

export function setToken(token: string) {
  localStorage.setItem("access_token", token);
}

export function clearToken() {
  localStorage.removeItem("access_token");
}

export async function signup(name: string, email: string, password: string) {
  const res = await fetch(`${API_BASE_URL}/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name, email, password }),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Signup failed");
  }
  return res.json();
}

export async function login(email: string, password: string) {
  const res = await fetch(`${API_BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Login failed");
  }
  return res.json();
}

export async function analyzeSkin(formData: FormData) {
  const token = getToken();
  const res = await fetch(`${API_BASE_URL}/analyze/`, {
    method: "POST",
    headers: { Authorization: `Bearer ${token}` },
    body: formData,
  });
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Analysis failed");
  }
  return res.json();
}

export async function getRecommendations(skinProfileId: number) {
  const res = await fetch(`${API_BASE_URL}/recommendations/${skinProfileId}`);
  if (!res.ok) {
    throw new Error("Failed to fetch recommendations");
  }
  return res.json();
}

export async function getLiveRecommendations(skinProfileId: number, category: string, topN: number = 10) {
  const res = await fetch(
    `${API_BASE_URL}/search-agent/${skinProfileId}?category=${encodeURIComponent(category)}&top_n=${topN}`
  );
  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.detail || "Live search failed");
  }
  return res.json();
}