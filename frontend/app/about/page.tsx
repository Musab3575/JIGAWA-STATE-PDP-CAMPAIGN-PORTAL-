export default function AboutPage() {
  return (
    <main className="mx-auto min-h-screen max-w-4xl px-5 py-16">
      <a href="/" className="text-sm font-semibold text-red-700">← Home</a>
      <h1 className="mt-5 text-4xl font-bold">About Jigawa State PDP</h1>
      <p className="mt-6 max-w-3xl leading-7 text-zinc-600">The Jigawa State PDP campaign organisation is a coordinated administrative platform for lawful organisational planning, programme management, membership administration and accountable public communication.</p>
      <div className="mt-10 grid gap-5 md:grid-cols-3">{[
        ["Organisation", "Structured administration and transparent operational coordination."],
        ["Participation", "Voluntary membership and lawful organisational engagement."],
        ["Accountability", "Documented approvals, audit trails and delegated authority."],
      ].map(([title,body])=><article key={title} className="rounded-xl border border-zinc-200 p-6"><h2 className="font-bold text-red-800">{title}</h2><p className="mt-3 text-sm leading-6 text-zinc-600">{body}</p></article>)}</div>
    </main>
  );
}
