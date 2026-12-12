# Urgent production audit (2026-12-12)

## P0: private phone number on PlayGuardPros.com
- Reported: private forwarding number shown publicly.
- Verified: it WAS on every page (header, footer, schema, Lake Charles page and FAQ) until commit 393ff3b (2026-12-11 19:17 UTC) replaced it with (346) 291-7280. GitHub Pages deploy of 393ff3b succeeded.
- Now: full scan of current repo (pages, schema, JS, sitemap, llms.txt, source) finds 0 matches for any format of the old number. Live /payments/ page fetched externally 2026-12-12 shows only tel:+13462917280.
- Status: VERIFIED COMPLETE (current production).
- Historical exposure (not changed; needs owner decision): older commits in the public GitHub repo still contain it; search engines and directories (Google Business Profile, BBB, Bing) may still show it. Rewriting git history or editing listings needs the owner's approval and sign-in.

## P0: TexasPlaygroundSafety.com accessibility
- Verified: HTTPS answers with a valid certificate, but the domain only redirects to Porkbun's parking page (robots.txt redirects off-site). There is no site deployed, so nothing to "restore". Hosting is not DigitalOcean.
- Update 2026-12-12: the official build is the Cloudflare Worker version (22 pages, live on the workers.dev preview). To publish it, point the domain's nameservers at Cloudflare (the zone already exists and is pending), with the owner's approval. The 12-page GitHub Pages ZIP is superseded; do not publish it.
- Status: BLOCKED (owner approval + repo).

## P1: construction company email
- Verified removed from current PlayGuard source and build (commit 393ff3b). Live page shows the three texasplaygroundsafety.com addresses.
- Status: VERIFIED COMPLETE.

## P1: lead delivery
- Verified: forms are static and open the visitor's email program (mailto) with a filled-in request. Since 2026-12-12 each form addresses the right inbox: quote and commercial → sales@, inspection and attorney conflict check → inspections@. Texas: contact → info@, network → sales@.
- No server delivery, confirmations or admin notifications. The owner's Dec 10 Google Apps Script lead-email web app can be set as `form_endpoint` (free, existing). Its address is needed.
- Status: IN PROGRESS / BLOCKED on endpoint address.

## Infrastructure difference from the directive
Directive assumes DigitalOcean, SendGrid and databases. Actual: static GitHub Pages sites, Porkbun DNS and email forwarding. No server, database, API keys or environment variables exist in either project. No new infrastructure was created.

## Newly found
- No DMARC record on either domain (email spoofing risk). Fix: Porkbun TXT `_dmarc` = `v=DMARC1; p=none; rua=mailto:info@texasplaygroundsafety.com`. Needs owner (DNS change).
- GitHub Pages can't send HSTS/CSP headers; would need Cloudflare in front (owner decision, free).
- Office address mismatch: config says 410 Chestnut Business Park Dr; earlier notes say 401 Chestnut Business Parkway. Owner to confirm.
