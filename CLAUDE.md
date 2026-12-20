# CLAUDE.md: PlayGuardPros.com and TexasPlaygroundSafety.com
Permanent instructions from the owner (Brennan Brooks), adopted 2026-12-12. Apply to every session on either site. Keep valid existing notes.

## Priority order (do not reverse without the owner's written approval)
1. Security and privacy  2. Availability  3. Communication (phone and text, email, forms)  4. Lead generation  5. Search crawlability  6. Conversion  7. Revenue features  8. Business expansion  9. Visual improvements

## Production readiness gate (must pass before ANY new animation, redesign, experimental feature or cosmetic work)
Both sites public over HTTPS; correct phone only; private forwarding number nowhere public; correct business emails that work; forms deliver; confirmations and admin notifications work (or the owner has accepted the documented limit); navigation works on desktop and mobile; search engines can crawl; no open critical errors. Status lives in `docs/PRODUCTION-READINESS-CHECKLIST.md`.

## Rules
- Verify every reported problem yourself on production before changing anything. Label findings: previously reported, currently verified, resolved, unverified, newly found.
- Never call something done without proof: no "delivered" without a received email, no "deployed" without checking production, no "indexed" without Search Console confirmation, no "removed" without scanning production.
- Reuse existing code, hosting, DNS and email. No new accounts, servers or paid services without approval. Never ask for passwords, API keys or tokens in chat; never commit them.
- Save credits: batch edits, targeted scans, update docs instead of re-researching.
- Never fabricate credentials, reviews, projects, partnerships, prices, coverage or compliance claims. Inspection and installation by the same company must be disclosed.

## Fixed facts
- Only public phone (owner's decision 2026-12-20): (346) 913-1275, `tel:+13469131275`, text `sms:+13469131275`. It lives ONLY in `_src/config.json` `businessContact` (phone, displayPhone, callLink, textLink); every page, button, schema, form and `/assets/business-contact.js` reads it from there. Text is the first contact option for quotes and estimates. The earlier Google Voice line and the Quo line are retired from all pages. The owner's old 337-area forwarding number must never appear anywhere public (pages, schema, JS, docs, ZIPs). Before every push, scan the built site and source for retired numbers (keep the 337 number itself out of the repo).
- Emails (Porkbun forwarding): info@texasplaygroundsafety.com (general), sales@texasplaygroundsafety.com (installation, assembly, equipment, commercial, vendors, bids), inspections@texasplaygroundsafety.com (inspections, HIC testing, audits, litigation support).
- Payments: Square link https://square.link/u/bCu9umM4 (amount type unconfirmed). No calculated totals or card surcharge until verified and approved.
- Hosting: PlayGuardPros.com is GitHub Pages (static). TexasPlaygroundSafety.com's OFFICIAL build is the Cloudflare Worker `texasplaygroundsafety` (22 pages, lead form with Turnstile, KV lead backup, rate limit, retry cron, security headers; preview at texasplaygroundsafety.bluebonnetplayguard.workers.dev; owner's copy of the source: TexasPlaygroundSafety-OFFICIAL-source-2026-12-12.zip). The earlier 12-page GitHub Pages build of Texas (`_src/settings.json`) is superseded: do not publish it. Any unique content from it gets merged into the Worker build. DNS at Porkbun. There is no DigitalOcean server, database or SendGrid integration in these projects. Do not build one without approval.
- PlayGuardPros.com = installation and assembly ("You buy it. We build it."), Greater Houston, Southeast Texas, Southwest Louisiana. TexasPlaygroundSafety.com = inspections, testing, standards, consulting ("Protecting children. Reducing risk. Raising standards."). Don't target the same search intent on both.
- Owner commitment (use with verified support only): "If I would not allow my own children to use the equipment, then my company's name is not going on the installation." Brennan Brooks, Owner & Certified Playground Safety Inspector.

## Build
PlayGuard: edit `_src/config.json`, run `python _src/build.py` (Python 3.8+, no packages), commit, push. GitHub Pages publishes the repo root of `main`. Texas: Node generator (`npm run build`, `npm test`), Worker bundle `src/worker.mjs`, deployed to Cloudflare Workers with static assets.
