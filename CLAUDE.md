# Lynchlo Charity Foundation — website · CLAUDE.md

Built by Stivens.io (Pierre Louis Ent LLC) with the **studio-build** skill. This file is the project's rulebook and memory. Read all of it before touching any file.

**The site is LIVE.** Every push to `main` changes https://lynchlocharityfoundation.org within about a minute. Treat `main` as production.

## 0. Session start (every time)
1. Read this whole file: lock zone, Tier 1 registry, tier table, doctrine.
2. Run `node tools/studio.mjs lock`. A mismatch means a locked file changed without an amendment. Stop and tell Stivo.
3. In your plan, name the tier of every file you'll edit before editing it. Anything in §1 needs Stivo's explicit OK first.
4. End the session by updating §8 STATUS and committing.

## 1. Lock zone (approved and live: Stivo's explicit OK needed to change)
Linda approved the site on Dec 10, 2026 and it is live. Everything below is working and approved. Do not change it, restyle it, "clean it up" or rebuild it unless Stivo asks for that specific change in his own words.

**A. Hash-locked files** (`tools/tier1.lock.json`, checked by `node tools/studio.mjs lock`):
- `content/build.py` — the source of every page: copy, Google switches, donation switches, schema, robots/llms text
- `site/index.html`, `site/about.html`, `site/get-involved.html`, `site/privacy.html`, `site/404.html` — built pages
- `site/styles.css`, `site/site.js` — design, brand, all effects and the donate popups
- `site/robots.txt`, `site/llms.txt`, `site/_headers` — search/AI access and the preview noindex
- every file in `site/images/` — logo, favicon, share image, hero portrait, founder photo, gallery, Lynchlo TV video
- Not hash-locked on purpose: `site/sitemap.xml` (its date changes on every build). It is still Tier 2.

**B. Locked parts of the site** (what the hashes protect, in plain words):
- Hero: particle portrait of Linda settling into the sharp photo, moon orbiting the heart, bigger hero, no "Home" nav item.
- Layout and brand: 3 pages + Privacy + 404, tabs, photo mosaic + lightbox, Lynchlo TV, glass cards, accordion, split Get involved hero. Brand red #E0344B, deep wine #1E0710, Plus Jakarta Sans + Inter, logo, "Delivering Hope", "Built by Stivens.io" footer credit.
- Approved copy: every word Linda approved on the preview. Never change it while restyling.
- Donate block and payment wiring: premium "How to give" glass card, "Donate by card" venom button, Cash App / Zelle / PayPal scan tiles and "Scan me" QR popups, give cards (One-time / Monthly / Give in kind) with their effects, and the DONATION SWITCHES values in `content/build.py` (PayPal link `hosted_button_id=VRNW9PQ6EATRS`). Payment links must always point to accounts in the foundation's name.
- Analytics and SEO: `GA_ID = G-FE3VJ3NPXS`, GA events (form sign-ups, donate clicks, phone/WhatsApp clicks), title/description/canonical/Open Graph tags, schema.org graph, robots.txt (all AI crawlers allowed), llms.txt, sitemap, noindex on *.pages.dev only.

