"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

type Stats = Record<string, number>;

export default function AdminPage() {
  const router = useRouter();
  const [stats, setStats] = useState<Stats | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    const token = localStorage.getItem("campaign_token");
    if (!token) {
      router.push("/login");
      return;
    }
    fetch("http://localhost:8000/api/dashboard", {
      headers: { Authorization: `Bearer ${token}` },
    }).then(async (response) => {
      if (response.status === 401) {
        localStorage.removeItem("campaign_token");
        router.push("/login");
        return;
      }
      if (!response.ok) throw new Error("Dashboard data is unavailable.");
      setStats(await response.json());
    }).catch((reason: Error) => setError(reason.message));
  }, [router]);

  return (
    <main className="min-h-screen bg-zinc-100">
      <aside className="fixed hidden h-screen w-64 bg-red-950 p-6 text-white md:block">
        <p className="font-bold">Jigawa PDP 2027</p>
        <nav className="mt-10 grid gap-2 text-sm">
          {["Overview", "Campaign Council", "Directorates", "Membership", "Events", "Announcements"].map((item) => (
            <button key={item} className="rounded-lg px-3 py-3 text-left text-red-100 hover:bg-white/10">{item}</button>
          ))}
        </nav>
        <button onClick={() => { localStorage.removeItem("campaign_token"); router.push("/login"); }} className="absolute bottom-6 left-6 rounded-lg border border-white/20 px-4 py-2 text-sm">Sign out</button>
      </aside>
      <div className="md:ml-64">
        <header className="flex h-16 items-center border-b border-zinc-200 bg-white px-6">
          <h1 className="font-bold">Administration Overview</h1>
        </header>
        <section className="p-6">
          {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
          {!stats ? (
            <div className="rounded-xl border border-zinc-200 bg-white p-8 text-zinc-500">Loading dashboard...</div>
          ) : (
            <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
              {[
                ["Campaign Council", stats.council_members],
                ["Directorates", stats.directorates],
                ["Registered Membership", stats.memberships],
                ["Pending Membership", stats.pending_memberships],
                ["Published Events", stats.published_events],
                ["Tasks", stats.tasks],
              ].map(([label, value]) => (
                <article key={String(label)} className="rounded-xl border border-zinc-200 bg-white p-5 shadow-sm">
                  <p className="text-sm text-zinc-500">{label}</p>
                  <p className="mt-2 text-3xl font-bold text-red-800">{value}</p>
                </article>
              ))}
            </div>
          )}
        </section>
      </div>
    </main>
  );
}
