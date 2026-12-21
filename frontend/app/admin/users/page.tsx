"use client";

import { useEffect, useState } from "react";
import AdminShell from "@/components/AdminShell";
import { apiGet, apiPatch, apiPost } from "@/lib/api";

type User = { id: number; name: string; email: string; role: string; is_active: boolean };

const roles = [
  "Super Administrator",
  "System Administrator",
  "Director General",
  "Secretary",
  "Campaign Council Member",
  "Directorate Director",
  "Directorate Officer",
  "Finance Officer",
  "Membership Officer",
  "Read-Only Auditor",
  "Public User",
];

export default function UsersPage() {
  const [items, setItems] = useState<User[]>([]);
  const [error, setError] = useState("");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("Directorate Officer");

  useEffect(() => { apiGet<User[]>("/api/v1/users").then(setItems).catch((reason: Error) => setError(reason.message)); }, []);

  async function createUser(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const created = await apiPost<User>("/api/v1/users", { name, email, password, role, is_active: true });
      setItems((current) => [...current, created].sort((a, b) => a.name.localeCompare(b.name)));
      setName("");
      setEmail("");
      setPassword("");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not create the user.");
    }
  }

  async function updateRole(id: number, nextRole: string) {
    try {
      const updated = await apiPatch<User>(`/api/v1/users/${id}`, { role: nextRole });
      setItems((current) => current.map((item) => item.id === id ? updated : item));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not update the role.");
    }
  }

  async function toggleActive(id: number, isActive: boolean) {
    try {
      const updated = await apiPatch<User>(`/api/v1/users/${id}`, { is_active: !isActive });
      setItems((current) => current.map((item) => item.id === id ? updated : item));
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Could not update the account.");
    }
  }

  return (
    <AdminShell title="Users and Roles">
      {error && <div className="mb-5 rounded-lg border border-red-200 bg-red-50 p-4 text-sm text-red-700">{error}</div>}
      <form onSubmit={createUser} className="mb-6 grid max-w-5xl gap-3 rounded-xl border border-zinc-200 bg-white p-4 md:grid-cols-2 xl:grid-cols-5">
        <input required value={name} onChange={(event) => setName(event.target.value)} placeholder="Full name" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <input required type="email" value={email} onChange={(event) => setEmail(event.target.value)} placeholder="Email" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <input required type="password" minLength={12} value={password} onChange={(event) => setPassword(event.target.value)} placeholder="Initial password" className="rounded-lg border border-zinc-300 px-3 py-3 text-sm" />
        <select value={role} onChange={(event) => setRole(event.target.value)} className="rounded-lg border border-zinc-300 px-3 py-3 text-sm">{roles.map((item)=><option key={item}>{item}</option>)}</select>
        <button className="rounded-lg bg-red-700 px-4 py-3 text-sm font-semibold text-white">Create user</button>
      </form>
      <div className="overflow-x-auto rounded-xl border border-zinc-200 bg-white"><table className="w-full min-w-[760px] text-left text-sm"><thead className="border-b bg-zinc-50"><tr>{["Name","Email","Role","Status","Actions"].map((header)=><th key={header} className="px-4 py-3">{header}</th>)}</tr></thead><tbody>{items.map((item)=><tr key={item.id} className="border-b last:border-0"><td className="px-4 py-3 font-medium">{item.name}</td><td className="px-4 py-3">{item.email}</td><td className="px-4 py-3"><select value={item.role} onChange={(event) => updateRole(item.id, event.target.value)} className="max-w-[220px] rounded border border-zinc-300 px-2 py-2">{roles.map((roleName)=><option key={roleName}>{roleName}</option>)}</select></td><td className="px-4 py-3">{item.is_active ? "Active" : "Deactivated"}</td><td className="px-4 py-3"><button onClick={() => toggleActive(item.id, item.is_active)} className="rounded border px-3 py-2">{item.is_active ? "Deactivate" : "Activate"}</button></td></tr>)}</tbody></table></div>
    </AdminShell>
  );
}
