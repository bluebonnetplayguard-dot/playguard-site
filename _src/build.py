#!/usr/bin/env python3
"""Builds playguardpros.com into the folder above this one (the GitHub Pages root).
Usage (from this _src folder):  python build.py            -> writes the site to ..
                                 python build.py OUTDIR     -> writes the site to OUTDIR
Needs only Python 3.8+. Business details live in config.json."""
import os, sys, json, shutil, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from icons import icon
from art import page_art
import content_services, content_areas, content_main, content_more, content_equipment

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, ".."))
VER = "20261211c"

NAV = [
 ("Playgrounds", "m-play", [("/services/playground-installation/", "slide", "Playground installation", "Commercial and residential"),
    ("/services/playground-inspections/", "clipboard", "Safety inspections", "CPSI audits and annual checks"),
    ("/services/hic-impact-testing/", "drop", "HIC impact testing", "ASTM F1292 surface testing"),
    ("/services/playground-surfacing/", "layers", "Surfacing", "Wood fiber, rubber, poured, turf"),
    ("/services/playground-repairs/", "wrench", "Repairs and removal", "Fix, relocate, replace"),
    ("/services/expert-witness/", "scale", "Litigation support", "For attorneys and insurers"),
    ("/services/ada-compliance/", "access", "ADA play-area review", "2010 ADA, ASTM F1951"),
    ("/resources/fall-zones-and-surfacing/", "book", "Safety guide", "Use zones and surfacing")]),
 ("Assembly", "m-asm", [("/services/playset-assembly/", "playset", "Playsets and swing sets", "Checked by a CPSI"),
    ("/services/gazebo-assembly/", "gazebo", "Gazebos and pergolas", "Anchored for wind"),
    ("/services/shed-assembly/", "shed", "Sheds and greenhouses", "Square on a level base"),
    ("/services/basketball-goal-installation/", "hoop", "Basketball goals", "In-ground and portable"),
    ("/services/trampoline-assembly/", "tramp", "Trampolines", "With wind anchors"),
    ("/services/fitness-equipment-assembly/", "dumbbell", "Fitness equipment", "Home and commercial"),
    ("/services/furniture-assembly/", "chair", "Furniture", "Home, office, patio"),
    ("/retailer-installation/", "box", "Bought it at a store?", "Any retailer, any brand")]),
 ("Commercial", "/commercial/", None),
 ("Service areas", "m-area", [("/service-areas/greater-houston/", "building", "Greater Houston", "Tomball home base"),
    ("/service-areas/southeast-texas/", "pin", "Southeast Texas", "Golden Triangle"),
    ("/service-areas/southwest-louisiana/", "map", "Southwest Louisiana", "Lake Charles area"),
    ("/service-areas/texas/beaumont/", "pin", "Beaumont, TX", "Jefferson County"),
    ("/service-areas/texas/port-arthur/", "pin", "Port Arthur, TX", "Jefferson County"),
    ("/service-areas/texas/orange/", "pin", "Orange, TX", "Orange County"),
    ("/service-areas/louisiana/lake-charles/", "pin", "Lake Charles, LA", "Calcasieu Parish"),
    ("/service-areas/louisiana/sulphur/", "pin", "Sulphur, LA", "Calcasieu Parish")]),
 ("Resources", "/resources/", None),
 ("About", "/about/", None),
]

