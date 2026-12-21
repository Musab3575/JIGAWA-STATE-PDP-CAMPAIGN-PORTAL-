import Link from "next/link";

export default function ContactPage() {
  return (
    <main className="mx-auto min-h-screen max-w-3xl px-5 py-16">
      <Link href="/" className="text-sm font-semibold text-red-700">← Home</Link>
      <h1 className="mt-5 text-4xl font-bold">Contact</h1>
      <p className="mt-6 text-zinc-600">Official contact details are not stored until authorised administrators provide verified information.</p>
      <div className="mt-8 rounded-xl border border-dashed border-zinc-300 p-6 text-zinc-500">No public contact details are currently published.</div>
    </main>
  );
}
