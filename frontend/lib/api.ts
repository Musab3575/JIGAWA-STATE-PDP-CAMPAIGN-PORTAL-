export const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export function authHeaders(): HeadersInit {
  if (typeof window === "undefined") return {};
  const token = localStorage.getItem("campaign_token");
  return token ? { Authorization: `Bearer ${token}` } : {};
}

export async function apiGet<T>(path: string): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, {
    cache: "no-store",
    headers: authHeaders(),
  });
  if (!response.ok) {
    throw new Error(response.status === 401
      ? "Your session has expired."
      : "The requested information could not be loaded.");
  }
  return response.json();
}
