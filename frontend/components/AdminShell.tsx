"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";

const links = [
  ["Overview", "/admin"],
  ["Campaign Council", "/admin/council"],
  ["Directorates", "/admin/directorates"],
  ["Membership", "/admin/membership"],
  ["Meetings", "/admin/meetings"],
  ["Tasks", "/admin/tasks"],
  ["Finance", "/admin/finance"],
  ["Notifications", "/admin/notifications"],
  ["Reports", "/admin/reports"],
];

export default function AdminShell({ title, children }: { title: string; children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();

  function signOut() {
    localStorage.removeItem("campaign_token");
    router.push("/login");
  }

  return (
    <main className="min-h-screen bg-zinc-100">
      <aside className="fixed hidden h-screen w-64 bg-red-950 p-6 text-white md:block">
        <p className="font-bold">Jigawa PDP 2027</p>
        <nav className="mt-10 grid gap-1 text-sm">
          {links.map(([label, href]) => (
            <Link
              key={href}
              href={href}
              className={`rounded-lg px-3 py-3 ${pathname === href ? "bg-white/15 text-white" : "text-red-100 hover:bg-white/10"}`}
            >
              {label}
            </Link>
          ))}
        </nav>
        <button onClick={signOut} className="absolute bottom-6 left-6 rounded-lg border border-white/20 px-4 py-2 text-sm">Sign out</button>
      </aside>
      <div className="md:ml-64">
        <header className="flex h-16 items-center border-b border-zinc-200 bg-white px-6">
          <h1 className="font-bold">{title}</h1>
        </header>
        <section className="p-6">{children}</section>
      </div>
    </main>
  );
}