def header(path):
    lis = []
    for label, tgt, items in NAV:
        if items is None:
            cur = ' aria-current="page"' if path.startswith(tgt) else ""
            lis.append(f'<li><a class="top" href="{tgt}"{cur}>{label}</a></li>')
        else:
            links = "".join(f'<a href="{h}"><span class="ico">{icon(i)}</span><span><b>{t}</b><span>{x}</span></span></a>' for h, i, t, x in items)
            foot = {"m-play": f'<div class="mega-foot"><span>Led by a Certified Playground Safety Inspector</span><a href="/services/">All services →</a></div>',
                    "m-asm": f'<div class="mega-foot"><span>Independent installer, any retailer</span><a href="/instant-quote/">Get a quote →</a></div>',
                    "m-area": f'<div class="mega-foot"><span>Check your ZIP code</span><a href="/service-areas/">Service area map →</a></div>'}[tgt]
            lis.append(f'<li><button class="top" aria-expanded="false" aria-controls="{tgt}">{label}{icon("chev")}</button><div class="mega" id="{tgt}">{links}{foot}</div></li>')
    drawer = []
    for label, tgt, items in NAV:
        if items is None: drawer.append(f'<a class="dl" href="{tgt}">{label}</a>')
        else: drawer.append(f'<details><summary>{label}</summary>' + "".join(f'<a href="{h}">{t}</a>' for h, i, t, x in items) + '</details>')
    drawer.append('<a class="dl" href="/contact/">Contact</a>')
    return f"""<a class="skip" href="#main">Skip to main content</a>
<div class="topbar"><div class="wrap"><span>CPSI-led playground installation &amp; safety · Greater Houston · Southeast Texas · Southwest Louisiana</span><span class="tb-right"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{TEL}">{TELD}</a></span></div></div>
<header class="hdr"><div class="wrap">
<a class="brand" href="/" aria-label="{BRAND} home"><img src="/assets/logo-mark.png" alt="" width="46" height="46"><span><b>BLUEBONNET PLAYGUARD</b><small>{CFG['tagline']}</small></span></a>
<nav class="nav" aria-label="Main"><ul>{"".join(lis)}</ul></nav>
<a class="btn btn-quote" href="/instant-quote/">Get a quote{icon("arrow")}</a>
<a class="hdr-call" href="tel:{TEL}" aria-label="Call {TELD}">{icon("phone")}</a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer">{icon("menu")}</button>
</div></header>
<div class="drawer" id="drawer" inert><div class="drawer-panel" role="dialog" aria-modal="true" aria-label="Menu">
<div class="drawer-head"><a class="brand" href="/"><img src="/assets/logo-mark.png" alt="" width="40" height="40"><span><b>BLUEBONNET PLAYGUARD</b></span></a><button class="burger drawer-close" style="display:grid" aria-label="Close menu">{icon("close")}</button></div>
{"".join(drawer)}<a class="btn" href="/instant-quote/">Get a quote{icon("arrow")}</a><a class="btn btn-ghost" href="tel:{TEL}" style="margin-top:10px">Call {TELD}</a></div></div>"""

