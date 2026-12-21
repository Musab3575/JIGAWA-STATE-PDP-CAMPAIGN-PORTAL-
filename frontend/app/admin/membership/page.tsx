"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

type Membership = { id: number; full_name: string; phone: string; lga: string; ward?: string; reference?: string; application_status: string };

export default function MembershipAdminPage() {
  const [items, setItems] = useState<Membership[]>([]);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Membership[]>("/api/v1/memberships").then(setItems).catch((e: Error) => setError(e.message)); }, []);

  return (
    <AdminShell title="Membership Applications">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white">
        <table className="w-full text-left text-sm">
          <thead className="border-b bg-zinc-50"><tr>{["Reference","Name","Phone","LGA","Status"].map((h)=><th key={h} className="px-4 py-3">{h}</th>)}</tr></thead>
          <tbody>{items.map((item)=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3">{item.reference || "Pending"}</td><td className="px-4 py-3 font-medium">{item.full_name}</td><td className="px-4 py-3">{item.phone}</td><td className="px-4 py-3">{item.lga}</td><td className="px-4 py-3"><span className="rounded-full bg-amber-100 px-2 py-1 text-xs text-amber-800">{item.application_status}</span></td></tr>)}</tbody>
        </table>
        {!items.length && <div className="p-8 text-center text-zinc-500">No membership applications.</div>}
      </div>
    </AdminShell>
  );
}
