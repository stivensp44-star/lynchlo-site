# Lynchlo Charity Foundation — website · CLAUDE.md

Built by Stivens.io (Pierre Louis Ent LLC) with the **studio-build** skill. This file is the project's rulebook and memory. Read all of it before touching any file.

## 0. Session start (every time)
1. Read this whole file: lock zone, Tier 1 registry, tier table, doctrine.
2. Run `node tools/studio.mjs lock`. A mismatch means a Tier 1 file changed. Stop and tell Stivo.
3. In your plan, name the tier of every file you'll edit before editing it.
4. End the session by updating §8 STATUS and committing.

## 1. Lock zone
Never edit these without an amendment approved by Stivo and logged in §9:
- Tier 1 files listed in `tools/tier1.lock.json` (client-approved copy and legal text)
- `CLAUDE.md` §1–§3 (this rulebook)
- DNS records for email (MX, SPF, DKIM, DMARC) — see §6

## 2. Tier table
| Tier | Files | Rule |
|---|---|---|
| 1 — Locked | Files in `tools/tier1.lock.json` | Change only by a logged amendment, then `lock --update` (Stivo's yes) |
| 2 — Careful | `site/*.html` structure, `site/styles.css`, `site/site.js`, `wrangler.jsonc`, `site/.htaccess`, `.github/workflows/*`, `tools/*`, §6 DNS map | Say what and why in the plan; run `check` after |
| 3 — Free | `content/`, `qa/`, drafts, placeholders | Change as needed |

## 3. Doctrine
- Static HTML/CSS/JS. Anything needing accounts, payments or a database: stop and tell Stivo (scope + price change).
- Never change client-approved copy while restyling.
- Credentials never go in chat or in the repo.
- The client owns the domain and accounts.
- Deploy from source (`site/`), never from the live site.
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
- Brand color: #E0344B (heart red) · Logo: cropped from poster, low-res, TODO(client) original logo file
- MOOD: Sharp & modern + Bold & urgent + Heritage — client likes "startup shiny, modern, cinematic animation"; red brand carries dark cinematic bands · Fonts: Plus Jakarta Sans / Inter
- Licenses to display: TODO(client) nonprofit registration (US 501(c)(3)? Nigeria CAC?) — do not say tax-deductible until confirmed
- Booking tool link: none · Donation method: TODO(client)
- Social links: Facebook + Instagram "Lynchlo Charity Foundation", TODO(client) exact URLs (footer has placeholders)

## 5. Scope
Pages: Home, About & programs (tabs: story, mission, founder, programs), Get involved (tabs: donate, volunteer, partner, contact + FAQ), Privacy, 404
Out of scope: online payment processing built in (link out instead), blog, accounts
Revision rounds: 2 · Content due from client: TODO(client)

## 6. Hosting, domain & DNS map
- Host: Cloudflare Workers (static assets) in Linda's account ("Okekeobioma7@gmail.com's Account") · name: lynchlo-charity-foundation — NOT deployed yet
- Repo: github.com/stivensp44-star/lynchlo-site (private). Push to `main` = Cloudflare Pages auto-updates the preview (no build command, output folder `site`). Built files are committed: run content/build.py, then commit site/. · build helper: content/build.py regenerates site/*.html
- Preview: Cloudflare Pages project `lynchlo-site` → https://lynchlo-site.pages.dev (noindex via site/_headers on *.pages.dev only). Old direct-upload project `lynchlo-preview` is retired.
- Domain: lynchlocharityfoundation.org · Registrar: Cloudflare (owner: Linda) · Expires: 2029-12-09
- DNS host: Cloudflare · zero records as of 2026-12-10
- Email on domain: none
- Form: Web3Forms → recipient TODO(client) email (key placeholder {{WEB3FORMS_ACCESS_KEY}})
- RULE from Stivo: nothing goes live before Linda approves the preview.

## 7. Commands
- Check: `node tools/studio.mjs check`
- Screenshots: `node tools/shots.mjs`
- Live check: `node tools/studio.mjs live https://{{domain}}`
- Deploy (Cloudflare): `npx wrangler deploy` · preview: `npx wrangler versions upload` · rollback: `npx wrangler rollback`
- Deploy (Hostinger): push to `main` (the GitHub Action publishes `site/` to the `hostinger` branch) · manual fallback in 05-deploy-hostinger.md

## 8. STATUS
- Phase: 4 — Preview (waiting on Linda's review and content)
- Done: 3-page site built over 7+ rounds (particle portrait hero, photo mosaic + lightbox, Lynchlo TV, glass cards, accordion, split Get involved hero; latest: no Home nav item, moon orbits the heart, bigger hero). QA screenshots clean.
- Preview (auto-updating): https://lynchlo-site.pages.dev — Cloudflare Pages project `lynchlo-site` in Linda's account, Git-connected to this repo. Every push to `main` redeploys it in about a minute. No build command, output folder `site`. Noindex on *.pages.dev via site/_headers.
- Browser note: Stivo's Chrome "Browser 2" is signed in to Cloudflare (Browser 1 is not).
- Retired: old direct-upload project `lynchlo-preview` (https://lynchlo-preview.pages.dev) is stale, no longer updated. Don't send it to Linda.
- RULE: nothing goes live on lynchlocharityfoundation.org (no custom domain, no DNS) until Linda approves the preview.
- Waiting on Linda: email for forms (Web3Forms key), donation method, original logo file, Facebook/Instagram URLs, nonprofit/tax status, where they work (cities/countries), founder bio/message, confirm Nigerian numbers (+234), more Lynchlo TV videos.
- SEO + AI-ready (Dec 10): every page has title, description, canonical, robots, Open Graph + X share card (site/images/og.jpg, made by tools/og.py), schema.org graph (NGO, founder Person, WebSite, page type, breadcrumbs, FAQPage on Get involved), fuller llms.txt, robots.txt that names AI crawlers, sitemap with lastmod, 404 noindex, no-JS fallback (all tabs and text show without JavaScript). All URLs come from `D` at the top of content/build.py (already the real domain).
- SEO TODO(client): add Facebook/Instagram URLs (schema sameAs), area served, email, nonprofit status, and the 2 placeholder FAQ answers to the schema in build.py once Linda confirms.
- Launch-day SEO steps: (1) in Cloudflare for lynchlocharityfoundation.org, check AI Crawl Control / "Block AI bots" and managed robots.txt are OFF, or AI assistants get blocked; (2) add the site to Google Search Console and Bing Webmaster Tools and submit /sitemap.xml; (3) test a page at search.google.com/test/rich-results and the share card at opengraph.xyz.
- Next: Linda reviews preview → fill her content → Stivo's yes → connect the real domain.
- Last updated: 2026-12-10

## 9. Amendments log
| Date | Change | Tier | Approved by |
|---|---|---|---|
| 2026-12-10 | Project created | — | Stivo |
| 2026-12-10 | Repo created, Cloudflare Pages `lynchlo-site` connected to `main` (replaces zip uploads) | 2 | Stivo |
| 2026-12-10 | SEO + AI visibility pass (head tags, schema, robots, llms.txt, share image); no copy or design changes | 2 | Stivo |
