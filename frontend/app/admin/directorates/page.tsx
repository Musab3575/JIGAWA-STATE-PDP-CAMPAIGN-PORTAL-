"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

type Directorate = { id: number; name: string; description?: string; director_name?: string };

export default function DirectoratesPage() {
  const [items, setItems] = useState<Directorate[]>([]);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Directorate[]>("/api/v1/directorates").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Directorates">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="grid gap-4 md:grid-cols-2">{items.map(item=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-5"><h2 className="font-bold">{item.name}</h2>{item.director_name && <p className="mt-1 text-sm text-red-700">{item.director_name}</p>}{item.description && <p className="mt-3 text-sm text-zinc-600">{item.description}</p>}</article>)}</div>
      {!items.length && <div className="rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No directorates have been created.</div>}
    </AdminShell>
  );
}
