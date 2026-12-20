// v0.31 draft: emails after a founding-seat checkout (Quintin, December 20, 2026, 11:31 AM).
// The payment processor calls this address when a checkout completes. It checks the call is genuine,
// then sends two emails: one to the buyer, one to Quintin.
// Two settings must exist in the site's environment variables (Quintin adds them; never commit them):
//   STRIPE_WEBHOOK_SECRET  the signing secret of the webhook that points here
//   MAILKITE_API_KEY       a sending key for thoughtner.com
import crypto from "node:crypto";

const SEAT_LINK = "plink_1UoAETHsbAXV5UarMEWV8nWW"; // the founding-seat checkout link
const FROM = "Thoughtner <beta@thoughtner.com>";
const REPLY_TO = "beta@thoughtner.com";
const OWNER = "quintin@milgorithm.com";
const SEND_URL = "https://api.mailkite.dev/v1/send";
const TOLERANCE_S = 300;

export function verify(raw, header, secret, now = Math.floor(Date.now() / 1000)) {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(header.split(",").map((p) => p.split("=")).filter((p) => p.length === 2 && p[0] === "t"));
  const t = Number(parts.t);
  const sigs = header.split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  if (!t || !sigs.length || Math.abs(now - t) > TOLERANCE_S) return false;
  const want = crypto.createHmac("sha256", secret).update(`${t}.${raw}`).digest("hex");
  return sigs.some((s) => s.length === want.length && crypto.timingSafeEqual(Buffer.from(s), Buffer.from(want)));
}

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
const money = (cents, cur) => `${cur === "usd" ? "$" : ""}${(cents / 100).toFixed(2)}${cur && cur !== "usd" ? " " + cur.toUpperCase() : ""}`;

export function buyerEmail(name) {
  const hi = name ? `Hi ${name.split(" ")[0]},` : "Hello,";
  const lines = [
    "Your founding seat is held.",
    "Your payment of $399 is one payment, not a monthly charge before the beta. Nothing more is billed until the beta opens, targeted for March 1, 2027, and this payment covers your first month from then.",
    "After that first month it is $399 a month, the founding price, for as long as you stay a member. We will email you at least 14 days before the first monthly charge, and you can cancel any time.",
    "A full refund is available on request any time before the beta opens for you, including if it is still not open on March 31, 2027. Once it opens, this payment is your first month and is not refunded.",
    "Reply to this email with any question. It reaches us at beta@thoughtner.com.",
  ];
  const text = `${hi}\n\n${lines.join("\n\n")}\n\nThe Terms: https://thoughtner.com/terms\nThe Ledger of Opening: https://thoughtner.com/pricing#ledger-of-opening\n\nThoughtner\nYour thought partner\nOperated by Milgorithm Technologies LLC`;
  const p = (s, extra = "") => `<p style="margin:0 0 16px;font:16px/1.65 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#26222e${extra}">${s}</p>`;
  const html = `<!doctype html><html><body style="margin:0;background:#f4f2f8"><div style="max-width:560px;margin:0 auto;padding:36px 28px;background:#ffffff">
<p style="margin:0 0 28px;font:italic 28px/1 Georgia,serif;color:#0c0a10">Thought<span style="font:500 22px monospace;color:#7c3aed">[</span><span style="font:500 22px monospace;color:#0c0a10">ner</span><span style="font:500 22px monospace;color:#7c3aed">]</span></p>
${p(esc(hi))}${p(`<strong>${lines[0]}</strong>`)}${lines.slice(1, 4).map((l) => p(l)).join("")}${p(lines[4])}
${p(`<a href="https://thoughtner.com/terms" style="color:#6d28d9">The Terms</a> &nbsp;·&nbsp; <a href="https://thoughtner.com/pricing#ledger-of-opening" style="color:#6d28d9">The Ledger of Opening</a>`)}
<p style="margin:28px 0 0;font:13px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#6b6478">Thoughtner, your thought partner. Operated by Milgorithm Technologies LLC.</p>
</div></body></html>`;
  return { subject: "Your founding seat is held", text, html };
}

export function ownerEmail(s) {
  const d = s.customer_details || {};
  const when = new Date((s.created || 0) * 1000).toISOString().replace("T", " ").slice(0, 16) + " UTC";
  const rows = [["Name", d.name || "(not given)"], ["Email", d.email || "(not given)"], ["Amount", money(s.amount_total || 0, s.currency)], ["Paid", when], ["Checkout", s.id]];
  const text = `A founding seat was just taken.\n\n${rows.map(([k, v]) => `${k}: ${v}`).join("\n")}\n\nThe buyer was sent the "Your founding seat is held" email.`;
  const html = `<div style="font:15px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#26222e"><p><strong>A founding seat was just taken.</strong></p><table style="border-collapse:collapse">${rows.map(([k, v]) => `<tr><td style="padding:4px 18px 4px 0;color:#6b6478">${k}</td><td style="padding:4px 0">${esc(v)}</td></tr>`).join("")}</table><p>The buyer was sent the "Your founding seat is held" email.</p></div>`;
  return { subject: `New founding seat: ${d.name || d.email || s.id}`, text, html };
}

async function send(key, msg) {
  const r = await fetch(SEND_URL, { method: "POST", headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" }, body: JSON.stringify(msg) });
  if (!r.ok) throw new Error(`send ${r.status}: ${(await r.text()).slice(0, 200)}`);
}

export default async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const raw = await req.text();
  if (!verify(raw, req.headers.get("stripe-signature"), process.env.STRIPE_WEBHOOK_SECRET)) return new Response("Bad signature", { status: 400 });
  const event = JSON.parse(raw);
  const s = event.data?.object;
  // Card payments arrive paid with "completed". Bank payments arrive unpaid with "completed" and paid days later
  // with "async_payment_succeeded" (Quintin allowed card and bank, December 20, 2026, 11:59 AM). Each seat is emailed once.
  const PAID_EVENTS = ["checkout.session.completed", "checkout.session.async_payment_succeeded"];
  if (!PAID_EVENTS.includes(event.type) || s?.payment_link !== SEAT_LINK || s?.payment_status !== "paid") return new Response("Ignored", { status: 200 });
  const key = process.env.MAILKITE_API_KEY;
  const ref = { "X-Entity-Ref-ID": s.id };
  const buyer = s.customer_details?.email;
  try {
    if (buyer) await send(key, { from: FROM, to: buyer, replyTo: REPLY_TO, headers: ref, metadata: { checkout: s.id }, ...buyerEmail(s.customer_details?.name) });
    await send(key, { from: FROM, to: OWNER, headers: ref, metadata: { checkout: s.id }, ...ownerEmail(s) });
  } catch (e) {
    console.error(e.message);
    return new Response("Send failed", { status: 500 }); // the processor retries later
  }
  return new Response("Sent", { status: 200 });
};

export const config = { path: "/api/stripe-seat" };
