# dralexehsan.com — handoff from ChatGPT/Codex to Claude
Compiled October 31, 2026 from 12 Codex sessions (Sep 27 – Oct 31, 2026) and the Codex continuity records.
Only website and professional information is kept here. No patient information, and nothing from the
sessions that were about other matters (personal paperwork, a clinical note, a home purchase).

## Owner
Dr. Alex Ehsan, MD, PhD — medical oncologist, hematologist and internist; palliative and hospice care.
Practices with Starling Oncology (formerly The Oncology Institute of Hope and Innovation):
Downey Mon–Thu and Culver City Friday on alternate weeks; telemedicine from Texas the other week.
Speaks English, Spanish and Farsi. Board certified in Medical Oncology and Internal Medicine (ABIM).
Former Chief of Medicine, Texoma Medical Center; former Adjunct Clinical Assistant Professor, UNT HSC Fort Worth.
Top Doctor in Texas; Patient’s Choice Award. Member, American College of Physicians.
Email for the site and accounts: alex.ehsan2022@gmail.com

## What he wants (his words, condensed)
- A website his patients actually use: simpler, patient-first, easy on a phone, nicer and more exciting.
- Make clear he works in Los Angeles: Downey 4 days, Culver City 1 day, then telemedicine from Texas the next week.
- Start Here priorities: (1) understand my cancer diagnosis, (2) understand my PET/CT/MRI or other scan,
  (3) prepare for my oncology appointment; then articles, videos and Spanish resources.
- Matthew’s story, sports medicine and mental health lower on the page than oncology and patient resources.
- One central library of his medical-education posts from X, TikTok, LinkedIn, Facebook, Instagram, Pinterest and YouTube.
- Automation in both directions: (a) import his social posts into the website automatically and
  (b) eventually publish new posts to his social accounts. Buffer is his bridge to X, TikTok and LinkedIn;
  Metricool has Facebook, Instagram and YouTube.
- Short, plain answers. Don’t make him repeat himself or rediscover setup details. Just get it done.
- Preserve: Google Analytics G-W67KPLQPDR, Search Console verification, existing educational content and links.

## Accounts and handles
X @DrAlexEhsan · TikTok @dralexehsan · Instagram @dralexehsan · LinkedIn alex-ehsan-35426699 ·
Facebook page “Dr. Alex Ehsan, MD, PhD” · YouTube channel UCebRk_dXqIBByJnKBIfRLXA ·
Metricool brand 6951175 (free plan; CSV export locked) · Buffer free plan (X, TikTok, LinkedIn, Instagram locked; Facebook not connected).

## History in brief
- Sep 7, 2026: first source commit (“Build Alex Ehsan cancer education site”); domain bought at Porkbun; hosted on ChatGPT Sites.
- Sep–Oct: library grew to 2,045 pages (2,028 MedlinePlus guides, genetics directory of 1,510 genes, 444 athlete posters, visit guides in English and Spanish).
- Oct 14: last recorded ChatGPT Sites publication (version 61).
- Oct 18 onward: the ChatGPT Sites project became inaccessible (404 project_not_found); OpenAI support cases 18252196, 18474348, 18475192, 18477175, 18734806. Patient-first changes were saved but never published.
- Oct 31: moved to Claude. Site rebuilt from the Codex source, optimized, redesigned, and moved to GitHub Pages (see HOSTING.md). ChatGPT Sites is no longer used.

## Still to collect
- Newer unpublished social library in the OneDrive website-analytics folder (commit a34e9fd: 2,363 records, 402 X images, social-library.js/css) and an uncommitted change to homepage-paths.js.
- ChatGPT data export (requested by the owner from the ChatGPT app; arrives by email).

## Editorial rules carried over
- Educational content only; keep disclaimers and the separation from his employer.
- Don’t present template summaries or imported MedlinePlus pages as individually reviewed by Dr. Ehsan.
- Never post, edit or delete anything on his social accounts without his explicit approval.

