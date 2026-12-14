# Hosting — updated December 1, 2026

**Current host: Netlify** (publishes `dist/` from `main`; responses show `server: Netlify`). The GitHub Pages
notes below are historical. DNS stays at Porkbun; do not change DNS or hosting settings from the nightly task.

## Netlify credit saver (added December 13, 2026, approved by Dr. Ehsan)
Free plan = 300 credits/month; each production deploy costs 15. `netlify.toml` runs `tools/netlify-ignore.sh`:
- Weekdays: pushes are saved but the live site does not update (deploy skipped, 0 credits).
- Sundays: the site updates once, but only if something in `dist/` other than `dist/social/` changed.
- Urgent fix: put `[deploy now]` in the commit message to publish immediately.
- To undo: delete `netlify.toml`.

dralexehsan.com is now hosted on **GitHub Pages** from this repository (alexaliehsan/dralexehsan.com).
Every push to `main` publishes `dist/` automatically (.github/workflows/deploy.yml). No ChatGPT/OpenAI Sites dependency.

## Porkbun DNS (domain registrar)
| Type | Host | Value | Note |
|---|---|---|---|
| ALIAS | dralexehsan.com | alexaliehsan.github.io | Was `custom-domains.chatgpt.site` (old OpenAI Sites host) until 2026-10-31 |
| CNAME | www | alexaliehsan.github.io | Added 2026-10-31 |
| MX | dralexehsan.com | fwd1/fwd2.porkbun.com | Email forwarding — unchanged |
To roll back: set the ALIAS value back to `custom-domains.chatgpt.site` and delete the www CNAME.

## Site structure after the redesign
- `index.html` / `es.html` — new patient-first homepages (English/Spanish), built by `tools/build_home.py`.
- `all-resources.html` — the complete previous homepage (topic library, posters, mental health, athletes, editorial notes). Old links like `/#mental-health` redirect here.
- Google Analytics G-W67KPLQPDR and the Search Console verification tag are on every page.
