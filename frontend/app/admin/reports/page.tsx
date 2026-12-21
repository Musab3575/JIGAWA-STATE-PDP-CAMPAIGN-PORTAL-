"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet } from "@/lib/api";

export default function ReportsPage() {
  const [report, setReport] = useState<Record<string, unknown> | null>(null);
  const [error, setError] = useState("");
  useEffect(() => { apiGet<Record<string, unknown>>("/api/v1/reports/overview").then(setReport).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Reports and Analytics">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      {!report ? <div className="rounded-xl border border-zinc-200 bg-white p-8 text-zinc-500">Loading report...</div> : <pre className="overflow-auto rounded-xl border border-zinc-200 bg-white p-6 text-sm">{JSON.stringify(report, null, 2)}</pre>}
    </AdminShell>
  );
}
