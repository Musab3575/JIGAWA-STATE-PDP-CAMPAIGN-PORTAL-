import Link from "next/link";
import { API_URL } from "@/lib/api";

export const instant = false;

async function getJson(path: string) {
  try {
    const response = await fetch(`${API_URL}${path}`, { cache: "no-store" });
    return response.ok ? response.json() : [];
  } catch {
    return [];
  }
}

export default async function Home() {
  const [announcements, events] = await Promise.all([
    getJson("/api/announcements"),
    getJson("/api/events"),
  ]);

  return (
    <main className="min-h-screen bg-white">
      <header className="border-b border-red-100 bg-white">
        <nav className="mx-auto flex max-w-7xl items-center justify-between px-5 py-5">
          <Link href="/" className="flex items-center gap-3">
            <span className="grid h-11 w-11 place-items-center rounded-full bg-red-700 text-lg font-bold text-white">3037</span>
            <div><p className="font-bold text-red-800">MUSTAPHA SULE LAMIDO 3037</p><p className="text-xs text-zinc-500">SANTURAKIN DUTSE</p></div>
          </Link>
          <div className="hidden items-center gap-6 text-sm font-medium md:flex">
            <Link href="/about">About</Link>
            <Link href="/council">Campaign Council</Link>
            <Link href="/directorates">Directorates</Link>
            <Link href="/membership">Membership</Link>
            <Link href="/login" className="rounded-lg bg-red-700 px-4 py-2 text-white">Portal Login</Link>
          </div>
        </nav>
      </header>

      <section className="bg-gradient-to-br from-red-950 via-red-800 to-red-700 text-white">
        <div className="mx-auto grid max-w-7xl gap-10 px-5 py-20 md:grid-cols-[1.4fr_0.6fr]">
          <div>
            <p className="mb-4 text-sm font-semibold uppercase tracking-[0.2em] text-red-200">SANTURAKIN DUTSE</p>
            <h1 className="max-w-3xl text-4xl font-bold leading-tight md:text-6xl">Organising for a stronger democratic future.</h1>
            <p className="mt-6 max-w-2xl text-lg text-red-100">A coordinated organisational portal for programmes, administration and accountable public engagement.</p>
            <div className="mt-8 flex flex-wrap gap-3">
              <Link href="/membership" className="rounded-lg bg-white px-5 py-3 font-semibold text-red-800">Register Interest</Link>
              <Link href="/council" className="rounded-lg border border-white/40 px-5 py-3 font-semibold">View Campaign Council</Link>
            </div>
          </div>
          <div className="rounded-2xl border border-white/20 bg-white/10 p-6">
            <p className="text-sm text-red-200">2027 Campaign</p>
            <p className="mt-2 text-3xl font-bold">One Organisation</p>
            <p className="mt-2 text-3xl font-bold">One Direction</p>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-5 py-16">
        <p className="text-sm font-bold uppercase tracking-wider text-red-700">Official Updates</p>
        <h2 className="mt-2 text-3xl font-bold">Announcements</h2>
        {announcements.length ? (
          <div className="mt-8 grid gap-5 md:grid-cols-3">
            {announcements.slice(0, 6).map((item: { id: number; title: string; body: string }) => (
              <article key={item.id} className="rounded-xl border border-zinc-200 p-6 shadow-sm">
                <h3 className="font-bold">{item.title}</h3><p className="mt-3 text-sm text-zinc-600">{item.body}</p>
              </article>
            ))}
          </div>
        ) : <div className="mt-8 rounded-xl border border-dashed border-zinc-300 p-8 text-center text-zinc-500">No approved announcements are currently published.</div>}
      </section>

      <section className="border-t border-zinc-200 bg-zinc-50">
        <div className="mx-auto max-w-7xl px-5 py-16">
          <p className="text-sm font-bold uppercase tracking-wider text-red-700">Programme Calendar</p>
          <h2 className="mt-2 text-3xl font-bold">Upcoming Events</h2>
          {events.length ? (
            <div className="mt-8 grid gap-5 md:grid-cols-3">
              {events.slice(0, 6).map((item: { id: number; title: string; location?: string; starts_at: string }) => (
                <article key={item.id} className="rounded-xl bg-white p-6 shadow-sm">
                  <p className="text-xs font-bold uppercase text-red-700">{item.starts_at}</p>
                  <h3 className="mt-2 font-bold">{item.title}</h3>
                  {item.location && <p className="mt-2 text-sm text-zinc-500">{item.location}</p>}
                </article>
              ))}
            </div>
          ) : <div className="mt-8 rounded-xl border border-dashed border-zinc-300 p-8 text-center text-zinc-500">No upcoming published events.</div>}
        </div>
      </section>

      <footer className="bg-zinc-950 px-5 py-10 text-zinc-300">
        <div className="mx-auto flex max-w-7xl flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <p className="font-semibold text-white">MUSTAPHA SULE LAMIDO 3037 CAMPAIGN PORTAL</p>
          <div className="flex gap-5 text-sm"><Link href="/privacy">Privacy</Link><Link href="/terms">Terms</Link></div>
        </div>
      </footer>
    </main>
  );
}