## Nightly update — December 2, 2026
- Retired the 2,028 copied MedlinePlus guides (dist/guides/N.html, ~20 MB, frozen since September). Search, the topic library,
  patient-guides.html and page links now open the live page on medlineplus.gov (labelled "MedlinePlus"). Every old
  /guides/N.html address 301-redirects to its MedlinePlus page via dist/_redirects; the map is data/medlineplus-guide-redirects.json
  and scripts/validate-release.py checks it. dist/guides/guide.css stays (404 page and patient-guides.html use it).
  tools/retire_medlineplus_copies.py did the change; tools/build_home.py and build_blood_topics.py now link to MedlinePlus too.
- Homepage (EN+ES) no longer claims 1,500+ genes (the directory has 72); Spanish homepage Anemia chip opens anemia-es.html.
- Idea for a future night (needs Dr. Ehsan's content review): the Start Here step "2. Understand my scan" now opens MedlinePlus's
  general imaging page; an original EN+ES "understand my scan report" page would serve patients better.

## Nightly update — December 3, 2026
- second-opinion and help-with-costs (EN/ES) now carry hreflang tags (tools/build_patient_pages.py alt_links()).
- Removed 5 empty "Moved" stub pages (athlete-injury-center, illustrated-posters, sport-posters, football-learning-guide EN/ES);
  dist/_redirects 301s them to / or /es.html. The old scripts/ that built them are obsolete; don't rerun them.
- Homepage Leukemia/Leucemia chip opens blood-disorders(-es).html#blood-cancers (his own CLL/CML/ALL/MDS/myeloma pages).
  Hub h2s now have ids: cancers, blood-cancers, anemia-and-counts, bleeding-and-clotting. home.css: h2[id] scroll-margin-top.
- Still open: Spanish versions of aml-guide, genetics, health-guides, books; an original "understand my scan report" page (needs his review).

## Nightly update — December 4, 2026
- Spanish pages now stay in Spanish: the 22 Spanish topic pages' "Buscar todos los temas de salud" opens es.html#find (was the
  English all-resources library); the Spanish visit guides' header home link opens es.html; cancer-visit-guide-es "Continuar
  aprendiendo" opens blood-disorders-es.html. Generators updated (build_blood_topics.py lib_url, scripts/build-visit-guides.py).
- pages-sitemap.xml: all 67 URLs now carry lastmod dates. Run `python3 tools/sitemap_lastmod.py` after changing pages
  (and after build_blood_topics.py, which rewrites sitemap entries without dates).
- Still open: English topic pages' "Search all health topics" and the homepage "Health topics" nav still open the legacy
  all-resources.html library (788 KB script of template summaries); consider pointing them to index.html#find and retiring it.

