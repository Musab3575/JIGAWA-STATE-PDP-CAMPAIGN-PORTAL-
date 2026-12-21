"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Geography = { id: number; level: string; name: string; parent_id?: number | null; is_verified: boolean };

export default function GeographyPage() {
  const [items, setItems] = useState<Geography[]>([]);
  const [error, setError] = useState("");
  const [level, setLevel] = useState("LGA");
  const [name, setName] = useState("");
  useEffect(() => { apiGet<Geography[]>("/api/v1/geography").then(setItems).catch((reason: Error) => setError(reason.message)); }, []);

  async function createGeography(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<Geography>("/api/v1/geography", { level, name, is_verified: false });
      setItems((current) => [...current, created].sort((a, b) => `${a.level}${a.name}`.localeCompare(`${b.level}${b.name}`)));
      setName("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not add the geography record.");
    }
  }

  return (
    <AdminShell title="Geography Administration">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createGeography} className="mb-4 grid max-w-2xl gap-3 rounded-xl border border-zinc-200 bg-white p-4 sm:grid-cols-[150px_1fr_auto]">
        <select value={level} onChange={(event) => setLevel(event.target.value)} className="rounded-lg border border-zinc-300 px-3 py-3 text-sm"><option>State</option><option>LGA</option><option>Ward</option><option>Polling Unit</option></select>
        <input required value={name} onChange={(event) => setName(event.target.value)} placeholder="Verified record name" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Add record</button>
      </form>
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white"><table className="w-full min-w-[560px] text-left text-sm"><thead className="border-b bg-zinc-50"><tr>{["Level","Name","Verification"].map((header)=><th key={header} className="px-4 py-3">{header}</th>)}</tr></thead><tbody>{items.map((item)=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3">{item.level}</td><td className="px-4 py-3 font-medium">{item.name}</td><td className="px-4 py-3">{item.is_verified ? "Verified" : "Pending verification"}</td></tr>)}</tbody></table>{!items.length && <div className="p-8 text-center text-zinc-500">No geography records loaded.</div>}</div>
    </AdminShell>
  );
}
