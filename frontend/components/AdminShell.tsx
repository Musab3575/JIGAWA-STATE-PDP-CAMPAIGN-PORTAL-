"use client";

import Link from "next/link";
import { useState } from "react";
import { usePathname, useRouter } from "next/navigation";

const links = [
  ["Overview", "/admin"],
  ["Users and Roles", "/admin/users"],
  ["Campaign Council", "/admin/council"],
  ["Directorates", "/admin/directorates"],
  ["Geography", "/admin/geography"],
  ["Membership", "/admin/membership"],
  ["Meetings", "/admin/meetings"],
  ["Tasks", "/admin/tasks"],
  ["Finance", "/admin/finance"],
  ["Notifications", "/admin/notifications"],
  ["News and CMS", "/admin/cms"],
  ["Reports", "/admin/reports"],
];

export default function AdminShell({ title, children }: { title: string; children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const [menuOpen, setMenuOpen] = useState(false);

  function signOut() {
    localStorage.removeItem("campaign_token");
    localStorage.removeItem("campaign_refresh_token");
    router.push("/login");
  }

  return (
    <main className="min-h-screen bg-zinc-100">
      {menuOpen && <button aria-label="Close navigation" className="fixed inset-0 z-40 bg-black/40 md:hidden" onClick={() => setMenuOpen(false)} />}
      <aside className={`${menuOpen ? "translate-x-0" : "-translate-x-full"} fixed z-50 h-screen w-64 bg-red-950 p-6 text-white transition-transform md:translate-x-0`}>
        <p className="text-sm font-bold leading-tight">MUSTAPHA SULE LAMIDO 3037</p>
        <p className="mt-1 text-xs text-red-200">SANTURAKIN DUTSE</p>
        <nav className="mt-10 grid gap-1 text-sm">
          {links.map(([label, href]) => (
            <Link
              key={href}
              href={href}
              onClick={() => setMenuOpen(false)}
              className={`rounded-lg px-3 py-3 ${pathname === href ? "bg-white/15 text-white" : "text-red-100 hover:bg-white/10"}`}
            >
              {label}
            </Link>
          ))}
        </nav>
        <button onClick={signOut} className="absolute bottom-6 left-6 rounded-lg border border-white/20 px-4 py-2 text-sm">Sign out</button>
      </aside>
      <div className="md:ml-64">
        <header className="flex h-16 items-center gap-3 border-b border-zinc-200 bg-white px-4 md:px-6">
          <button aria-label="Open navigation" className="grid h-10 w-10 place-items-center rounded-lg border border-zinc-200 md:hidden" onClick={() => setMenuOpen(true)}>
            <span aria-hidden="true" className="text-xl">☰</span>
          </button>
          <h1 className="font-bold">{title}</h1>
        </header>
        <section className="p-6">{children}</section>
      </div>
    </main>
  );
}
