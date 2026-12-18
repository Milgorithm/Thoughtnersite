// Server-side bot check, run before each page (Quintin, December 18, 2026, from the script his bot-protection
// service supplies). A visitor the service calls a bot is sent to its block page; everyone else passes.
//
// Carried over from his two rulings on the app (December 17, 2026):
//   - The page address is sent WITHOUT its query string.
//   - Fail open: no answer within 1 second, an error, or "OK" lets the visitor in, so an outage never takes the site down.
//
// The private key is never in this repository. The owner enters it in Netlify as the environment variable
// CLOUDFILT_API_KEY (the name he used; CLOUDFILT_KEY is read too). With no key set, the check is skipped and every visitor passes.
const CHECK_URL = "https://api22289.cloudfilt.com/phpcurl";
const SITE_ID = "3KGPnex6lmySofjlRbuy"; // public site id, the same one the page script carries; not a secret
const cut = (v, n) => (v || "").slice(0, n);

export default async (request, context) => {
  const key = Netlify.env.get("CLOUDFILT_API_KEY") || Netlify.env.get("CLOUDFILT_KEY");
  if (!key || request.method !== "GET") return;
  const url = new URL(request.url);
  // Pages only: images, fonts, styles and scripts are not checked.
  if (/\.[a-z0-9]+$/i.test(url.pathname) && !url.pathname.endsWith(".html")) return;
  const ip = context.ip || "";
  const h = request.headers;
  const body = new URLSearchParams({ ip, KEY: key, URL: url.origin + url.pathname, CFUA: cut(h.get("user-agent"), 250) });
  if (h.get("sec-fetch-site")) {
    let ref = "";
    try { ref = new URL(h.get("referer")).origin + "/"; } catch { /* no referring page */ }
    body.set("CFFETCH", cut(h.get("sec-fetch-site"), 20));
    body.set("CFFMODE", cut(h.get("sec-fetch-mode"), 20));
    body.set("CFFDEST", cut(h.get("sec-fetch-dest"), 20));
    body.set("CFREF", cut(ref, 250)); // only the host of the referring page leaves
  }
  // "passed": the service answered and let the visitor in. "open": it did not answer in time, so the visitor was let in.
  let state = "open";
  try {
    const res = await fetch(CHECK_URL, { method: "POST", body, signal: AbortSignal.timeout(1000) });
    if (res.ok) {
      const answer = (await res.text()).trim();
      if (answer && answer !== "OK") return Response.redirect(`https://cloudfilt.com/stop-${ip}-${SITE_ID}`, 307);
      state = answer === "OK" ? "passed" : "open";
    }
  } catch { /* timeout or network error: let the visitor in */ }
  // A response header that says whether the check ran, so it can be verified from outside. It carries no secret.
  const page = await context.next();
  page.headers.set("x-bot-check", state);
  return page;
};

export const config = { path: "/*" };
