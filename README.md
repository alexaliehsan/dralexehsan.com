# dralexehsan.com

Static website. Everything that gets published is in `dist/`.

**Hosting (Netlify):** Netlify publishes `dist/` from `main` (no build command). Domain stays at Porkbun.
`dist/_redirects` holds Netlify redirects (it hides `dist/social/` from the website).
`dist/_headers` sets caching and security headers. `dist/404.html` is the not-found page.

**October 31, 2026 optimization** (`tools/`): poster thumbnails (512px and 768px WebP),
descriptions, social-sharing tags, structured data and English/Spanish links on all 2,046 pages,
unified sitemap, favicon and app icons, on-demand loading of the gene directory on the homepage.
After adding pages, re-run: `python3 tools/thumbs.py dist && python3 tools/thumbs768.py dist && python3 tools/optimize.py dist`.

Google Analytics: G-W67KPLQPDR (every page). Domain DNS: Porkbun.

**Automatic checks on every push** (`.github/workflows/deploy.yml`, an older GitHub Pages workflow; Netlify does the real publishing): `tools/privacy_check.py` blocks the
deploy if any page looks like it holds patient or private information (record numbers, birth dates, SSNs,
the private cell number), and `scripts/validate-release.py` checks pages, links and sitemaps.

**Social media files** in `dist/social/` stay in the repository (posting runs use their raw.githubusercontent.com
URLs) but are not served on the website: `dist/_redirects` answers 404 for `/social/*` on Netlify.
**Daily site check** (`.github/workflows/site-monitor.yml`): loads the key pages every morning; GitHub emails the
owner if any page is down or loses its analytics tag.
