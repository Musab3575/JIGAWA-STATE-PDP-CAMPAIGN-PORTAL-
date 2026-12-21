"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Request = { id: number; reference: string; description: string; amount: number; category: string; status: string };

export default function FinancePage() {
  const [items, setItems] = useState<Request[]>([]);
  const [error, setError] = useState("");
  const [description, setDescription] = useState("");
  const [amount, setAmount] = useState("");
  const [category, setCategory] = useState("");
  async function createRequest(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<Request>("/api/v1/finance/requests", { description, amount: Number(amount), category });
      setItems((current) => [created, ...current]);
      setDescription("");
      setAmount("");
      setCategory("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not create the financial request.");
    }
  }
  async function decide(id: number, decision: "Approved" | "Rejected") {
    setError("");
    try {
      const updated = await apiPost<Request>(`/api/v1/finance/requests/${id}/decision`, { decision });
      setItems((current) => current.map((item) => item.id === id ? updated : item));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not record the decision.");
    }
  }
  useEffect(() => { apiGet<Request[]>("/api/v1/finance/requests").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Finance">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createRequest} className="mb-4 grid max-w-4xl gap-3 rounded-xl border border-zinc-200 bg-white p-4 md:grid-cols-[1fr_140px_180px_auto]"><input required value={description} onChange={(event) => setDescription(event.target.value)} placeholder="Request description" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><input required type="number" min="0.01" step="0.01" value={amount} onChange={(event) => setAmount(event.target.value)} placeholder="Amount" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><input required value={category} onChange={(event) => setCategory(event.target.value)} placeholder="Category" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" /><button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Submit request</button></form>
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white"><table className="w-full min-w-[760px] text-left text-sm"><thead className="border-b bg-zinc-50"><tr>{["Reference","Description","Amount","Category","Status","Actions"].map(h=><th key={h} className="px-4 py-3">{h}</th>)}</tr></thead><tbody>{items.map(item=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3 font-mono text-xs">{item.reference}</td><td className="px-4 py-3">{item.description}</td><td className="px-4 py-3">{Number(item.amount).toLocaleString()}</td><td className="px-4 py-3">{item.category}</td><td className="px-4 py-3">{item.status}</td><td className="px-4 py-3"><div className="flex gap-2"><button onClick={() => decide(item.id, "Approved")} disabled={item.status !== "Submitted"} className="rounded bg-green-700 px-3 py-2 text-white disabled:opacity-40">Approve</button><button onClick={() => decide(item.id, "Rejected")} disabled={item.status !== "Submitted"} className="rounded border border-red-300 px-3 py-2 text-red-700 disabled:opacity-40">Reject</button></div></td></tr>)}</tbody></table>{!items.length && <div className="p-8 text-center text-zinc-500">No financial requests.</div>}</div>
    </AdminShell>
  );
}