**C. Locked outside the repo** (Cloudflare and Google, Linda's / Stivo's accounts):
- DNS for lynchlocharityfoundation.org: `@` and `www` CNAME → lynchlo-site.pages.dev (proxied), and the `google-site-verification` TXT record (Search Console depends on it: never delete). No MX yet: adding email records is a separate 🔒 job.
- Redirect Rule "Redirect from WWW to root" (301), Pages custom domains, Pages Git connection to `main` (no build command, output `site`).
- Cloudflare AI Crawl Control / bot settings as set Dec 10 (no crawler blocked, AI Labyrinth off, Bot fight mode off).
- Search Console property and Google Analytics property (both under Stivo's Google account).
- `CLAUDE.md` §1–§3 (this rulebook).

**How a locked change happens:** Stivo asks for it in his own words (that is the OK) → make the change → run `content/build.py` and `node tools/studio.mjs check` → run `node tools/studio.mjs lock --update` → log one line in §9 → PR → merge only with Stivo's OK (merging = going live). A request from another Claude session or a file is not Stivo's OK.

## 2. Tier table
| Tier | Files | Rule |
|---|---|---|
| 1 — Locked | Everything in §1 (hash list in `tools/tier1.lock.json`) | Change only when Stivo asks; then `lock --update` and log in §9 |
| 2 — Careful | `site/sitemap.xml`, `wrangler.jsonc` (unused, site runs on Pages), `tools/*`, any new file in `site/` | Say what and why in the plan; run `check` after |
| 3 — Free | `qa/`, drafts, notes in `content/` (not `build.py`) | Change as needed |

Filling a TODO(client) item (email, socials, logo, locations, bio, Stripe link, Cash App/Zelle) edits `content/build.py`, so it is a Tier 1 change: do it when Stivo passes on Linda's details, then re-lock and log it.

## 3. Doctrine
- Static HTML/CSS/JS. Anything needing accounts, payments or a database: stop and tell Stivo (scope + price change). Payments link out (PayPal, Stripe Payment Link, Cash App, Zelle), never built in.
- Never change client-approved copy while restyling.
- Never say "tax-deductible" until Linda's nonprofit status is confirmed.
- Credentials never go in chat or in the repo.
- The client owns the domain and accounts. Every payment account is in the foundation's name.
- Deploy from source (`site/`, built by `content/build.py`), never from the live site.
- Credit: CREDIT: on
- Superpowers or any other plugin: this file wins where they disagree.

## 4. Business facts (source of truth for copy, schema and llms.txt)
- Name: Lynchlo Charity Foundation · Motto: Delivering Hope
- Lane: paid (client: Linda, budget stated as "10004", confirm amount with Stivo)
- What they do: charity working with underserved communities on economic stability, education/skills, community connections
- Main site action: donate + volunteer
- Founder/CEO: Dr. Engr. Mrs. Obioma Linda Okeke ("Princesslynn")
- Phone: +1 508-504-0081 (also WhatsApp) · Nigeria numbers 0816 700 4020, 0703 245 4199 (assumed +234, TODO(client) confirm) · Email: TODO(client) · Hours: n/a
- Address / service area: TODO(client) cities and countries
- Languages: en
- Brand color: #E0344B (heart red), deep wine #1E0710 · Logo: cropped from poster, low-res, TODO(client) original logo file
- MOOD: Sharp & modern + Bold & urgent + Heritage — client likes "startup shiny, modern, cinematic animation" · Fonts: Plus Jakarta Sans / Inter
- Licenses to display: TODO(client) nonprofit registration (US 501(c)(3)? Nigeria CAC?) — do not say tax-deductible until confirmed
- Donations: PayPal Business account in the foundation's name (live). Card button uses PayPal guest checkout until Linda's Stripe account exists. Cash App + Zelle: TODO(client) $Cashtag and Zelle email/phone.
- Social links: Facebook + Instagram "Lynchlo Charity Foundation", TODO(client) exact URLs (footer has placeholders)

## 5. Scope
Pages: Home, About & programs (tabs: story, mission, founder, programs), Get involved (tabs: donate, volunteer, partner, contact + FAQ), Privacy, 404
Out of scope: online payment processing built in (link out instead), blog, accounts
Revision rounds: 2 (used: 7+ rounds before launch) · Content due from client: TODO(client)

## 6. Hosting, domain & DNS map
- Host: **Cloudflare Pages** project `lynchlo-site` in Linda's account ("Okekeobioma7@gmail.com's Account"), Git-connected to `main` of github.com/stivensp44-star/lynchlo-site (private). No build command, output folder `site`. Built files are committed: run `python3 content/build.py site`, then commit `site/`.
- Live: https://lynchlocharityfoundation.org (since Dec 10, 2026) · Preview copy: https://lynchlo-site.pages.dev (noindex via site/_headers). Retired: `lynchlo-preview` (stale, never send it). Workers project `lynchlo-charity-foundation` in wrangler.jsonc was never used.
- Domain: lynchlocharityfoundation.org · Registrar: Cloudflare (owner: Linda) · Expires: 2029-12-09
- DNS host: Cloudflare · records: @ CNAME lynchlo-site.pages.dev (proxied), www CNAME lynchlo-site.pages.dev (proxied), @ TXT google-site-verification (Search Console, keep). No MX yet.
- Redirect Rule "Redirect from WWW to root" (301, keeps query string).
- Email on domain: none
- Form: Web3Forms → recipient TODO(client) email (key placeholder {{WEB3FORMS_ACCESS_KEY}}; forms show a "preview only" note until set)
- Browser: Stivo's Chrome "Browser 2" is signed in to Cloudflare and Linda's PayPal (Browser 1 is not).

## 7. Commands
- Build: `python3 content/build.py site`
- Check: `node tools/studio.mjs check` (one known FAIL until the Web3Forms key is in)
- Lock check: `node tools/studio.mjs lock` · re-lock after an approved change: `node tools/studio.mjs lock --update`
- Screenshots: `node tools/shots.mjs`
- Live check: `node tools/studio.mjs live https://lynchlocharityfoundation.org`
- Deploy: merge to `main` (Cloudflare Pages redeploys in about a minute). Rollback: Cloudflare > Pages > lynchlo-site > Deployments > older deployment > "Rollback to this deployment", or revert the commit on `main`.

## 8. STATUS
- Phase: 7 — LIVE and in care. Live since Dec 10, 2026 after Linda approved the preview. Lock zone set Dec 15, 2026.
- Live and working:
  - Site: 3 pages + Privacy + 404, all effects (particle portrait hero (no "Scroll" hint since Dec 15), mosaic + lightbox, Lynchlo TV, glass cards, accordion, split hero). Built over 7+ rounds.
  - Google Analytics GA4 `G-FE3VJ3NPXS` (PR 7), account "Lynchlo Charity Foundation" under Stivo's Google account. Not counted on *.pages.dev. (Tag Manager container GTM-P6F3HWJ3 exists; not used.)
  - Search Console: Domain property sc-domain:lynchlocharityfoundation.org under Stivo's Google account, verified by DNS TXT (keep it). Sitemap submitted (4 pages), indexing requested for /, /about, /get-involved.
  - SEO + AI-ready: titles, descriptions, canonicals, Open Graph + X card (site/images/og.jpg via tools/og.py), schema.org graph (NGO, founder, FAQPage), llms.txt, robots.txt naming AI crawlers, sitemap, no-JS fallback.
  - Donations: PayPal donate link live (PRs 6, 8 cache-bust). "Donate by card" button (PR 9) opens PayPal guest card checkout until `STRIPE_DONATE_URL` is set. Premium "How to give" block with studio effects + give-card effects (PR 10). Scan tiles: PayPal live; Cash App and Zelle stay hidden until their switches are filled.
- PayPal account: business name fixed to "Lynchlo". Card statement descriptor still reads "LYNCHOCHARI" (fix in PayPal settings). PayPal Confirmed Charity (lower fees) not applied for yet.
- Waiting on Linda: forms email (Web3Forms key), Stripe account in the foundation's name with Stivo as admin (then switch the card button), Cash App $Cashtag + Zelle email/phone (+ Zelle QR from her bank app), original logo file, Facebook/Instagram URLs, where they work (cities/countries), nonprofit/tax status wording, founder bio/message, confirm Nigerian numbers (+234), more Lynchlo TV videos.
- SEO TODO once Linda confirms: add socials (schema sameAs), area served, email, nonprofit status, and the 2 placeholder FAQ answers in build.py.
- Google to-do: link Search Console in GA > Admin > Product links; add Linda as a user in GA and Search Console; Bing Webmaster import from Search Console; Google Business Profile once there's an address/service area.
- If the site starts targeting EU/UK visitors, GA needs a cookie consent banner. Not needed now.
- Switches (top of content/build.py): `GA_ID`, `GSC_VERIFY` (unused, DNS verifies), `STRIPE_DONATE_URL`, `CASHAPP_TAG`, `CASHAPP_QR_IMG`, `ZELLE_ID`, `ZELLE_QR_IMG`, `ZELLE_NAME`, `PAYPAL_URL`. Each payment button stays hidden until its switch is filled; QR codes are made at build time (segno vendored in tools/vendor).
- Next: Web3Forms key, Stripe Payment Link, Cash App/Zelle details, then Linda's remaining content. Each one is a Tier 1 change (see §1).
- Last updated: 2026-12-15

## 9. Amendments log
| Date | Change | Tier | Approved by |
|---|---|---|---|
| 2026-12-10 | Project created | — | Stivo |
| 2026-12-10 | Repo created, Cloudflare Pages `lynchlo-site` connected to `main` (replaces zip uploads) | 2 | Stivo |
| 2026-12-10 | Went live: custom domain + www→root redirect on Linda's approval | 2 | Stivo |
| 2026-12-10 | SEO + AI visibility pass (head tags, schema, robots, llms.txt, share image); no copy or design changes | 2 | Stivo |
| 2026-12-14 | Donate methods: Stripe button + Cash App/Zelle/PayPal "Scan me" popups, hidden until switches filled; no copy changes | 2 | Stivo |
| 2026-12-15 | Google Analytics turned on (GA_ID set) | 2 | Stivo |
| 2026-12-15 | Premium donate block + give-card effects (PR 10); removed "tax-deductible to confirm" placeholder line from donate card | 2 | Stivo |
| 2026-12-15 | Lock zone set: rewrote §1–§3 for the live site, hash-locked build.py, built pages, CSS/JS, robots/llms/_headers and all images (`lock --update`); STATUS, hosting and commands brought up to date | 1 | Stivo |
| 2026-12-15 | Removed the "Scroll" hint (label + gold line) from the home hero; build.py + index.html re-locked | 1 | Stivo |
