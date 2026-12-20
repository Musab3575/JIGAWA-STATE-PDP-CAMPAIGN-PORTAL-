"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

export default function LoginPage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function login(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError("");
    const form = new FormData(event.currentTarget);
    const response = await fetch("http://localhost:8000/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(form)),
    });
    const data = await response.json();
    setLoading(false);
    if (!response.ok) {
      setError(data.detail || "Unable to sign in.");
      return;
    }
    localStorage.setItem("campaign_token", data.access_token);
    router.push("/admin");
  }

  return (
    <main className="grid min-h-screen place-items-center bg-zinc-100 px-5">
      <form onSubmit={login} className="w-full max-w-md rounded-2xl border border-zinc-200 bg-white p-8 shadow-lg">
        <a href="/" className="text-sm font-semibold text-red-700">← Home</a>
        <div className="mt-5 grid h-12 w-12 place-items-center rounded-full bg-red-700 font-bold text-white">PDP</div>
        <h1 className="mt-5 text-3xl font-bold">Secure Portal Login</h1>
        <p className="mt-2 text-sm text-zinc-500">Authorised organisational personnel only.</p>
        {error && <div className="mt-5 rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700">{error}</div>}
        <label className="mt-6 grid gap-2 text-sm font-semibold">Email<input name="email" type="email" required className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
        <label className="mt-4 grid gap-2 text-sm font-semibold">Password<input name="password" type="password" required minLength={8} className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
        <button disabled={loading} className="mt-6 w-full rounded-lg bg-red-700 px-5 py-3 font-semibold text-white disabled:opacity-60">{loading ? "Signing in..." : "Sign in"}</button>
      </form>
    </main>
  );
}
