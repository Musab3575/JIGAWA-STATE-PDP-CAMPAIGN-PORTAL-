"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

type Notification = { id: number; title: string; body: string; type: string; is_read: boolean; created_at: string };

export default function NotificationsPage() {
  const [items, setItems] = useState<Notification[]>([]);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Notification[]>("/api/v1/notifications").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Notifications">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="grid gap-3">{items.map(item=><article key={item.id} className={`rounded-xl border p-5 ${item.is_read ? "border-zinc-200 bg-white" : "border-red-200 bg-red-50"}`}><p className="text-xs font-bold text-red-700">{item.type}</p><h2 className="mt-1 font-bold">{item.title}</h2><p className="mt-1 text-sm text-zinc-600">{item.body}</p></article>)}</div>
      {!items.length && <div className="rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No notifications.</div>}
    </AdminShell>
  );
}
