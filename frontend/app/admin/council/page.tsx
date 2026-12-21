"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

type Member = { id: number; name: string; title?: string; position?: string; is_active: boolean };

export default function CouncilAdminPage() {
  const [items, setItems] = useState<Member[]>([]);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Member[]>("/api/v1/council").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Campaign Council">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">{items.map(item=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-5"><h2 className="font-bold">{item.title ? `${item.title} ` : ""}{item.name}</h2>{item.position && <p className="mt-1 text-sm text-red-700">{item.position}</p>}</article>)}</div>
      {!items.length && <div className="rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No authorised public council records.</div>}
    </AdminShell>
  );
}
