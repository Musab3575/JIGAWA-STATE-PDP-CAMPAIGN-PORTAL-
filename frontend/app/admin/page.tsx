"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import AdminShell from "@/components/AdminShell";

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
    <AdminShell title="Administration Overview">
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
    </AdminShell>
  );
}
