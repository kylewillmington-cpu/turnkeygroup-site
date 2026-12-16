# TurnKey Group website

Live site: https://turnkeygroup.com.au (Cloudflare, Netalyst account). Moved from Netlify on 18 Nov 2026; the Netlify project "turnkeygroup" is kept as a backup.

- `public/` – the website (HTML, CSS, JS, images). `_headers` holds the security and caching headers.
- `src/worker.js` – serves the site and handles the TurnKey Pro / TurnKey Services launch sign-up forms (`/api/notify`), emailing each sign-up to kyle@turnkeybnbs.com.au.
- `wrangler.jsonc` – Cloudflare settings.

Every push to `main` deploys automatically through Cloudflare Workers Builds.

## Home page

Built, not hand-edited: `python3 tools/build_home.py` writes `public/index.html` from `tools/home.html` and the files in `data/`.

- `data/reviews.json` – real public Airbnb reviews, exact wording, first names only. Never add private guest feedback.
- `data/clients.json` – consulting clients' real words (`name`, `place`, `work`, `quote`), added only with their OK. The section stays hidden while this is empty.
- Divisions, their offers and the "Coming soon" tags are in the `DIV` list in `tools/build_home.py`.
