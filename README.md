# TurnKey Group website

Live site: https://turnkeygroup.com.au (Cloudflare, Netalyst account). Moved from Netlify on 18 Nov 2026; the Netlify project "turnkeygroup" is kept as a backup.

- `public/` – the website (HTML, CSS, JS, images). `_headers` holds the security and caching headers.
- `src/worker.js` – serves the site and passes on the live Airbnb review feed at `/api/reviews` (built by the `turnkeystays-site` Worker from Hospitable), with `public/data/reviews.json` as the built-in copy if the feed can't be reached.
- `wrangler.jsonc` – Cloudflare settings.

Every push to `main` deploys automatically through Cloudflare Workers Builds.

## Home page

A hub: every division with a link to its own site, then every Airbnb review. No offers here (Kyle, 29 Dec 2026). Never mention property management as something Kyle does or how he made his money.

Built, not hand-edited: `python3 tools/build.py` writes `public/index.html` from `tools/home.html`, and sets the menu and footer on every other page.

- Divisions and "Coming soon" are in the `DIV` list in `tools/build.py`.
- `public/data/reviews.json` is real public Airbnb reviews only: first names, no property names, never private feedback. Only 4 and 5-star reviews are listed (Kyle, 29 Dec 2026), and the page says so. The average counts every review, so never work it out from this list.
