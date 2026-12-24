# RivinityADS

An ad exchange with two halves in one Next.js app.

- **Public pages (23):** built by `python3 site/pages.py` into `public/site/*.html`. `next.config.ts` gives them clean addresses (`/`, `/placements`, `/ad-formats`).
- **Consoles:** the app in `src/`: Ads Manager `/overview`, Publisher `/publisher`, Admin `/admin`, ad tester `/ad-tester`, campaign builder `/campaigns/new`, sign-in. All data there is sample data and nothing is sent to a server.

## Run

- `npm run dev -- -p 4340` runs everything.
- `python3 site/serve.py 4330` serves the public pages alone.
- `npm run build` builds the app. Run `python3 site/pages.py` first when words or scenes changed.

## Where things are

| What | Where |
|---|---|
| Words and sample figures, home page and tools | `site/brand.py` |
| Words of every scene after the first | `site/details.py` |
| Homepage scenes, header, footer | `site/home.py` |
| First scene of each page | `site/sets.py` |
| Shared scene layouts | `site/scenes.py` |
| Scenes made for one or two pages | `site/own.py` |
| Which page shows what, in which order | `site/pages.py` |
| Look and behaviour | `site/src/` (`riv.css` holds what was added here) |
| Sample ads and billboards | `site/creatives/ads.html`, rendered by `node site/creatives/shoot.mjs` |
| Rendered sets and objects | `site/studio/ads.py` (Blender), `sh site/studio/run.sh 80 2688 <set>`, then `python3 site/art.py` |
| Console screens shown on the site | `node site/creatives/screens.mjs` |
| Cards that lead to a neighbouring tool | `node site/creatives/next.mjs` |
| Console look | `src/app/rivinity.css` |

## Rules

- One example runs through every page: "Store opening", Delhi and Mumbai, 58,240 impressions, 432 clicks, 18 conversions, Rs 22.25 a thousand, Rs 1,295.84 spent of Rs 50,000. One publisher: 18,420 impressions, 214 clicks, Rs 1,245.50. Change a figure in every file or not at all.
- No films, people or product photographs from any other brand. There is no video on the site: everything that moves is code.
- `python3 site/pages.py` reports missing pictures, dead links inside a page, old names and any layout used on more than three pages.
- Rendering in Blender: one at a time.