def footer():
    col = lambda title, items: f'<div><h4>{title}</h4><ul>' + "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in items) + "</ul></div>"
    return f"""<footer class="foot"><div class="wrap"><div class="foot-grid">
<div><a class="brand" href="/"><img src="/assets/logo-mark.png" alt="" width="46" height="46"><span><b>BLUEBONNET PLAYGUARD</b><small>{CFG['tagline']}</small></span></a>
<p class="nap"><b style="color:#fff">{NAME}</b><br>{CFG['street']}, {CFG['suite']}<br>{CFG['city']}, {CFG['state']} {CFG['zip']}<br><a href="tel:{TEL}">{TELD}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{CFG['hours_text']}</p>
{f'<p><a href="{CFG["facebook_url"]}" rel="noopener">Facebook</a></p>' if CFG.get("facebook_url") else ""}</div>
{col("Playgrounds", [("/services/playground-installation/","Playground installation"),("/services/playground-inspections/","Safety inspections"),("/services/hic-impact-testing/","HIC impact testing"),("/services/playground-surfacing/","Surfacing"),("/services/playground-repairs/","Repairs and removal"),("/services/expert-witness/","Litigation support"),("/commercial/","Commercial and contractors")])}
{col("Assembly", [("/services/playset-assembly/","Playsets and swing sets"),("/services/gazebo-assembly/","Gazebos and pergolas"),("/services/shed-assembly/","Sheds"),("/services/basketball-goal-installation/","Basketball goals"),("/services/trampoline-assembly/","Trampolines"),("/services/fitness-equipment-assembly/","Fitness equipment"),("/services/furniture-assembly/","Furniture")])}
{col("Equipment guides", [("/basketball-goals/","Basketball goal guide"),("/basketball-goals/foundation-requirements/","Goal footing specs"),("/trampolines/","Trampoline guide"),("/trampolines/space-and-clearance/","Trampoline space guide")]) + chr(10) if content_equipment.ENABLED else ""}{col("Company", [("/about/","About"),("/credentials/","Credentials"),("/projects/","Project gallery"),("/service-areas/","Service areas"),("/resources/","Resources"),("/partners/","Partnerships"),("/contact/","Contact"),("/instant-quote/","Request a quote")])}
</div><div class="foot-bottom"><span>© 2026 {NAME}. Independent installer: not affiliated with any retailer or manufacturer named on this site unless stated.</span><span><a href="/privacy/">Privacy and accessibility</a> · <a href="/sitemap.xml">Sitemap</a></span></div></div></footer>
<div class="mobile-cta"><a class="btn btn-navy" href="tel:{TEL}">{icon("phone")}Call</a><a class="btn" href="/instant-quote/">Get a quote</a></div>"""

def phero(p):
    crumbs = p.get("crumbs") or []
    cr = ('<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(
        (f'<li><a href="{h}">{esc(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{esc(n)}</li>') for i, (h, n) in enumerate(crumbs)) + "</ol></nav>") if crumbs else ""
    cta = p.get("hero_cta")
    btns = ""
    if cta: btns = f'<div class="btn-row">{btn(cta[0], cta[1])}{btn("tel:"+TEL, "Call "+TELD, "btn-ghost on-dark", "phone")}</div>'
    lead = f'<p class="lead">{p["lead"]}</p>' if p.get("lead") else ""
    return f'<section class="phero blueprint"><div class="hero-glow" style="opacity:.6"></div><div class="wrap"><div>{cr}<h1>{p["h1"]}</h1>{lead}{btns}</div><div class="phero-art">{page_art(p.get("art","build"))}</div></div></section>'

def page(p):
    path = p["path"]; canon = SITE + (path if path != "/404.html" else "/")
    schemas = [org_schema()] if path == "/" else [{"@context": "https://schema.org", "@type": "WebPage", "name": p["title"], "url": canon, "isPartOf": {"@type": "WebSite", "name": BRAND, "url": SITE + "/"}, "about": {"@id": SITE + "/#business"}}]
    if path == "/": schemas.append({"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": SITE + "/", "publisher": {"@id": SITE + "/#business"}})
    if p.get("crumbs"): schemas.append(breadcrumb_schema(p["crumbs"]))
    schemas += p.get("schema", [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, separators=(",", ":"))}</script>' for s in schemas)
    ga = ""
    if CFG.get("ga4_id"):
        g = CFG["ga4_id"]
        ga = f'<script async src="https://www.googletagmanager.com/gtag/js?id={g}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{g}");</script>'
    robots = '<meta name="robots" content="noindex">' if p.get("noindex") else '<meta name="robots" content="index,follow,max-image-preview:large">'
    main = p["body"] if p.get("home") else phero(p) + p["body"]
    extra_head = (p.get("head") or "").replace("{VER}", VER); extra_js = (p.get("scripts") or "").replace("{VER}", VER)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p["title"])}</title><meta name="description" content="{esc(p["desc"])}">{robots}<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}"><meta property="og:title" content="{esc(p["title"])}"><meta property="og:description" content="{esc(p["desc"])}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/assets/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0b1b46">
