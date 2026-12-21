"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPatch, API_URL, authHeaders } from "@/lib/api";

type Membership = { id: number; full_name: string; phone: string; lga: string; ward?: string; reference?: string; application_status: string };

export default function MembershipAdminPage() {
  const [items, setItems] = useState<Membership[]>([]);
  const [error, setError] = useState("");
  const [query, setQuery] = useState("");
  useEffect(() => { apiGet<Membership[]>("/api/v1/memberships").then(setItems).catch((e: Error) => setError(e.message)); }, []);

  async function review(id: number, status: string) {
    setError("");
    try {
      const updated = await apiPatch<Membership>(`/api/membership/${id}`, { status });
      setItems((current) => current.map((item) => item.id === id ? updated : item));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not update membership.");
    }
  }

  async function openCard(id: number) {
    const response = await fetch(`${API_URL}/api/v1/memberships/${id}/supporter-card`, { headers: authHeaders() });
    if (!response.ok) {
      setError("Could not generate the approved supporter card.");
      return;
    }
    const blob = await response.blob();
    window.open(URL.createObjectURL(blob), "_blank", "noopener,noreferrer");
  }

  const filtered = items.filter((item) =>
    `${item.full_name} ${item.phone} ${item.lga} ${item.reference || ""}`.toLowerCase().includes(query.toLowerCase())
  );

  return (
    <AdminShell title="Membership Applications">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search name, phone, LGA or reference" className="mb-4 w-full max-w-lg rounded-lg border border-zinc-300 bg-white px-3 py-3 text-sm" />
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white">
        <table className="w-full min-w-[760px] text-left text-sm">
          <thead className="border-b bg-zinc-50"><tr>{["Reference","Name","Phone","LGA","Status","Actions"].map((h)=><th key={h} className="px-4 py-3">{h}</th>)}</tr></thead>
          <tbody>{filtered.map((item)=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3">{item.reference || "Pending"}</td><td className="px-4 py-3 font-medium">{item.full_name}</td><td className="px-4 py-3">{item.phone}</td><td className="px-4 py-3">{item.lga}</td><td className="px-4 py-3"><span className="rounded-full bg-amber-100 px-2 py-1 text-xs text-amber-800">{item.application_status}</span></td><td className="px-4 py-3"><div className="flex flex-wrap gap-2"><button onClick={() => review(item.id, "Under Review")} className="rounded border px-2 py-1">Review</button><button onClick={() => review(item.id, "Approved")} className="rounded bg-green-700 px-2 py-1 text-white">Approve</button><button onClick={() => review(item.id, "Rejected")} className="rounded border border-red-300 px-2 py-1 text-red-700">Reject</button>{item.application_status === "Approved" && <button onClick={() => openCard(item.id)} className="rounded border border-red-300 px-2 py-1 text-red-700">Card</button>}</div></td></tr>)}</tbody>
        </table>
        {!items.length && <div className="p-8 text-center text-zinc-500">No membership applications.</div>}
      </div>
    </AdminShell>
  );
}
