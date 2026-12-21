"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Announcement = { id: number; title: string; body: string; status: string; published_at?: string };

export default function CmsPage() {
  const [items, setItems] = useState<Announcement[]>([]);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  const [body, setBody] = useState("");

  useEffect(() => { apiGet<Announcement[]>("/api/announcements").then(setItems).catch((reason: Error) => setError(reason.message)); }, []);

  async function create(status: "draft" | "published") {
    setError("");
    try {
      const created = await apiPost<Announcement>("/api/announcements", { title, body, status });
      setItems((current) => [created, ...current]);
      setTitle("");
      setBody("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not save the announcement.");
    }
  }

  return (
    <AdminShell title="News and Announcements CMS">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="mb-6 grid max-w-3xl gap-3 rounded-xl border border-zinc-200 bg-white p-5">
        <input required value={title} onChange={(event) => setTitle(event.target.value)} placeholder="Announcement title" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <textarea required value={body} onChange={(event) => setBody(event.target.value)} placeholder="Announcement content" rows={5} className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <div className="flex gap-2"><button onClick={() => create("draft")} className="rounded-lg border border-zinc-300 px-4 py-3 text-sm font-semibold">Save draft</button><button onClick={() => create("published")} className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Publish approved content</button></div>
      </div>
      <div className="grid gap-4 md:grid-cols-2">{items.map((item)=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-5"><p className="text-xs font-bold uppercase text-red-700">{item.status}</p><h2 className="mt-2 font-bold">{item.title}</h2><p className="mt-2 text-sm text-zinc-600">{item.body}</p></article>)}</div>
    </AdminShell>
  );
}
