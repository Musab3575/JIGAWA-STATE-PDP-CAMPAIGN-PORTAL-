"use client";

import { useState } from "react";
import { API_URL } from "@/lib/api";
import Link from "next/link";

export default function MembershipPage() {
  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState("");

  async function submit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    const form = new FormData(event.currentTarget);
    const response = await fetch(`${API_URL}/api/v1/memberships`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.fromEntries(form)),
    });
    if (!response.ok) {
      setError("We could not submit the registration. Please check the required fields.");
      return;
    }
    setSubmitted(true);
  }

  return (
    <main className="min-h-screen bg-zinc-50 px-5 py-12">
      <div className="mx-auto max-w-2xl">
        <Link href="/" className="text-sm font-semibold text-red-700">← Home</Link>
        <div className="mt-4 rounded-2xl border border-zinc-200 bg-white p-6 shadow-sm md:p-8">
          <h1 className="text-3xl font-bold">Membership Registration</h1>
          <p className="mt-2 text-zinc-600">Submit your details for organisational membership review.</p>
          {submitted ? (
            <div className="mt-8 rounded-lg border border-green-200 bg-green-50 p-5 text-green-800">
              Registration submitted successfully. It is now awaiting review.
            </div>
          ) : (
            <form onSubmit={submit} className="mt-8 grid gap-5">
              <div className="rounded-lg border border-blue-200 bg-blue-50 p-4 text-sm text-blue-900">
                Voluntary registration: provide only the information needed for organisational membership review. This portal does not collect PVC numbers, voting history, biometric information or government identity data.
              </div>
              {error && <div className="rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700">{error}</div>}
              <label className="grid gap-2 text-sm font-semibold">Full name<input name="full_name" required className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
              <label className="grid gap-2 text-sm font-semibold">Email<input name="email" type="email" className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
              <label className="grid gap-2 text-sm font-semibold">Phone number<input name="phone" required className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
              <label className="grid gap-2 text-sm font-semibold">LGA<input name="lga" required className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
              <label className="grid gap-2 text-sm font-semibold">Ward<input name="ward" className="rounded-lg border border-zinc-300 px-3 py-3 font-normal" /></label>
              <button className="rounded-lg bg-red-700 px-5 py-3 font-semibold text-white">Submit Registration</button>
            </form>
          )}
        </div>
      </div>
    </main>
  );
}
