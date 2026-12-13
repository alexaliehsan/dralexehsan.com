# Google Search Console alerts

Written by the Sunday report task from Search Console emails (sc-noreply@google.com).
The nightly website task works OPEN items first and marks each FIXED or EXPECTED.

## 2026-10-07 — Page with redirect
- Google's reason: "Page with redirect" (pages not indexed because they redirect).
- Example URLs: not listed in the email; check sitemaps list only final URLs (no redirecting pages, e.g. old "Moved" pages).
- Status: EXPECTED (checked 2026-11-29). Every sitemap URL returns 200 with no redirect. The only redirects are
  http:// -> https:// and www. -> dralexehsan.com (Netlify, normal); Google reports those as "Page with redirect".

## 2026-11-09 — Alternate page with proper canonical tag; Excluded by 'noindex' tag
- Google's reason: some pages not indexed because (a) they are alternates pointing to a canonical page and (b) they carry a noindex tag.
- Example URLs: not listed in the email.
- Likely expected: copied MedlinePlus guide pages are intentionally noindex, and EN/ES or .html duplicates may point to a canonical. Confirm canonicals and hreflang are correct, that no original page (homepages, medicines, visit guides, second opinion, help with costs, genetics, new pathway pages) is noindex or canonicalized away, and mark EXPECTED with the reason, or fix.
- Status: FIXED / EXPECTED (checked 2026-11-29).
  - noindex: expected for the 2,028 imported MedlinePlus copies (dist/guides/, made noindex 2026-11-29 and removed
    from patient-guides-sitemap.xml) and for flyer, football guide, athlete and poster pages. No original page is noindex;
    validate-release.py now enforces this.
  - Alternate/canonical: expected. Netlify "pretty URLs" rewrite internal links to extensionless addresses
    (/medicines), which serve the same page whose canonical is /medicines.html. Canonicals and hreflang are correct.
  - Fixed: es.html (Spanish homepage) was missing from pages-sitemap.xml and was added.

## 2026-12-03 — New reason in a sitemap: Excluded by 'noindex' tag
- Google's reason: "New reasons prevent pages in a sitemap from being indexed" — some pages listed in a sitemap carry a noindex tag ("Excluded by 'noindex' tag").
- Example URLs: not listed in the email (see Search Console > Pages > "Excluded by 'noindex' tag").
- What to check: no sitemap (sitemap.xml and every child sitemap) should list a noindex page; remove noindex pages from sitemaps, or drop noindex if the page should be indexed. Pages changed since the 2026-11-29 check (e.g. new pathway pages, flyer/poster/athlete pages) are the likeliest cause.
- Status: FIXED / EXPECTED (checked 2026-12-07).
  - No sitemap lists a noindex page now: all 67 pages-sitemap.xml URLs and the one patient-guides-sitemap.xml URL
    (patient-guides.html) are indexable, return a page and are their own canonical.
  - Likely cause: patient-guides-sitemap.xml listed the 2,028 MedlinePlus copies when they were made noindex (2026-11-29),
    and the sitemap index still dated that sitemap 2026-10-31, so Google had no signal to re-read the trimmed version.
    Fixed: sitemap.xml now dates it 2026-11-29; tools/sitemap_lastmod.py keeps child sitemap dates current.
    The old /guides/N.html addresses now 301 to MedlinePlus, so the count should fall as Google recrawls.

## 2026-12-07 — New reasons: Page with redirect; Not found (404)
- Google's reason: some pages not indexed because they redirect, or because they answer "Not found (404)".
- Example URLs: not listed in the email.
- Status: FIXED / EXPECTED (checked 2026-12-13).
  - Page with redirect: expected. The retired MedlinePlus copies (/guides/N.html), athlete pages, all-resources.html,
    /illustrations/* and /videos/* now 301 on purpose; the count rises, then falls as Google drops the old addresses.
  - Not found (404): every URL in the October 31 sitemaps now returns 200 or a 301. The only removed paths that still
    answered 404 were the October athlete poster images (/posters/*, 1,332 files) and sport QR codes (/qr/*, 20 files);
    dist/_redirects now 301s both to the homepage.
