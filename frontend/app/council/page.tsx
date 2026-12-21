export const instant = false;
import { API_URL } from "@/lib/api";
import Link from "next/link";

async function getCouncil() {
  try {
    const response = await fetch(`${API_URL}/api/v1/council`, { cache: "no-store" });
    return response.ok ? response.json() : [];
  } catch {
    return [];
  }
}

export default async function CouncilPage() {
  const members = await getCouncil();
  return (
    <main className="min-h-screen bg-zinc-50 px-5 py-12">
      <div className="mx-auto max-w-7xl">
        <Link href="/" className="text-sm font-semibold text-red-700">← Home</Link>
        <h1 className="mt-4 text-4xl font-bold">Campaign Council</h1>
        <p className="mt-3 text-zinc-600">Official organisational leadership and council directory.</p>
        <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {members.map((member: { id: number; name: string; title?: string; position?: string }) => (
            <article key={member.id} className="rounded-xl border border-zinc-200 bg-white p-5">
              <div className="grid h-12 w-12 place-items-center rounded-full bg-red-100 font-bold text-red-800">{member.name.split(" ").slice(-1)[0][0]}</div>
              <h2 className="mt-4 font-bold">{member.title ? `${member.title} ` : ""}{member.name}</h2>
              {member.position && <p className="mt-1 text-sm font-medium text-red-700">{member.position}</p>}
            </article>
          ))}
        </div>
      </div>
    </main>
  );
}
