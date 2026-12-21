"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPost } from "@/lib/api";

type Task = { id: number; title: string; status: string; priority: string; due_date?: string };

export default function TasksPage() {
  const [items, setItems] = useState<Task[]>([]);
  const [error, setError] = useState("");
  const [title, setTitle] = useState("");
  async function createTask(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<Task>("/api/v1/tasks", { title, status: "Pending", priority: "Normal" });
      setItems((current) => [created, ...current]);
      setTitle("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not create the task.");
    }
  }
  useEffect(() => { apiGet<Task[]>("/api/v1/tasks").then(setItems).catch((e: Error) => setError(e.message)); }, []);
  return (
    <AdminShell title="Tasks and Activities">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createTask} className="mb-4 flex max-w-xl gap-2"><input required value={title} onChange={(event) => setTitle(event.target.value)} placeholder="New task title" className="flex-1 rounded-lg border border-zinc-300 bg-white px-3 py-3 text-sm" /><button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Create task</button></form>
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white"><table className="w-full text-left text-sm"><thead className="border-b bg-zinc-50"><tr>{["Task","Priority","Due","Status"].map(h=><th key={h} className="px-4 py-3">{h}</th>)}</tr></thead><tbody>{items.map(item=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3 font-medium">{item.title}</td><td className="px-4 py-3">{item.priority}</td><td className="px-4 py-3">{item.due_date || "Not set"}</td><td className="px-4 py-3">{item.status}</td></tr>)}</tbody></table>{!items.length && <div className="p-8 text-center text-zinc-500">No tasks assigned.</div>}</div>
    </AdminShell>
  );
}
