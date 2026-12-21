"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Directorate = { id: number; name: string; description?: string; director_name?: string };

export default function DirectoratesPage() {
  const [items, setItems] = useState<Directorate[]>([]);
  const [error, setError] = useState("");
  const [name, setName] = useState("");
  const [directorName, setDirectorName] = useState("");
  async function createDirectorate(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<Directorate>("/api/directorates", { name, director_name: directorName, is_active: true });
      setItems((current) => [...current, created].sort((a, b) => a.name.localeCompare(b.name)));
      setName("");
      setDirectorName("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not add the directorate.");
    }
  }
  useEffect(() => { apiGet<Directorate[]>("/api/v1/directorates").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Directorates">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createDirectorate} className="mb-4 grid max-w-2xl gap-3 rounded-xl border border-zinc-200 bg-white p-4 sm:grid-cols-[1fr_1fr_auto]"><input required value={name} onChange={(event) => setName(event.target.value)} placeholder="Directorate name" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><input value={directorName} onChange={(event) => setDirectorName(event.target.value)} placeholder="Director name" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Add directorate</button></form>
      <div className="grid gap-4 md:grid-cols-2">{items.map(item=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-5"><h2 className="font-bold">{item.name}</h2>{item.director_name && <p className="mt-1 text-sm text-red-700">{item.director_name}</p>}{item.description && <p className="mt-3 text-sm text-zinc-600">{item.description}</p>}</article>)}</div>
      {!items.length && <div className="rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No directorates have been created.</div>}
    </AdminShell>
  );
}
