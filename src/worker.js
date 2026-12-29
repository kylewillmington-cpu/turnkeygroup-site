// TurnKey Group website worker. Serves the static site from ./public.
// /api/reviews passes on the live Airbnb review feed, which the turnkeystays-site Worker builds from
// Hospitable (it holds the key). If that can't be reached, the copy in public/data/reviews.json is used.
const FEED = "https://turnkeystays.com.au/api/reviews";
const usable = (f) => Array.isArray(f?.reviews) && f.reviews.length > 0 && typeof f.average === "number";

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/reviews") return reviews(request, env, url);
    if (url.pathname.startsWith("/api/")) return new Response("Not found", { status: 404 });
    return env.ASSETS.fetch(request);
  },
};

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
