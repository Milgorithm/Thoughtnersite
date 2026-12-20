// v0.31 draft: the live founding-seat count on Pricing (Quintin, December 20, 2026, 11:32 AM).
// Counts paid checkouts on the founding-seat link, less any fully refunded, straight from the payment processor,
// so it moves with each finalized payment. Needs one environment variable, added by Quintin:
//   STRIPE_READ_KEY  a restricted key with read access to Checkout Sessions, Payment Intents and Charges
const SEAT_LINK = "plink_1UoAETHsbAXV5UarMEWV8nWW";
const TOTAL = 50;
const API = "https://api.stripe.com/v1/checkout/sessions";

export async function countTaken(key, fetcher = fetch) {
  let taken = 0, after = "";
  for (let page = 0; page < 10; page++) {
    const q = new URLSearchParams({ payment_link: SEAT_LINK, status: "complete", limit: "100" });
    q.append("expand[]", "data.payment_intent.latest_charge");
    if (after) q.set("starting_after", after);
    const r = await fetcher(`${API}?${q}`, { headers: { Authorization: `Bearer ${key}` } });
    if (!r.ok) throw new Error(`count ${r.status}`);
    const j = await r.json();
    for (const s of j.data) {
      const ch = s.payment_intent?.latest_charge;
      if (s.payment_status === "paid" && !(ch && ch.refunded)) taken++;
    }
    if (!j.has_more || !j.data.length) break;
    after = j.data[j.data.length - 1].id;
  }
  return Math.min(taken, TOTAL);
}

export default async () => {
  const key = process.env.STRIPE_READ_KEY;
  const head = { "Content-Type": "application/json", "Cache-Control": "public, max-age=30, s-maxage=60" };
  if (!key) return new Response(JSON.stringify({ ok: false }), { status: 503, headers: { ...head, "Cache-Control": "no-store" } });
  try {
    const taken = await countTaken(key);
    return new Response(JSON.stringify({ ok: true, taken, total: TOTAL }), { headers: head });
  } catch (e) {
    console.error(e.message);
    return new Response(JSON.stringify({ ok: false }), { status: 502, headers: { ...head, "Cache-Control": "no-store" } });
  }
};

export const config = { path: "/api/seats.json" };
