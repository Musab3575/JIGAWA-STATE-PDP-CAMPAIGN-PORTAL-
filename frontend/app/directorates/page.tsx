import { API_URL } from "@/lib/api";
import Link from "next/link";

async function getDirectorates() {
  try {
    const response = await fetch(`${API_URL}/api/v1/directorates`, { cache: "no-store" });
    return response.ok ? response.json() : [];
  } catch {
    return [];
  }
}

export const instant = false;

export default async function DirectoratesPublicPage() {
  const items = await getDirectorates();
  return (
    <main className="min-h-screen bg-zinc-50 px-5 py-12">
      <div className="mx-auto max-w-7xl">
        <Link href="/" className="text-sm font-semibold text-red-700">← Home</Link>
        <h1 className="mt-4 text-4xl font-bold">Directorates</h1>
        <p className="mt-3 text-zinc-600">Organisational directorates and authorised leadership information.</p>
        <div className="mt-8 grid gap-5 md:grid-cols-2 lg:grid-cols-3">{items.map((item: {id:number;name:string;description?:string;director_name?:string})=><article key={item.id} className="rounded-xl border border-zinc-200 bg-white p-6"><h2 className="font-bold">{item.name}</h2>{item.director_name && <p className="mt-2 text-sm text-red-700">{item.director_name}</p>}{item.description && <p className="mt-3 text-sm text-zinc-600">{item.description}</p>}</article>)}</div>
        {!items.length && <div className="mt-8 rounded-xl border border-dashed border-zinc-300 bg-white p-8 text-center text-zinc-500">No authorised directorate profiles are published.</div>}
      </div>
    </main>
  );
}
