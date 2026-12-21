"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

type Request = { id: number; reference: string; description: string; amount: number; category: string; status: string };

export default function FinancePage() {
  const [items, setItems] = useState<Request[]>([]);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Request[]>("/api/v1/finance/requests").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Finance">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white"><table className="w-full text-left text-sm"><thead className="border-b bg-zinc-50"><tr>{["Reference","Description","Amount","Category","Status"].map(h=><th key={h} className="px-4 py-3">{h}</th>)}</tr></thead><tbody>{items.map(item=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3 font-mono text-xs">{item.reference}</td><td className="px-4 py-3">{item.description}</td><td className="px-4 py-3">{Number(item.amount).toLocaleString()}</td><td className="px-4 py-3">{item.category}</td><td className="px-4 py-3">{item.status}</td></tr>)}</tbody></table>{!items.length && <div className="p-8 text-center text-zinc-500">No financial requests.</div>}</div>
    </AdminShell>
  );
}
