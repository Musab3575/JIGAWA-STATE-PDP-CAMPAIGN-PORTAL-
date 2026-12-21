"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Meeting = { id: number; title: string; starts_at: string; venue?: string; status: string };

export default function MeetingsPage() {
  const [items, setItems] = useState<Meeting[]>([]);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  const [startsAt, setStartsAt] = useState("");
  async function createMeeting(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<Meeting>("/api/v1/meetings", { title, starts_at: startsAt });
      setItems((current) => [...current, created].sort((a, b) => a.starts_at.localeCompare(b.starts_at)));
      setTitle("");
      setStartsAt("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not create the meeting.");
    }
  }
  useEffect(() => { apiGet<Meeting[]>("/api/v1/meetings").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Meetings and Calendar">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createMeeting} className="mb-4 grid max-w-2xl gap-3 rounded-xl border border-zinc-200 bg-white p-4 sm:grid-cols-[1fr_220px_auto]"><input required value={title} onChange={(event) => setTitle(event.target.value)} placeholder="Meeting title" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><input required type="datetime-local" value={startsAt} onChange={(event) => setStartsAt(event.target.value)} className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Schedule</button></form>
      <div className="grid gap-4 md:grid-cols-2">{items.map((item)=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-5"><p className="text-xs font-bold uppercase text-red-700">{item.starts_at}</p><h2 className="mt-2 font-bold">{item.title}</h2><p className="mt-2 text-sm text-zinc-500">{item.venue || "Venue not recorded"} · {item.status}</p></article>)}</div>
      {!items.length && <div className="rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No meetings scheduled.</div>}
    </AdminShell>
  );
}
