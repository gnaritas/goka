# Goka — deploy record (t_5a031af7)

- Origin: https://goka-demo.up.railway.app (Railway, project onsmalltalk-fleet-3 c4a606c9, service accb33e0-3d4d-4306-95e0-53ca07f4d795)
- Repo: github.com/gnaritas/goka (public). Provider pin: railpack.json node + package.json (startCommand node server.js).
- Pages: 10 (index, menu, counter, lounge, about, gallery, contact, privacy, thanks, 404) + sitemap + robots.
- Facts source: card t_5a031af7 verified-facts (press: Chron/Hoodline/CommunityImpact) + menu transcribed verbatim from the shop's own posted menu card photo (photos/photo-6.jpg, Google listing).
- Photos: 6 harvested from shop's Google listing (photos_receipt.json, fid 0x8640c1c5d07d1bd5:0x490e732227a72f13, name+addr match verified); 5 shown (photo-1,3,4,5 food + photo-6 menu card), photo-2 dropped as dup.
- Mail relay: Brevo HTTP API (BREVO_API_KEY env); contact POST -> 303 /thanks proven 2026-12-04.
- Funnels: canonical OPEN/CLICK/CONTACT lines proven on final container 653e67d9 (pixel_events goka x4, funnel_daily 2026-12-04 row, coverage row).
- noindex: all demo pages meta robots noindex,nofollow + server x-robots-tag header (verified live).
- Final deploys: d691b5f2 (copy fix "highly crafted" + stacked h1 kanji), 653e67d9 (wordmark inline pin). Both SUCCESS; 653e67d9 is the live container.
- Sweep: render_sweep PASS x2 (final run after 653e67d9): 20/20 shots, 0 overflow px at 390/1280, 0 console errors (except expected 404 resource line), headers visible, map iframe DOM-count 1 on / and /contact.
- _verify.py: PASS all 10 pages, site-level identical_nap_footer/sitemap/robots/404/pixel all true, max weight 442KB (gallery).
- Vision adjudication 2026-12-04: deskA 7 claims ALL adjudicated artifact/misread (map blank = headless artifact class, resource chain 301->200 pb-geo correct == amalia sibling; photo tiles std 52-68; text claims absent from raw HTML; footer single variant). mobA2 CLEAN. mobA1/mobB text claims: Montoise/Keppo/dakon/クールド/348 all absent (misreads); real fix = "high crafted"->"highly crafted" x2. h1 kanji stacking = intentional design (巴 orphan was the only true visual complaint).
- Ledger: PITCHED not yet — awaiting send window; owner email rafael@gitanocapital.com (gitanocapital.com homepage published, sister-route class).
