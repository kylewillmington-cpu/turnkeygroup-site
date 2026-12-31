// TurnKey Group website worker. Serves the static site from ./public.
// /api/reviews passes on the live Airbnb review feed, which the turnkeystays-site Worker builds from
// Hospitable (it holds the key). If that can't be reached, the copy in public/data/reviews.json is used.
const FEED = "https://turnkeystays.com.au/api/reviews";
// Proves to Google that this site is Kyle's (Search Console). Served here because the static host would redirect it.
const GOOGLE_FILE = "/googlefaf71e6bebc7db46.html";
const googleProof = () => new Response("google-site-verification: googlefaf71e6bebc7db46.html", { headers: { "Content-Type": "text/html; charset=utf-8", "X-Robots-Tag": "noindex" } });

// Kyle's mobile is private: it is only handed out from his business card page, on a tap, never in page source.
// The key is the current half-minute, so number-harvesting bots reading the page or old links get nothing.
const MOBILE = atob("KzYxNDM2MzIyNTA4"); // encoded so number-harvesting bots can't read it from the code
const usable = (f) => Array.isArray(f?.reviews) && f.reviews.length > 0 && typeof f.average === "number";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/reviews") return reviews(request, env, url);
    if (url.pathname === GOOGLE_FILE) return googleProof();
    if (url.pathname === "/api/card") return card(request, env, url);
    if (url.pathname.startsWith("/api/")) return new Response("Not found", { status: 404 });
    return env.ASSETS.fetch(request);
  },
};

async function card(request, env, url) {
  const head = { "Cache-Control": "no-store", "X-Robots-Tag": "noindex, nofollow", "X-Content-Type-Options": "nosniff" };
  const no = (status) => new Response("Not found", { status, headers: head });
  const at = Number(url.searchParams.get("k"));
  if (request.method !== "GET" || !Number.isFinite(at) || Math.abs(Date.now() / 30000 - at) > 10) return no(404);
  if (!(request.headers.get("referer") || "").startsWith(url.origin + "/kyle/")) return no(404);
  const { success } = await env.CARD_LIMIT.limit({ key: request.headers.get("cf-connecting-ip") || "unknown" });
  if (!success) return no(429);
  if (url.searchParams.get("f") !== "vcf") return new Response(JSON.stringify({ mobile: MOBILE }), { headers: { ...head, "Content-Type": "application/json" } });
  const vcf = (await (await env.ASSETS.fetch(new Request(new URL("/kyle/kyle-willmington.vcf", url)))).text()).replace("END:VCARD", `TEL;TYPE=CELL:${MOBILE}\r\nEND:VCARD`);
  return new Response(vcf, { headers: { ...head, "Content-Type": "text/vcard; charset=utf-8", "Content-Disposition": 'inline; filename="kyle-willmington.vcf"' } });
}

async function reviews(request, env, url) {
  if (request.method !== "GET" && request.method !== "HEAD") return new Response("Method not allowed", { status: 405, headers: { Allow: "GET, HEAD" } });
  let body, source = "live";
  try {
    const r = await fetch(FEED, { signal: AbortSignal.timeout(6000), cf: { cacheTtl: 600, cacheEverything: true } });
    if (!r.ok) throw new Error(`feed_${r.status}`);
    body = await r.text();
    if (!usable(JSON.parse(body))) throw new Error("feed_empty");
  } catch (e) {
    console.error(JSON.stringify({ event: "reviews_fallback", why: String(e).slice(0, 160) }));
    source = "saved";
    body = await (await env.ASSETS.fetch(new Request(new URL("/data/reviews.json", url)))).text();
  }
  return new Response(body, { headers: {
    "Content-Type": "application/json; charset=utf-8", "Cache-Control": source === "live" ? "public, max-age=600" : "public, max-age=60",
    "X-Reviews": source, "X-Robots-Tag": "noindex", "X-Content-Type-Options": "nosniff",
  } });
}
