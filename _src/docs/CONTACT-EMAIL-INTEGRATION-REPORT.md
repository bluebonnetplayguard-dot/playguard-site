# Contact and email integration
| Item | Value | Status |
|---|---|---|
| Public phone | (346) 291-7280, tel:+13462917280 | VERIFIED COMPLETE on PlayGuard live |
| General | info@texasplaygroundsafety.com | Shown; forwarding receipt unverified |
| Sales/installation/commercial/vendors/bids | sales@texasplaygroundsafety.com | Shown; receipt unverified |
| Inspections/HIC/audits/litigation | inspections@texasplaygroundsafety.com | Shown; receipt unverified |
| MX for texasplaygroundsafety.com | 2 mail servers set (Porkbun forwarding) | Present |
| DMARC | none | Fix needs owner |
| Outgoing mail (SendGrid) | Not used by these static sites | N/A unless approved |

## Form routing (mailto, by inquiry type)
PlayGuard: /instant-quote/ → sales@, /commercial/ → sales@, /contact/ inspection form → inspections@, /contact/ conflict check → inspections@. Texas: /contact/ → info@, /network/ → sales@.

## To get real delivery, confirmations and notifications
Set `form_endpoint` in each config to the owner's existing Apps Script web app (ends in /exec). The site JS already POSTs form data there and falls back to email. The script would send the admin notification and customer confirmation from the owner's Gmail (about 100 emails/day). Then run one test per form and confirm receipt.