<link rel="icon" href="/assets/favicon-32.png" sizes="32x32"><link rel="icon" href="/assets/favicon.png" sizes="192x192"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css?v={VER}">
<script>document.documentElement.classList.add("js")</script>{extra_head}{ga}{ld}</head>
<body>{header(path)}<main id="main">{main}</main>{footer()}<script src="/assets/site.js?v={VER}" defer></script>{extra_js}</body></html>"""

REDIRECTS = {
 "/installations/": "/services/playground-installation/", "/installations/residential/": "/services/playset-assembly/",
 "/installations/outdoor/": "/services/playground-installation/", "/installations/indoor/": "/services/playground-installation/",
 "/service-area/": "/service-areas/", "/services/municipal-contracts/": "/commercial/", "/services/repairs-surfacing/": "/services/playground-repairs/",
 "/services/playground-equipment-installation/": "/services/playground-installation/", "/services/playground-maintenance/": "/services/playground-repairs/",
 "/services/playground-removal/": "/services/playground-repairs/", "/services/playground-safety-audits/": "/services/playground-inspections/",
 "/services/poured-in-place-rubber/": "/services/playground-surfacing/", "/services/rubber-mulch-installation/": "/services/playground-surfacing/",
 "/services/engineered-wood-fiber/": "/services/playground-surfacing/", "/services/artificial-turf/": "/services/playground-surfacing/",
 "/services/astm-compliance/": "/services/playground-inspections/", "/services/cpsc-compliance/": "/services/playground-inspections/",
 "/services/jet-rigging/": "/services/", "/services/park-renovations/": "/services/playground-repairs/", "/services/shade-structures/": "/commercial/",
 "/areas/": "/service-areas/", "/areas/texas/": "/service-areas/", "/areas/louisiana/": "/service-areas/southwest-louisiana/",
 "/areas/arizona/": "/service-areas/", "/areas/arkansas/": "/service-areas/", "/areas/california/": "/service-areas/", "/areas/colorado/": "/service-areas/",
 "/areas/florida/": "/service-areas/", "/areas/georgia/": "/service-areas/", "/areas/oklahoma/": "/service-areas/",
 "/industries/daycares/": "/services/playground-inspections/", "/industries/hoas/": "/services/playground-installation/",
 "/industries/municipal-parks/": "/commercial/", "/industries/school-playgrounds/": "/commercial/",
 "/accessibility-statement/": "/privacy/", "/privacy-policy/": "/privacy/", "/terms-of-use/": "/privacy/", "/sitemap/": "/service-areas/",
 "/quote/": "/instant-quote/", "/get-a-quote/": "/instant-quote/", "/locations/": "/service-areas/",
}

def redirect_html(to):
    u = SITE + to
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{u}">'
            f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}"></head><body><p>This page moved to <a href="{to}">{u}</a>.</p></body></html>')

def write(path, text):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"): fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(text)

def main():
    pages = ([content_main.home(), content_main.services_hub(), content_main.commercial(), content_main.capabilities(), content_main.partners(), content_main.retailer()]
             + content_services.PAGES + content_areas.AREA_PAGES
             + [content_more.resources_hub()] + content_more.ARTICLES
             + [content_more.standards_faq(), content_more.about(), content_more.credentials(), content_more.projects(), content_more.contact(), content_more.quote(), content_more.privacy(), content_more.notfound()]
             + content_equipment.build())
    if content_equipment.ENABLED:  # point the two existing service pages at the new guides (URLs unchanged)
        for p in pages:
            if p["path"] in ("/services/basketball-goal-installation/", "/services/trampoline-assembly/"):
                hoop = "basketball" in p["path"]
                links = ([("/basketball-goals/", "Search basketball goals by brand and model"), ("/basketball-goals/foundation-requirements/", "Footing requirements by manufacturer"), ("/basketball-goals/installation-cost-houston/", "Installation cost in Houston")] if hoop else
                         [("/trampolines/", "Search trampolines by brand and size"), ("/trampolines/space-and-clearance/", "How much space a trampoline needs"), ("/trampolines/assembly-cost-houston/", "Assembly cost in Houston")])
                p["body"] = p["body"].replace('<section class="sec cream">', section(tiles([(h, "book", t, "Guide") for h, t in links]), head=("Guides", "Before you buy or book")) + '<section class="sec cream">', 1)
    # clean previous build output (keep source, git and media)
    keep = {".git", ".gitattributes", "_src", "CNAME", "assets", ".nojekyll", "README.md"}
    for n in os.listdir(OUT):
        if n in keep: continue
        fp = os.path.join(OUT, n)
        shutil.rmtree(fp) if os.path.isdir(fp) else os.remove(fp)
    os.makedirs(os.path.join(OUT, "assets", "fonts"), exist_ok=True)
    for f in ("site.css", "site.js") + (("equipment.css", "equip-search.js") if content_equipment.ENABLED else ()): shutil.copy(os.path.join(HERE, "static", f), os.path.join(OUT, "assets", f))
    for f in os.listdir(os.path.join(HERE, "static", "fonts")): shutil.copy(os.path.join(HERE, "static", "fonts", f), os.path.join(OUT, "assets", "fonts", f))
    paths = set()
    for p in pages:
        assert p["path"] not in paths, p["path"]; paths.add(p["path"])
        write(p["path"], page(p))
    for old, new in REDIRECTS.items():
        assert old not in paths, old
        assert new in paths, new
        write(old, redirect_html(new))
    for ap, text in content_equipment.ASSETS.items():
        fp = os.path.join(OUT, ap.lstrip("/")); os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, "w", encoding="utf-8").write(text)
    open(os.path.join(OUT, "CNAME"), "w").write(SITE.replace("https://", "") + "\n")
    # sitemap
    urls = [p["path"] for p in pages if not p.get("noindex")]
    pri = lambda u: "1.0" if u == "/" else ("0.9" if u.count("/") <= 3 and (u.startswith("/services/") or u in ("/commercial/", "/service-areas/")) else "0.7")
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{u}</loc><lastmod>2026-12-11</lastmod><priority>{pri(u)}</priority></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    bots = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "Claude-SearchBot", "Claude-User", "ClaudeBot", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
    rb = f"# robots.txt for {SITE}\n# Search engines and AI search/assistant crawlers are welcome.\n\nUser-agent: *\nAllow: /\nDisallow: /_src/\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {SITE}/sitemap.xml\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(rb)
    # llms.txt
    ll = [f"# {NAME}", "", f"> Playground installation and safety company in Tomball, Texas, serving Greater Houston, Southeast Texas (Beaumont, Port Arthur, Orange, Lumberton) and Southwest Louisiana (Lake Charles, Sulphur, Moss Bluff, DeRidder, Jennings). Owner Brennan Brooks is a Certified Playground Safety Inspector (CPSI) listed on the NRPA national CPSI registry. Services: commercial and residential playground installation, CPSI playground safety inspections and audits, ASTM F1292 surfacing impact testing (HIC and g-max, ASTM F3313 field method), playground surfacing, repairs and removal, ADA play-area reviews, playground litigation support, and independent assembly and installation of playsets, gazebos, pergolas, sheds, basketball goals, trampolines, fitness equipment and furniture bought from any retailer. BBB Accredited. Independent installer: not affiliated with any retailer or manufacturer.", "",
          f"Contact: {TELD} · {EMAIL} · {ADDR} · {CFG['hours_text']}", "", "## Pages"]
    for p in pages:
        if p.get("noindex"): continue
        ll.append(f"- [{p.get('h1') or p['title']}]({SITE}{p['path']}): {p['desc']}")
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(ll) + "\n")
    print(f"Built {len(pages)} pages and {len(REDIRECTS)} redirects into {OUT}")

if __name__ == "__main__":
    main()
