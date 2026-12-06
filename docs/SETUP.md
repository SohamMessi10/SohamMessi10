# Proof of Work dossier

The README is deliberately dark-only and static. The web dossier uses a locally packaged, pinned Three.js dependency. It is built into `_site/` with no runtime CDN or external fonts. The published site serves `data/contributions.json` relative to its root.

## Review locally

```sh
npm install
npm run build
python3 -m http.server 8000 --directory _site
```

Open http://localhost:8000. The review-branch Actions run uploads a dossier-preview artifact containing the built site and browser screenshots; extract it and serve the _site folder over localhost. To run the checks:

```sh
python3 -m unittest discover -s tests -v
npx playwright install chromium
npm test
```

The JSON is seeded from the previous verified GitHub-generated contribution SVG, with its oldest day dropped to create a 52-week grid. The workflow refreshes it with the already-configured PROFILE_TOKEN. Only a date and combined count per day are exported. No private repo names, source code, token, or raw API payload are published. Private counts are subject to account settings and token visibility. If data is unavailable, the browser labels its synthetic fallback clearly; the workflow never commits that fallback.

## Publish after review

In Settings → Pages, set Source to GitHub Actions. The project site URL is expected to be https://sohammessi10.github.io/SohamMessi10/. Once the review branch is approved and merged into main, the workflow builds and deploys the site and refreshes it daily at 08:23 UTC. Branch pushes only refresh their own data and produce review artifacts. No deploy runs from the review branch. If Pages is not enabled, enable it before merging.

## Maintenance

Edit docs/index.html, docs/style.css and docs/app.js for the dossier. The camera and contribution visualization live in docs/skyline.js. Use node scripts/render_static.mjs for the header and KPI cards and python3 scripts/render_activity.py --snapshot to re-render the contribution SVG from the committed JSON. Never publish sample contributions as real. The browser sandboxes are educational simulations; the original benchmark evidence is linked separately. The 32-client Inference Bench range is not reported in the source README, so it is shown as unavailable rather than interpolated.