## Nightly update — December 5, 2026
- English pages no longer send readers to the legacy all-resources.html template library: the 22 English topic pages'
  "Search all health topics" (build_blood_topics.py lib_url), aml-guide, genetics, health-guides and 404 search links open
  index.html#find; cancer-visit-guide "Continue learning" opens blood-disorders.html (#cancers). Those hand-made pages were
  edited directly (scripts/build-visit-guides.py is legacy; don't rerun it).
- Homepage "Health topics" menu and footer link (tools/build_home.py) open blood-disorders.html.
- Still reaching all-resources.html: homepage search "See all results" (home-search.js libraryUrl, ?q=/?category= redirects),
  homepage footer "Coping with stress and worry" (#mental-health), "Everything on this site", "Sources and review" (#editorial),
  and the WebSite SearchAction. Retiring it needs a home for the mental-health links and editorial policy first.

## Nightly update — December 6, 2026
- Topic hubs' "More blood and cancer topics": dropped Myeloma and Anemia (general) (his own multiple-myeloma and anemia pages are
  listed above them); Leukemia/Lymphoma open MedlinePlus directly, and on the Spanish hub open MedlinePlus en español (was the
  English patient-guides.html search). Change is in tools/build_blood_topics.py.
- Homepage footer "Coping with stress and worry" / "Estrés y preocupación" opens medlineplus.gov/stress.html (ES: /spanish/stress.html)
  instead of all-resources.html#mental-health (tools/build_home.py). That gives the mental-health link a home outside all-resources.
- Sitemap lastmod dates refreshed (Dec 5 changes had been committed after the dates were computed; run sitemap_lastmod.py after committing).
- Still reaching all-resources.html: homepage search "See all results", footer "Everything on this site"/"Todo el sitio (inglés)",
  "Sources and review" (#editorial) and the WebSite SearchAction. Next step to retire it: move the editorial note onto the homepage or 404-safe page.
- Note: scripts/validate-site.mjs and validate-home-runtime.cjs are legacy and fail on the current homepage (before tonight too);
  scripts/validate-release.py and tools/privacy_check.py are the real checks.

## Nightly update — December 7, 2026
- Search Console "Excluded by 'noindex' tag" (Dec 3) checked: no sitemap lists a noindex page. sitemap.xml had dated
  patient-guides-sitemap.xml 2026-10-31 although it was trimmed 2026-11-29; now fixed, and tools/sitemap_lastmod.py keeps
  child sitemap dates current. Marked FIXED/EXPECTED in data/search-console-alerts.md.
- Homepage search "See all results" (EN+ES) and the WebSite SearchAction open patient-guides.html?q=…&lang=en|es
  (10 KB page over the same index) instead of all-resources.html (1 MB). Old ?q=/#section links still go to all-resources.
- Still reaching all-resources.html: footer "Everything on this site"/"Todo el sitio (inglés)" and "Sources and review"
  (#editorial). Retiring it needs a short editorial/sources note on another page first.

## Nightly update — December 8, 2026
- Retired all-resources.html (legacy template library) and medical-library.js (~1 MB together). /all-resources.html 301s to
  patient-guides.html (Netlify keeps ?q=). Homepage /?q= links now open patient-guides.html?q=…&lang=en|es; unknown /#section
  links just stay on the homepage (home-search.js). Footer "Everything on this site"/"Todo el sitio (inglés)" removed;
  "Sources and review"/"Fuentes" opens a short sources note in the homepage footer (#sources, tools/build_home.py `sources`).
- Removed dist/illustrations/ (506 generated topic illustrations, 5 MB) and homepage-paths.js/css: only all-resources used them.
  /illustrations/* 301s to /. scripts that built them (expand-to-500-depictions.mjs etc.) are obsolete.
- Still unused: dist/videos/*.mp4 (3 files, 2 MB, linked from no page). Left in place; decide later whether to show or remove.

## Debug pass — December 8, 2026 (late evening)
- Live check of dralexehsan.com: all 68 pages and 82 internal links return 200; no console errors on the homepage
  or patient guide library; search works ("hemolytic anemia", "lymphoma" tested).
- Removed five validators that only tested retired content (medical-library.js, poster galleries, MedlinePlus copies):
  validate-site.mjs, validate-home-runtime.cjs, validate-injury-posters.mjs, validate-poster-navigation.mjs,
  validate-approved-poster-review.py.
- validate-genetics.mjs now matches the curated 72-gene directory; validate-patient-guides.py now checks the new index
  (original pages exist locally, MedlinePlus entries link to https://medlineplus.gov). All remaining validators pass.
- Content gap for a future night (needs Dr. Ehsan's review before publishing): no original pages yet for lymphoma,
  blood clots (DVT/PE) or sickle cell disease; search sends those to MedlinePlus.

## Nightly update — December 9, 2026
- Independence statement ("personal, independent website ... no connection to any of his current or former employers",
  same wording as the topic pages) added to the 11 pages that lacked it: visit, cancer-visit and CDH1 guides (EN/ES),
  genetics, aml-guide, health-guides, patient-guides, social-updates. Flyers (print, noindex) and 404 still don't carry it.
- patient-guides.html?lang=es and social-updates.html?lang=es now switch the whole interface to Spanish (lang="es", header
  link to es.html, labels, counts; social dates shown day/month/year). Spanish homepage footer "Publicaciones en redes"
  now opens social-updates.html?lang=es (tools/build_home.py). Social search ignores accents and matches several words.
- Still open: Spanish versions of aml-guide, genetics, health-guides, books; original scan-report and lymphoma/DVT/sickle cell
  pages (need Dr. Ehsan's review); dist/videos/*.mp4 still unlinked.

## Nightly update — December 10, 2026
- Source-link check of the 22 topic pages (EN/ES): MGUS cited MedlinePlus ency 000608, which is meningococcal meningitis; now the
  NCI dictionary MGUS entry. NHLBI hemolytic anemia, pernicious anemia, polycythemia vera and von Willebrand pages were 404;
  replaced with current NHLBI/MedlinePlus pages (tools/build_blood_topics.py). CDC and NIH ODS links answer 403 to scripts
  (bot block), not checked in a browser; left as is.
- Spanish topic pages now show "Más información en español" with one MedlinePlus/NCI Spanish page each (ES_MORE in
  build_blood_topics.py; all 22 returned 200 on Dec 10).
- 404 page is bilingual (Spanish block links es.html, not visit-guides-es) and carries the independence statement.
- Still open: dist/videos/*.mp4 unlinked; Spanish aml-guide/genetics/health-guides/books; original scan-report, lymphoma,
  DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 11, 2026
- Social library: 30 public posts from Dec 6–11 (Facebook, Instagram, TikTok, YouTube) added from Metricool per-post analytics
  (now 1,610). New tools/import_social.py merges rows [date, caption, url] per platform into dist/social-posts.json:
  de-duplicates by URL, strips hashtags/reference lists and TikTok tracking parameters, caps captions at 420 chars.
  Metricool fields used: IGRE01/03/06 (reels), IGPO01/03/06, TKPO01/05/03, FBPO01/03/06, YTVP01/17/05. X, LinkedIn and
  Threads are not in Metricool; those still come from other sources.
- Removed dist/videos/ (3 unlinked MP4s, 2 MB); /videos/* 301s to social-updates.html.
- Phone-width check (375 px) of all 69 pages: no sideways scroll, no script errors, no missing local files.
- Still open: Spanish aml-guide/genetics/health-guides/books; original scan-report, lymphoma, DVT and sickle cell pages
  (need Dr. Ehsan's review).

## Nightly update — December 12, 2026
- Social library: 4 public posts from Dec 11–12 (Instagram, TikTok, Facebook) added with tools/import_social.py (now 1,614).
  YouTube had none in that window.
- Start Here "1. Understand my diagnosis" (EN/ES) now opens blood-disorders(-es).html, his own 22 plain-language cancer and
  blood pages, instead of the A–Z patient-guides search (mostly MedlinePlus links). tools/build_home.py.
- Topic hubs' "More blood and cancer topics" now end with "Another diagnosis? Search all guides, A to Z" /
  "¿Otro diagnóstico? …" → patient-guides.html?lang=en|es (tools/build_blood_topics.py), so the A–Z library stays one tap away.
- Note: home-search.js still has a "latest social posts" loader for an #posts box that no homepage has any more (harmless dead code).
- Still open: Spanish aml-guide/genetics/health-guides/books; original scan-report, lymphoma, DVT and sickle cell pages
  (need Dr. Ehsan's review).

## Nightly update — December 13, 2026
- Social library: 6 public posts from Dec 12–13 (Instagram reels, TikTok, Facebook) added with tools/import_social.py (now 1,620).
  Instagram feed posts and YouTube had none in that window.
- Search Console alert of Dec 7 ("Page with redirect", "Not found (404)") checked: every URL from the October 31 sitemaps returns
  200 or 301. The October athlete poster images (/posters/*) and sport QR codes (/qr/*) still answered 404; dist/_redirects now
  301s both to the homepage. Logged in data/search-console-alerts.md.
- home-search.js: removed the unused "latest social posts" loader (homepages have no #posts box).
- External link check of all 69 pages (436 URLs): no broken links; only bot-blocked 403s (CDC, NIH ODS, BenefitsCal, PAF).
- Still open: Spanish aml-guide/genetics/health-guides/books; original scan-report, lymphoma, DVT and sickle cell pages
  (need Dr. Ehsan's review).

## Nightly update — December 14, 2026 (Monday; commits carry [skip netlify], goes live Sunday Dec 20)
- Spanish homepage (es.html) sharing tags checked: already correct (og:locale es_US, canonical, Twitter card).
- Sharing tags on the other 53 topic/medicine/patient pages: added twitter:card/site, og:type, og:site_name, og:image size and
  og:locale (es_US on Spanish pages). Done in the generators too (build_blood_topics, build_medicines, build_patient_pages,
  build_books); re-running them reproduces dist exactly (build_patient_pages needs `pip install qrcode`).
- Social library: Dec 13 YouTube video added (now 1,648). Metricool showed no Dec 14 posts at run time.
- medicines-es.html description shortened to 136 characters (was 187).
- Still open: Spanish aml-guide/genetics/health-guides/books; original scan-report, lymphoma, DVT and sickle cell pages
  (need Dr. Ehsan's review).

## Nightly update — December 15, 2026 (Tuesday; commits carry [skip netlify], goes live Sunday Dec 20)
- Search gap fixed: the homepage search and guide library did not list his own AML, cancer-visit, second-opinion, help-with-costs,
  CDH1 and genetics pages ("transporte", "segunda opinión", "CDH1" found nothing; "AML" only found MedlinePlus). 11 entries added
  through OTHER_PAGES in tools/build_blood_topics.py (now 57 original entries). Add future hand-made pages there.
- New aml-guide-es.html: Spanish translation of the existing aml-guide.html (no content added; same "individual clinician review not
  yet documented" note; Spanish NCI sources where they exist). hreflang and EN/ES links on both. It is hand-edited, like the
  English page: change both together. Spanish hub and cancer-visit-guide-es now link to it.
- Social library: 9 public posts from Dec 13–15 (Instagram, TikTok, Facebook) added (now 1,657).
- Still open: Spanish genetics/health-guides/books; original scan-report, lymphoma, DVT and sickle cell pages
  (need Dr. Ehsan's review).

## Nightly update — December 16, 2026 (Wednesday; commits carry [skip netlify], goes live Sunday Dec 20)
- New health-guides-es.html: Spanish translation of the existing health-guides.html (no content added; same "individual clinician
  review not yet documented" note; MedlinePlus Spanish links added). Hand-edited like the English page: change both together.
  Linked from the Spanish homepage footer; both languages are in the search box (OTHER_PAGES). hreflang and EN/ES links on both;
  the breast and iron sections now link to his fuller topic pages.
- Spanish homepage menu "Guías" (two visit guides only) is now "Temas de salud" → blood-disorders-es.html, like the English menu.
  The visit guides are still in the footer and in Start Here.
- Topic pages' review note said "sources below" although the sources are above it; now "sources listed on this page" (EN/ES).
- Social library: 7 public posts from Dec 14–16 added (now 1,664). Metricool note: ask for Instagram feed, TikTok and Facebook
  post fields in separate calls; asked for together they come back empty.
- Still open: Spanish genetics/books; original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 17, 2026 (Thursday; commits carry [skip netlify], goes live Sunday Dec 20)
- New genetics-es.html: Spanish translation of genetics.html's explanations, the 40-gene reading list and the ClinVar lookup (no
  clinical content added; says its individual clinical review is not yet documented). Gene entries still open the English directory,
  labelled "en inglés", except CDH1, which opens cdh1-guide-es.html. Hand-edited: change both languages together.
  Spanish homepage (Start Here "Resultados genéticos", FAQ, footer) now opens it instead of the CDH1 guide; in OTHER_PAGES (search).
- Social library: 8 public posts from Dec 16–17 added (now 1,672).
- Not done: NCI's Spanish versions of the two genetics fact sheets could not be confirmed, so the page links the English ones.
- Still open: Spanish books page; original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 18, 2026 (Friday; commits carry [skip netlify], goes live Sunday Dec 20)
- Skip link ("Skip to main content" / "Ir al contenido") on every page except 404 and the flyers; before, only the two homepages had
  one. In the generators and in the hand-made pages (.skip rule in visit-guides.css, genetics.css, guides/guide.css or the page's style).
- New books-es.html: tools/build_books.py now builds both languages (add a new book to BOOKS and to ES). "Libros" in the Spanish
  homepage menu, both languages in the search box (OTHER_PAGES), sitemap, hreflang and EN/ES links.
- Social library: 7 public posts from Dec 15–18 added (now 1,679).
- Checked all pages at 375 and 1280 px: no sideways scroll, script errors or missing local files.
- Running tools/build_patient_pages.py with a newer `qrcode` only reformats the flyers/QR files: restore those with git checkout.
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 19, 2026 (Saturday; commits carry [skip netlify], goes live Sunday Dec 20)
- New side-effects.html / side-effects-es.html (tools/build_patient_pages.py, SIDE_GROUPS): 25 side effects, each linking to the National
  Cancer Institute's page in that language (all 50 returned 200 on Dec 19). No advice of our own; the "call right away" list is copied
  from the medicines pages: change both together. Linked from the homepage search chips (replaces "Cancer and blood topics", still in
  the menu and Start Here), the "When should I call" answer, the footer, and the medicines pages. In OTHER_PAGES, so "llagas",
  "caída del cabello" and "efectos secundarios" now find it.
- Social page: the same post shared on several networks within 14 days is one card with a link to each; 238 posts saved without a
  caption (mostly September TikToks) and link-only posts are hidden on the page but stay in social-posts.json. 1,310 cards shown.
- Social library: 10 public posts from Dec 16–19 added (now 1,689).
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 20, 2026 (Sunday; weekly deploy of the December 14–20 work)
- Search box and guide library tested with about 80 everyday phrases (EN/ES). "cáncer del seno" had found only nasal cancer, and
  "qué es leucemia", "mi primera cita", "defensas bajas", "high white blood cells" found nothing. Now: little words are ignored
  (SMALL list in dist/home-search.js and in dist/patient-guides.html: change both together), words under 4 letters must start a word
  ("mri" had matched CAR T-cell therapy), pages in the reader's language rank first, and lay synonyms were added to the terms in
  tools/clinic_topics.py and tools/build_blood_topics.py. "Escanografía nuclear" also answers to "PET scan" (edited in the index).
- Homepage "Myth"/"Mito" label darkened (#b02a63): the old pink was 3.6:1, below the 4.5:1 reading standard.
- Social library: 4 public posts from Dec 19–20 added (now 1,693).
- All pages checked at 375 and 1280 px before the deploy: no sideways scroll, script errors, unlabeled controls or low-contrast text;
  all 52 cancer.gov links on the new side-effects and Spanish genetics pages returned 200.
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 21, 2026 (Monday; commits carry [skip netlify], goes live Sunday Dec 27)
- hreflang x-default (→ English page) added to the 28 EN/ES page pairs that lacked it (topic pages, hubs, medicines, AML, genetics,
  health guides). In build_blood_topics.py and build_medicines.py; aml-guide, genetics, health-guides edited by hand.
- Topic, hub, books, second-opinion, help-with-costs and side-effects pages (54): `<main id="main">` now starts before the
  .p-hero heading, so "Skip to main content" lands on the page title and axe no longer reports content outside landmarks.
  No visible change. In build_blood_topics.py, build_books.py, build_patient_pages.py.
- axe-core (WCAG 2 A/AA) on all 75 pages at phone width: no serious or critical issues. Remaining minor notes: homepage sections
  outside landmarks (.where, stats), medicines h1 outside main, flyers have no main (print pages, noindex).
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 22, 2026 (Tuesday; commits carry [skip netlify], goes live Sunday Dec 27)
- Social library: 6 public posts from Dec 21–22 (Instagram, TikTok, Facebook) added from Metricool (now 1,741). The Dec 20 TikTok
  GLP-1 post had been saved with the profile address; it now opens the video. (The Dec 19 X post "After 2 years of bone-strengthening
  drugs" still links to the X profile: its status URL was not available.) Metricool's Facebook id for the Dec 20 lymphedema post
  differs from the one already saved, so it was not added again.
- Accessibility: homepage hero (EN/ES) and medicines page title now sit inside `<main>` (tools/build_home.py, build_medicines.py);
  the homepage myth card is a labelled `<section>` (was `<aside>`, which may not sit inside main). Medicines combination table's
  first column header has a screen-reader label. axe (after animations settle): no issues on both homepages and medicines pages.
  Note: running axe before the homepage fade-in finishes reports false color-contrast hits; wait ~4 s.
- dist/_headers: .jpg, .svg and .ico now cached 30 days like .png; removed rules for retired /posters, /illustrations, /qr and the
  overlapping /favicon.* and /guides/*.css rules (Netlify merges values when two rules match one file).
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 23, 2026 (Wednesday; commits carry [skip netlify], goes live Sunday Dec 27)
- Social library: 5 public posts from Dec 21–23 added from Metricool (Facebook and Instagram fertility-before-treatment and melanoma
  vaccine posts, YouTube lung-cancer-in-never-smokers video); now 1,746. The other Dec 21–22 Metricool rows were already saved.
- Patient guide library (patient-guides.html): the cards in the page itself (shown before the search index loads, and what search
  engines read) are now his 24 English original guides instead of the first 24 MedlinePlus topics A–Z ("A1C", "Abortion"...).
  Once the index loads, the order is unchanged (original guides first). Hand-edited page.
- External link check of all 433 outside links on the site: no broken links (only bot-blocking 403/429 from CDC, NIH ODS,
  BenefitsCal, Patient Advocate Foundation and LinkedIn, which open normally in a browser).
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 24, 2026 (Thursday; commits carry [skip netlify], goes live Sunday Dec 27)
- Social library: 3 public posts from Dec 23 added from Metricool (Instagram reel and TikTok on HPV self-collected cervical screening,
  Facebook anito-cel CAR T for myeloma); now 1,749. YouTube showed nothing new for Dec 22–24.
- Homepage (EN/ES) Physician JSON-LD now has honorificSuffix "MD, PhD, FACP" (tools/build_home.py), matching Dec 23's About update.
  Note: the Dec 23 About commit (6cdaffe) lacked "[skip netlify]", but netlify-ignore.sh skips weekday builds anyway.
- Homepages and social page checked at 375 and 1280 px: no sideways scroll or script errors; the 8 credential chips wrap cleanly.
- Still open: original scan-report, lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).

## Nightly update — December 25, 2026 (Friday; commits carry [skip netlify], goes live Sunday Dec 27)
- New scans.html / scans-es.html ("Understand my scan", tools/build_patient_pages.py SCAN_GROUPS): links only, no advice of our own:
  RadiologyInfo.org pages (ACR/RSNA) in the reader's language for PET/CT, CT (body, chest, belly), MRI, bone scan, ultrasound, mammogram,
  breast MRI and "how to read your PET/CT / lung screening report", plus NCI staging and pathology-report pages and MedlinePlus imaging
  (all returned 200 on Dec 25), and four neutral questions to bring. Homepage Start Here step 2, the Scans chip and the scan-report FAQ
  now open it (tools/build_home.py; was MedlinePlus general imaging). In OTHER_PAGES (search) and the sitemap.
- Social library: 2 public posts from Dec 25 (Facebook, Instagram: staying active during treatment); now 1,751. YouTube none Dec 22–25.
- Netlify email Dec 24: invoice paid, memo "1000 credits per month" (the account now appears to have a paid credit plan). Weekly Sunday
  deploy rule unchanged.
- Still open: original lymphoma, DVT and sickle cell pages (need Dr. Ehsan's review).
