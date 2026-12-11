"""Basketball goal and trampoline equipment hubs, brand hubs, model pages and reference guides.

Everything here is built from data/equipment.json (the canonical entity registry; see docs/EQUIPMENT.md).
Feature flags in config.json:
  equipment_verticals : false -> none of these pages are built (the live site is unchanged)
  equipment_pricing   : "hidden" | "draft" | "approved"
     hidden   -> no install prices shown anywhere, no Offer markup
     draft    -> prices shown with a DRAFT badge for the owner's review, no Offer markup, pages noindex
     approved -> prices shown as normal, Offer markup on the installation Service
"""
import json, os, re, csv, io
from lib import *
from icons import icon
import art as _art

HERE = os.path.dirname(os.path.abspath(__file__))
REG = json.load(open(os.path.join(HERE, "data", "equipment.json")))
ENABLED = bool(CFG.get("equipment_verticals"))
PMODE = CFG.get("equipment_pricing", "hidden")
SMODE = CFG.get("equipment_sales", "off") if PMODE != "hidden" else "off"   # off | draft | live : buy pages and checkout buttons
DATE = REG["generated"]
SRC = REG["sources"]
BRANDS = {b["id"]: b for b in REG["brands"]}
FOUND = {f["id"]: f for f in REG["foundations"]}
CATS = {
 "basketball": dict(path="/basketball-goals/", name="Basketball goals", one="basketball goal", svc="/services/basketball-goal-installation/", q="hoop", icon="hoop"),
 "trampoline": dict(path="/trampolines/", name="Trampolines", one="trampoline", svc="/services/trampoline-assembly/", q="trampoline", icon="tramp"),
}
PAGES = []
ASSETS = {}      # extra files to write: path -> text

# ---------------------------------------------------------------- places (from the site's existing service-area data)
PRIORITY = ["Tomball", "Cypress", "Spring", "Magnolia", "The Woodlands", "Conroe", "Katy", "Houston", "Montgomery", "Hockley", "Waller", "Jersey Village", "Humble", "Kingwood"]
ZONE1 = {"Tomball", "Cypress", "Spring", "Magnolia", "The Woodlands", "Conroe", "Montgomery", "Hockley", "Waller"}
def _zips():
    z = {}
    for county, places in _art.ZIPS.items():
        for name, codes in places.items():
            for nm in name.split(" / "): z.setdefault(nm.strip(), []).extend(codes.split())
    z.setdefault("Hockley", []).append("77447"); z.setdefault("Kingwood", []).extend(["77339", "77345"])
    return z
ZIPMAP = _zips()
COUNTY = {"Tomball": "Harris", "Cypress": "Harris (unincorporated)", "Spring": "Harris (unincorporated)", "Magnolia": "Montgomery", "The Woodlands": "Montgomery and Harris",
          "Conroe": "Montgomery", "Katy": "Harris, Fort Bend and Waller", "Houston": "Harris", "Montgomery": "Montgomery", "Hockley": "Harris and Waller",
          "Waller": "Waller", "Jersey Village": "Harris", "Humble": "Harris", "Kingwood": "Harris (City of Houston)"}
def place_rows():
    rows = []
    for n in PRIORITY:
        cov = "Regular service area, closest to our Tomball base" if n in ZONE1 or n == "Tomball" else ("Regular service area" if n != "Jersey Village" else "Houston area: confirm by ZIP code")
        note = "Texas 811 locate at least two business days before digging (any in-ground goal)."
        if n == "The Woodlands": note = "Township Residential Standards need written approval for play structures (section 1.5) and have a section on basketball goals and trampolines (2.9). Check before you buy."
        rows.append(dict(name=n, county=COUNTY.get(n, ""), zips=sorted(set(ZIPMAP.get(n, [])))[:8], coverage=cov, note=note))
    return rows
PLACES = place_rows()

# ---------------------------------------------------------------- prices
def price_for(m):
    """Installation price for a model. Returns (price, basis) or (None, reason). Owner's $565 is the anchor; the rest are proposals."""
    if m["category"] == "basketball":
        mt = m.get("mount", ""); bb = m.get("backboard_in")
        if "portable" in mt: return (349, "proposed") if (bb and bb >= 60) or re.search(r"tempest|triumph|beast", m["name"], re.I) else (289, "proposed")
        if any(k in mt for k in ("bolt", "poolside", "wall")): return None, "quoted after a site check"
        if bb is None or 44 <= bb <= 50: return 565, "owner"
        if bb <= 60: return 695, "proposed"
        return 795, "proposed"
    if m.get("type", "") and "springless" in m["type"]: return 349, "proposed"
    s, sh = m.get("size_ft"), m.get("shape")
    if isinstance(s, str): s = int(re.match(r"\d+", s).group()) if re.match(r"\d+", s) else None
    if sh == "mini": return 189, "proposed"
    if sh in ("rectangular", "oval") or (s and s >= 16): return 369, "proposed"
    if s and s <= 12: return 249, "proposed"
    return 299, "proposed"

def show_prices(): return PMODE in ("draft", "approved")
def price_html(m):
    p, basis = price_for(m)
    if not show_prices() or p is None: return '<span class="muted">Price after a model check</span>'
    tag = ' <span class="badge-draft">Draft</span>' if PMODE == "draft" else ""
    return f'<b>${p}</b> installed{tag}'
PRICE_LABEL = {"hidden": "", "draft": "Draft install price", "approved": "Installation"}[PMODE]

# ---------------------------------------------------------------- helpers
def brand_url(bid):
    b = BRANDS[bid]; return f'{CATS[b["category"]]["path"]}{bid}/'
def brand_hub_ok(bid):
    """A brand gets its own page only when we hold the maker's own installation facts (footing or clearance) and at least one model."""
    b = BRANDS[bid]
    return bool(b["foundation"] or b["clearance"]) and b["model_count"] >= 1
def spec_count(m):
    keys = ["backboard", "pole", "frame", "springs", "max_user_lb", "enclosure", "anchor_kit", "warranty", "standards", "footprint_ft", "shape", "mount"]
    n = sum(1 for k in keys if m.get(k))
    if m.get("foundation"): n += sum(1 for k in ("hole_diameter_in", "hole_depth_in", "concrete", "cure", "people") if FOUND[m["foundation"]].get(k))
    return n
def model_page_ok(m): return m["confidence"] == "high" and spec_count(m) >= 5 and bool(m.get("sources"))
def model_url(m): return f'{brand_url(m["brand"])}{re.sub("^(bb|tr)-" + re.escape(m["brand"]) + "-", "", m["id"])}/'
def cite(ids): return '<span class="src">Sources: ' + "; ".join(f'<a href="{esc(SRC[i]["url"])}" rel="nofollow noopener">{esc(SRC[i]["title"])}</a>' if SRC[i]["url"] else esc(SRC[i]["title"]) for i in ids) + f'. Checked {DATE}.</span>'
def table(head, rows):
    return '<div class="table-wrap"><table><thead><tr>' + "".join(f"<th scope=\"col\">{h}</th>" for h in head) + "</tr></thead><tbody>" + "".join(
        "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>"
def summary(m):
    if m["category"] == "basketball":
        bits = [f'{m["backboard_in"]} in backboard' if m.get("backboard_in") else None, m.get("backboard_material"), m.get("mount")]
    else:
        bits = [f'{m["size_ft"]} ft' if isinstance(m.get("size_ft"), int) else (m.get("size_ft") if m.get("size_ft") else None), m.get("shape"), m.get("type")]
    return ", ".join(b for b in bits if b) or "Specs not yet verified"
def concepts(m):
    c = []
    mt = (m.get("mount") or "").lower(); nm = m["name"].lower()
    if m["category"] == "basketball":
        verified_mt = "not verified" not in mt
        if "in-ground" in mt or "direct burial" in mt or "anchor" in mt: c.append("c_inground")
        if (verified_mt and "direct burial" in mt) or (m.get("foundation") and "direct" in FOUND[m["foundation"]]["method"]): c.append("c_directburial")
        if (verified_mt and "anchor" in mt) or (m.get("foundation") and "anchor" in FOUND[m["foundation"]]["method"]): c.append("c_anchor")
        if "bolt" in mt: c += ["c_boltdown", "c_anchor"]
        if "portable" in mt: c.append("c_portable")
        if "poolside" in mt: c.append("c_poolside")
        if "wall" in mt: c.append("c_wallmount")
        mat = (m.get("backboard_material") or "") + " " + (m.get("backboard") or "")
        if "glass" in mat: c.append("c_glass")
        if "acrylic" in mat: c.append("c_acrylic")
        if "polycarbonate" in mat: c.append("c_poly")
    else:
        sh = m.get("shape") or ""
        c += {"rectangular": ["c_rect"], "round": ["c_round"], "oval": ["c_oval"], "square": ["c_square"], "mini": ["c_mini"]}.get(sh, [])
        if "springless" in (m.get("type") or ""): c.append("c_springless")
        if "enclosure" in nm or m.get("enclosure"): c.append("c_enclosure")
    return sorted(set(c))

# ---------------------------------------------------------------- search index (public, verified or clearly labeled fields only)
def build_index():
    docs = []
    for m in REG["models"]:
        b = BRANDS[m["brand"]]; p, basis = price_for(m)
        f = {"name": m["name"], "brand": b["name"] + " " + " ".join(b["aliases"]), "aliases": " ".join(m.get("aliases") or []), "family": m.get("family") or "",
             "specs": " ".join(x for x in [f'{m["backboard_in"]}in' if m.get("backboard_in") else "", f'{m["size_ft"]}ft' if isinstance(m.get("size_ft"), int) else "",
                                          m.get("mount") or "", m.get("backboard_material") or "", m.get("shape") or "", m.get("type") or ""] if x)}
        keys = [re.sub(r"[^a-z0-9]", "", k.lower()) for k in ([m["name"]] + (m.get("aliases") or [])) if k]
        sz = m.get("size_ft") if isinstance(m.get("size_ft"), int) else None
        space = None
        if m.get("footprint_ft"):
            cl = 6 if m["brand"] == "acon" else 5
            space = [round(m["footprint_ft"][0] + 2 * cl, 1), round(m["footprint_ft"][1] + 2 * cl, 1)]
        docs.append(dict(id=m["id"], cat=m["category"], brand=m["brand"], brandName=b["name"], name=m["name"], f=f, keys=keys, concepts=concepts(m),
                         bb=m.get("backboard_in"), size=sz, mount=m.get("mount"), space=space, verified=m["confidence"] == "high",
                         price=(p if show_prices() else None), summary=summary(m), url=(model_url(m) if model_page_ok(m) else None)))
    places = [dict(name=p["name"], zips=p["zips"], coverage=p["coverage"]) for p in PLACES]
    return dict(generated=DATE, priceLabel=PRICE_LABEL, weights={"name": 2, "brand": 3, "aliases": 2, "family": 1.5, "specs": 1.5},
                brandTokens=sorted({t for b in REG["brands"] for t in re.findall(r"[a-z0-9]+", (b["name"] + " " + " ".join(b["aliases"])).lower()) if len(t) > 2}),
                places=places, docs=docs)

def search_box(cat=None, brand=None, examples=()):
    data = f' data-cat="{cat}"' if cat else ""
    data += f' data-brand="{brand}"' if brand else ""
    scope = BRANDS[brand]["name"] if brand else CATS[cat]["name"].lower() if cat else "equipment"
    ex = "".join(f'<button type="button" data-q="{esc(e)}">{esc(e)}</button>' for e in examples)
    return (f'<div class="eq-search" data-eq-search data-index="/assets/equipment-index.json"{data} role="search">'
            f'<form><label class="sr" for="eqs-{brand or cat}">Search {esc(scope)} by brand, model, size or feature</label>'
            f'<input type="search" id="eqs-{brand or cat}" placeholder="Search {esc(scope)}: brand, model, 54 in, 14 ft, glass, direct burial" autocomplete="off">'
            f'<button class="btn btn-navy" type="submit">Search{icon("arrow")}</button></form>'
            + (f'<div class="eq-try" aria-label="Example searches">{ex}</div>' if ex else "")
            + '<p class="eq-status" aria-live="polite"></p><ul class="eq-results"></ul><button type="button" class="btn btn-ghost eq-more" hidden>Show more</button>'
            + '<noscript><p class="small">Search needs JavaScript. Every brand below has its own page, and you can always <a href="/instant-quote/">send us your model</a>.</p></noscript></div>')

def model_cards(models, limit=12):
    out = []
    for m in models[:limit]:
        b = BRANDS[m["brand"]]
        specs = []
        if m.get("backboard_in"): specs.append(("Backboard", f'{m["backboard_in"]} in' + (f', {m["backboard_material"]}' if m.get("backboard_material") else "")))
        if m.get("mount"): specs.append(("Mount", m["mount"]))
        if m.get("size_ft"): specs.append(("Size", f'{m["size_ft"]} ft' if isinstance(m["size_ft"], int) else m["size_ft"]))
        if m.get("shape"): specs.append(("Shape", m["shape"]))
        if m.get("foundation"): f = FOUND[m["foundation"]]; specs.append(("Footing", f'{f["hole_diameter_in"]} in x {f["hole_depth_in"]} in deep'))
        specs.append(("Data", m["data_basis"]))
        dl = "".join(f"<dt>{esc(k)}</dt><dd>{esc(str(v))}</dd>" for k, v in specs)
        title = f'<a href="{model_url(m)}">{esc(m["name"])}</a>' if model_page_ok(m) else esc(m["name"])
        q = f'/instant-quote/?service={CATS[m["category"]]["q"]}&amp;brand={esc(b["name"])}&amp;model={esc(m["name"])}'
        out.append(f'<li><span class="eq-brand">{esc(b["name"])}</span><b>{title}</b><span class="eq-meta">{price_html(m)}</span>'
                   f'<details><summary>Details</summary><dl>{dl}</dl></details><a class="textlink small" href="{q}">Quote this model{icon("arrow")}</a></li>')
    return '<ul class="eq-grid">' + "".join(out) + "</ul>"

def eq_page(path, title, desc, h1, lead, body, crumbs, schema=(), art="build", cta=None, faqs=None):
    noindex = PMODE == "draft"
    b = body + (section(faq_html(faqs), "cream", head=("Questions", "Common questions")) if faqs else "")
    sch = list(schema) + ([faq_schema(faqs)] if faqs else [])
    PAGES.append(dict(path=path, title=title, desc=desc, h1=h1, lead=lead, art=art, crumbs=crumbs, body=b, schema=sch, group="equip",
                      hero_cta=cta or ("/instant-quote/", "Get a quote"), noindex=noindex,
                      head='<link rel="stylesheet" href="/assets/equipment.css?v={VER}">', scripts='<script src="/assets/equip-search.js?v={VER}" defer></script>'))

def brand_ref(bid):
    b = BRANDS[bid]; r = {"@type": "Brand", "@id": SITE + f"/#brand-{bid}", "name": b["name"]}
    if b.get("website"): r["sameAs"] = b["website"]
    return r

def service_node(cat):
    c = CATS[cat]
    s = {"@context": "https://schema.org", "@type": "Service", "@id": SITE + c["svc"] + "#service", "name": f'{c["name"][:-1]} installation', "serviceType": f'{c["one"].title()} installation',
         "provider": {"@id": SITE + "/#business"}, "url": SITE + c["svc"],
         "areaServed": [{"@type": "City", "name": f'{p["name"]}, TX'} for p in PLACES if p["name"] != "Jersey Village"] + [{"@type": "City", "name": "Jersey Village, TX"}]}
    if PMODE == "approved" and cat == "basketball":
        op = REG["owner_price"]
        s["offers"] = {"@type": "Offer", "price": str(op["price"]), "priceCurrency": "USD", "description": op["service"] + ". Includes " + ", ".join(op["includes"]) + ".",
                       "itemOffered": {"@type": "Service", "name": op["service"]}}
    return s

def places_section(cat):
    rows = [[f'<b>{esc(p["name"])}</b>', esc(p["county"]), esc(" ".join(p["zips"])) or "Ask", esc(p["coverage"]), esc(p["note"])] for p in PLACES]
    return section(table(["Community", "County", "ZIP codes", "Coverage", "Local note"], rows)
                   + f'<p class="small">Not listed? We also work across Greater Houston, Southeast Texas and Southwest Louisiana on scheduled trips. <a href="/service-areas/">Check your ZIP on the service map</a>. HOA rules vary by neighborhood; ask your HOA before you buy.</p>'
                   + cite(["S-TX811", "S-WDL-STD", "S-SITE"]), head=("Service area", f'Where we install {CATS[cat]["name"].lower()}', "Our base is in Tomball. These are the communities we serve most often."))

# ---------------------------------------------------------------- basketball pages
def foundation_rows():
    rows = []
    for f in REG["foundations"]:
        rows.append([f'<b>{esc(f["name"])}</b>', esc(f["method"]), esc(f["hole_diameter_in"] or "Not stated"), esc(f["hole_depth_in"] or "Check local code (manual)"),
                     esc(f["concrete"] or "Not stated"), esc(f["cure"] or "Not stated"), esc(f["people"] or "Not stated")])
    return rows

def foundations_csv():
    out = io.StringIO(); w = csv.writer(out)
    w.writerow(["id", "brand", "system", "method", "hole_diameter_in", "hole_depth_in", "bell", "concrete", "cure_time", "people", "notes", "anchor_kit_price_usd", "sources", "checked"])
    for f in REG["foundations"]:
        w.writerow([f["id"], BRANDS[f["brand"]]["name"], f["name"], f["method"], f["hole_diameter_in"] or "", f["hole_depth_in"] or "", f["bell"] or "", f["concrete"] or "",
                    f["cure"] or "", f["people"] or "", f["extra"] or "", f["kit_price"] or "", " | ".join(SRC[s]["url"] or SRC[s]["title"] for s in f["sources"]), DATE])
    return out.getvalue()

def basketball():
    models = [m for m in REG["models"] if m["category"] == "basketball"]
    brands = [b for b in REG["brands"] if b["category"] == "basketball"]
    hubs = [b for b in brands if brand_hub_ok(b["id"])]
    base = CATS["basketball"]["path"]
    crumbs = [("/", "Home"), (base, "Basketball goals")]
    # hub
    tiles_ = tiles([(brand_url(b["id"]), "hoop", b["name"], f'{b["model_count"]} models in our records' + (" · footing specs" if b["foundation"] else "")) for b in hubs])
    others = ", ".join(b["name"] for b in brands if b not in hubs)
    op = REG["owner_price"]
    price_line = (f'<p><b>In-ground goals with a 44 to 50 in backboard: ${op["price"]} installed</b>' + (' <span class="badge-draft">Draft</span>' if PMODE == "draft" else "") +
                  f'. That covers {", ".join(op["includes"])}, under standard conditions. Bigger goals, bolt-down and poolside systems are priced after we check the model.</p>') if show_prices() else \
                 '<p>Send us the model and we\'ll give you a fixed price that covers the footing, concrete, assembly and the return visit after the concrete cures.</p>'
    body = section(search_box("basketball", examples=["54 in glass in-ground", "direct burial", "Goalrilla", "portable under $300", "similar to Goalsetter Contender", "compare Goalrilla Goaliath Silverback"]),
                   head=("Find your goal", "Search basketball goals by brand, model or feature", "Exact model matches come first. Sizes like 54\", 54-inch and 54in all work."))
    body += section(f'<div class="prose">{price_line}{steps([("Identify the goal.", "Search above, or send a photo of the box label."), ("Check the footing.", "We follow the manufacturer's hole size, depth, concrete and cure time. See the table in our foundation guide."), ("Day 1: dig and pour.", "We request the Texas 811 locate first, then dig, set the anchor and pour."), ("Day 2 or later: assemble.", "After the manufacturer's cure time, we raise the pole, mount the backboard and rim, and level it.")])}</div>',
                    "cream", head=("How it works", "In-ground goal installation in two visits"))
    body += section(tiles_ + f'<p class="small" style="margin-top:14px">We also install {esc(others)} and any other brand. We are an independent installer, not a dealer for any of these brands.</p>',
                    head=("Brands", "Basketball goal brands we install", "Each brand page lists representative models, footing requirements from the maker, and a search scoped to that brand."))
    fr = foundation_rows()
    body += section(f'<div class="prose"><p>Footing requirements differ a lot between makers: from a 12 in x 36 in hole set in a day to a 16 in x 48 in hole that needs 72 hours before the pole goes on.</p>' +
                    table(["System", "Method", "Hole diameter (in)", "Hole depth (in)", "Concrete", "Cure before assembly", "People"], fr[:4]) +
                    f'{tlink(base + "foundation-requirements/", "See all 8 systems and download the data")}</div>', head=("Reference", "Basketball goal footing requirements by manufacturer"))
    body += section('<div class="prose">' + table(["Backboard", "What it's like", "Usually on"], [
        ["Tempered glass", "Truest rebound, heaviest, needs the most help to lift", "Premium in-ground goals"],
        ["Acrylic", "Lighter, less rebound than glass", "Mid-range in-ground and portable"],
        ["Polycarbonate", "Lightest and toughest against impact, least rebound", "Entry-level portable and in-ground"]]) +
        '<p class="small">General comparison by material type. For a specific model, the maker\'s spec sheet decides.</p></div>', "cream", head=("Compare", "Glass, acrylic or polycarbonate?"))
    body += places_section("basketball")
    faqs = [("How much does in-ground basketball goal installation cost in the Houston area?", (f'Our standard in-ground installation for a 44 to 50 in goal is ${op["price"]}, including the footing and concrete. ' if show_prices() else "") + 'See our <a href="/basketball-goals/installation-cost-houston/">Houston cost guide</a> for market ranges, what drives the price, and sources.'),
            ("How long before I can play?", "Most makers require the concrete to cure before the pole goes on: 72 hours for Goalrilla, Goaliath, Lifetime and Spalding, 48 hours for Goalsetter and Bison, 24 hours for First Team Vector. That's why most installs take two visits."),
            ("Can you install a goal I already bought?", "Yes. Any brand, from any store. Search for it above or send us the model."),
            ("Do you sell basketball goals?", "Not right now. We install equipment you buy from any retailer or dealer.")]
    sch = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Basketball goals: brands, footing specs and installation", "url": SITE + base, "about": {"@id": SITE + "/#business"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + brand_url(b["id"]), "name": b["name"]} for i, b in enumerate(hubs)]}},
           service_node("basketball")]
    eq_page(base, "Basketball Goal Installation & Brand Guide | Tomball, Cypress, Spring, Katy",
            "Search basketball goals by brand, model and size, compare footing requirements by manufacturer, and get in-ground goal installation in Tomball and Greater Houston.",
            "Basketball goals: find yours, see what it needs, get it installed", "Search by brand, model or size, check the maker's footing requirements, and see what installation costs in the Tomball and Houston area.",
            body, crumbs, sch, art="hoop", cta=("/instant-quote/?service=hoop", "Get a goal quote"), faqs=faqs)
    # brand hubs
    for b in hubs: brand_page(b, [m for m in models if m["brand"] == b["id"]])
    # model pages
    for m in models:
        if model_page_ok(m): model_page(m)
    foundation_guide(); bb_cost_guide()
    ASSETS["/data/basketball-goal-foundations.csv"] = foundations_csv()

def brand_page(b, ms):
    cat = b["category"]; c = CATS[cat]; path = brand_url(b["id"])
    crumbs = [("/", "Home"), (c["path"], c["name"]), (path, b["name"])]
    def _sz(m):
        v = m.get("backboard_in") or m.get("size_ft")
        return v if isinstance(v, int) else 0
    ms = sorted(ms, key=lambda m: (m["confidence"] != "high", -_sz(m), m["name"]))
    facts = []
    if b.get("manufacturer"): facts.append(f'<li>Made by {esc(b["manufacturer"])}.</li>')
    if b.get("segment"): facts.append(f'<li>Market segment: {esc(b["segment"])}.</li>')
    if b.get("note"): facts.append(f'<li>{esc(b["note"])}</li>')
    for t in b["assembly_time"]: facts.append(f'<li>Assembly time: {esc(t)}.</li>')
    body = f'<section class="sec"><div class="wrap cols"><div class="prose"><h2>{esc(b["name"])} at a glance</h2><ul>{"".join(facts)}</ul>'
    for fid in b["foundation"]:
        f = FOUND[fid]
        body += (f'<h2>Footing: {esc(f["name"])}</h2>' + table(["Item", "Manufacturer requirement"], [[k, esc(v)] for k, v in [("Method", f["method"]), ("Hole diameter", (f["hole_diameter_in"] or "Not stated") + (" in" if f["hole_diameter_in"] else "")),
              ("Hole depth", (f["hole_depth_in"] + " in") if f["hole_depth_in"] else "Check local code (per manual)"), ("Bottom", f["bell"] or "Not stated"), ("Concrete", f["concrete"] or "Not stated"), ("Cure before assembly", f["cure"] or "Not stated"),
              ("People", f["people"] or "Not stated"), ("Notes", f["extra"] or "")] if v]) + cite(f["sources"]))
    for cid in b["clearance"]:
        cl = next(x for x in REG["clearance"] if x["id"] == cid)
        body += f'<h2>Space and clearance</h2><p>Side clearance: {esc(cl["side"])}. Overhead: {esc(cl["overhead"])} clear.</p><p>{esc(cl["notes"])}</p>' + cite(cl["sources"])
    body += f'<p class="small">We\'re an independent installer, not a {esc(b["name"])} dealer. Specs come from the maker\'s published documents; where a page says "not stated", the maker didn\'t publish it in the documents we checked.</p></div>'
    body += aside_box(f'/instant-quote/?service={c["q"]}&brand={b["name"]}', "Quote my " + b["name"], [(c["path"], f'All {c["name"].lower()}'), (c["svc"], f'{c["one"].capitalize()} installation')]) + "</div></section>"
    body += section(search_box(cat, b["id"], examples=[]) + '<h3 style="margin-top:24px">Representative models</h3>' + model_cards(ms, 12) +
                    (f'<p class="small">{len(ms)} {esc(b["name"])} models are in our records. Search above to see them all.</p>' if len(ms) > 12 else ""),
                    "cream", head=("Models", f'Find your {b["name"]} model', "Search is limited to this brand."))
    sch = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f'{b["name"]} {c["name"].lower()}: models, specs and installation', "url": SITE + path,
            "about": {"@context": "https://schema.org", **brand_ref(b["id"])},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(ms), "itemListElement": [dict({"@type": "ListItem", "position": i + 1, "name": m["name"]}, **({"url": SITE + model_url(m)} if model_page_ok(m) else {})) for i, m in enumerate(ms[:12])]}}]
    eq_page(path, f'{b["name"]} {c["name"]}: Models, Specs & Installation | Tomball & Houston',
            f'{b["name"]} {c["one"]} models, the maker\'s installation requirements and installation in Tomball and Greater Houston by an independent installer.',
            f'{b["name"]} {c["name"].lower()}', f'Models, the maker\'s requirements and installation for {b["name"]} {c["name"].lower()}, from an independent installer in Tomball.',
            body, crumbs, sch, art=c["icon"], cta=(f'/instant-quote/?service={c["q"]}&brand={b["name"]}', f'Quote my {b["name"]}'))

def model_page(m):
    b = BRANDS[m["brand"]]; c = CATS[m["category"]]; path = model_url(m)
    crumbs = [("/", "Home"), (c["path"], c["name"]), (brand_url(b["id"]), b["name"]), (path, m["name"])]
    rows = []
    for k, lab in [("backboard", "Backboard"), ("pole", "Pole"), ("mount", "Mount"), ("size_ft", "Size"), ("shape", "Shape"), ("type", "Type"), ("frame", "Frame"), ("springs", "Springs"),
                   ("max_user_lb", "User weight limit (lb)"), ("enclosure", "Enclosure"), ("anchor_kit", "Wind anchors"), ("standards", "Standards claimed by maker"), ("warranty", "Warranty")]:
        if m.get(k): rows.append([lab, esc(str(m[k]))])
    props = [{"@type": "PropertyValue", "name": r[0], "value": re.sub("<[^>]+>", "", r[1])} for r in rows]
    body = f'<section class="sec"><div class="wrap cols"><div class="prose"><h2>Specifications</h2>' + table(["Spec", "Value"], rows) + cite(m["sources"])
    if m.get("foundation"):
        f = FOUND[m["foundation"]]
        body += f'<h2>Footing the maker requires</h2><p>{esc(f["name"])}: {esc(f["method"])}, hole {esc(f["hole_diameter_in"] or "not stated")} in wide and {esc(f["hole_depth_in"] or "not stated")} in deep, {esc(f["concrete"] or "concrete amount not stated")}, cure {esc(f["cure"] or "not stated")}.</p>' + cite(f["sources"])
    if m["category"] == "trampoline":
        cl = next((x for x in REG["clearance"] if x["brand"] == m["brand"]), None)
        if cl: body += f'<h2>Space it needs</h2><p>{esc(cl["notes"])} Side clearance: {esc(cl["side"])}. Overhead: {esc(cl["overhead"])}.</p>'
    if m.get("price_obs"):
        body += "<h2>Price seen</h2><ul>" + "".join(f'<li>${o["price"]:,.0f} at the maker\'s store, {esc(o["note"])} ({o["date"]}). Prices change; check the seller.</li>' for o in m["price_obs"]) + "</ul>"
    body += f'<h2>Installation</h2><p>{price_html(m)}. We follow {esc(b["name"])}\'s instructions. We\'re an independent installer and don\'t sell this product.</p></div>'
    body += aside_box(f'/instant-quote/?service={c["q"]}&brand={b["name"]}&model={m["name"]}', "Quote this model", [(brand_url(b["id"]), f'More {b["name"]}'), (c["path"], f'All {c["name"].lower()}')]) + "</div></section>"
    prod = {"@context": "https://schema.org", "@type": "Product", "@id": SITE + path + "#product", "name": m["name"], "brand": brand_ref(b["id"]), "category": c["name"][:-1], "additionalProperty": props,
            "subjectOf": {"@type": "WebPage", "url": SITE + path}}
    if m.get("family"): prod["model"] = m["family"]
    eq_page(path, f'{m["name"]}: Specs, Footing & Installation | Bluebonnet PlayGuard', f'{m["name"]} specifications from the maker, the space or footing it needs, and installation in Tomball and Greater Houston.',
            m["name"], f'The maker\'s specifications for the {m["name"]}, what it needs on site, and installation in the Houston area.', body, crumbs, [prod], art=c["icon"],
            cta=(f'/instant-quote/?service={c["q"]}&brand={b["name"]}&model={m["name"]}', "Quote this model"))

def foundation_guide():
    path = "/basketball-goals/foundation-requirements/"
    rows = foundation_rows()
    body = f'''<section class="sec"><div class="wrap cols"><article class="prose">
<p><b>Short answer:</b> in-ground basketball goal footings range from a 12 in wide, 36 in deep hole that cures in 24 hours (First Team Vector) to a 16 in wide, 48 in deep hole with eleven 80-lb bags of concrete and a 72-hour cure (Goalrilla). The maker's instructions for your exact goal decide.</p>
<h2>Footing requirements by manufacturer</h2>{table(["System", "Method", "Hole diameter (in)", "Hole depth (in)", "Concrete", "Cure before assembly", "People"], rows)}
<p><a href="/data/basketball-goal-foundations.csv" download>Download this table (CSV)</a>. Each row lists its sources and the date we checked them.</p>
<h2>Anchor kits are not interchangeable</h2><p>Goalrilla goals use a 9 in anchor kit. Goaliath and Silverback in-ground goals use a 7 in kit, which the seller says is not compatible with Goalrilla. When we reuse an existing footing, we measure the bolt spacing first.</p>{cite(["S-GR-ANCHORS", "S-SB-ANCHOR"])}
<h2>What we see in the field</h2><p>The Home Depot one-person auger is rated for holes up to 8 in wide and 30 in deep, so it can't dig any of the holes above; we dig to the full size and depth the maker calls for. An 80-lb bag of concrete yields about 0.60 cubic feet.</p>{cite(["S-HD-AUGER", "S-QK-80"])}
<p>Field notes from our own installs (actual hole size, concrete used, time on site) will be added here as we complete jobs. We will label them as our records, separate from the makers' requirements.</p>
<h2>Before anyone digs</h2>{checks(["Texas law requires you or your contractor to contact Texas 811 at least two business days before digging, even in your own backyard. It's free.", "Private lines such as sprinklers and yard lighting may not be marked; tell us where they run.", "Keep the pole clear of overhead power lines (Spalding's manual says 20 ft)."])}{cite(["S-TX811", "S-SP-M886717"])}
<p class="small muted" style="margin-top:2em">Compiled by Brennan Brooks, Bluebonnet PlayGuard. Checked {DATE}. Manufacturer requirements change; always follow the instructions that came with your goal.</p></article>
{aside_box("/instant-quote/?service=hoop", "Get a goal quote", [("/basketball-goals/", "All basketball goals"), ("/basketball-goals/installation-cost-houston/", "Houston installation cost guide"), ("/services/basketball-goal-installation/", "Goal installation service")])}</div></section>'''
    ds = {"@context": "https://schema.org", "@type": "Dataset", "name": "Basketball goal footing requirements by manufacturer", "description": "Hole diameter, depth, concrete, cure time and crew size from manufacturers' published installation instructions, with sources.",
          "url": SITE + path, "creator": {"@id": SITE + "/#business"}, "dateModified": DATE, "isAccessibleForFree": True, "license": "https://creativecommons.org/licenses/by/4.0/",
          "distribution": [{"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": SITE + "/data/basketball-goal-foundations.csv"}]}
    eq_page(path, "Basketball Goal Footing Requirements by Manufacturer (Hole Size, Concrete, Cure Time)",
            "Hole diameter, depth, concrete and cure time for Goalrilla, Goaliath, Silverback, Lifetime, Spalding, First Team, Goalsetter and Bison in-ground goals, from the makers' instructions.",
            "Basketball goal footing requirements by manufacturer", "Hole size, depth, concrete and cure time from each maker's own instructions, side by side, with sources.",
            body, [("/", "Home"), ("/basketball-goals/", "Basketball goals"), (path, "Footing requirements")], [article_schema("Basketball goal footing requirements by manufacturer", "Footing requirements from manufacturer instructions.", path, DATE), ds], art="hoop")

def market_table(cat):
    if cat == "basketball":
        return table(["Source type", "What it covers", "Range", "Sample", "Checked"], [
            ["National assembly platform listings", "In-ground hoop installs, starting prices; usually exclude concrete site work", "$386 to $1,186 (median $841)", "38 listings", "Dec 10, 2026"],
            ["Another national installer", "In-ground goal installs, by model", "From $699 to from $1,049", "listed models", "Dec 11, 2026"],
            ["Goalrilla's own guidance", "Professional installation, start to finish", "$400 to $600", "manufacturer statement", "Dec 11, 2026"],
            ["Customer-posted budgets (Texas)", "In-ground hoop jobs posted on a task marketplace", "$300 to $750", "5 posts", "Dec 11, 2026"],
            ["National cost guide", "Basketball hoop installation, all types, national average", "$130 to $255; complex in-ground $467+", "guide", "Dec 10, 2026"]])
    return table(["Source type", "What it covers", "Range", "Sample", "Checked"], [
        ["National assembly platform listings", "Trampoline assembly by model, starting prices", "$126 to $736 (median $266)", "52 listings", "Dec 10, 2026"],
        ["Big-box retailer services (by Angi)", "Assembly of one trampoline", "$156 to $188", "3 listings", "Dec 10, 2026"],
        ["Springfree", "Delivery and professional installation in its install zones", "$399", "manufacturer", "Dec 11, 2026"],
        ["Customer-posted budgets (Houston area)", "Trampoline jobs posted on a task marketplace, 2023 to 2026", "$50 to $450 (median $125)", "20 posts", "Dec 11, 2026"]])

def bb_cost_guide():
    path = "/basketball-goals/installation-cost-houston/"
    op = REG["owner_price"]
    ours = (f'<p><b>Our price:</b> ${op["price"]} for an in-ground goal with a 44 to 50 in backboard' + (' <span class="badge-draft">Draft</span>' if PMODE == "draft" else "") +
            f', including {", ".join(op["includes"])}. {esc(op["conditions"][0].upper() + op["conditions"][1:])}.</p>') if show_prices() else "<p>Send us your model for a fixed installation price that includes the footing and concrete.</p>"
    body = f'''<section class="sec"><div class="wrap cols"><article class="prose">
<p><b>Short answer:</b> published prices for professional in-ground basketball goal installation run from about $400 to well over $1,000. The biggest differences are whether the price includes digging and concrete, the size of the goal, and whether the job takes one visit or two.</p>{ours}
<h2>What other sources show</h2>{market_table("basketball")}
<p class="small">Method: we recorded advertised prices and customer-posted budgets from public pages on the dates shown. Customer budgets are what people offered to pay, not contractor quotes. Starting prices are the lowest the source advertises. We don't name individual competitors.</p>
<h2>What changes the price</h2>{checks(["Goal size and weight: 54 to 72 in glass backboards need more people to lift (Goaliath's manual calls for four adults).", "The footing: hole size and concrete range from about 5 cu ft to eleven 80-lb bags, by maker.", "Two visits: most makers require 48 to 72 hours of cure time before assembly.", "Site conditions: tree roots, rock, existing concrete, slope or no truck access.", "Removing an old goal, or cutting out an old footing."])}
<h2>Get ready for install day</h2>{steps([("Pick the spot.", "Goalrilla recommends 2 to 4 ft of overhang over the court; keep the anchor footing separate from the slab."), ("Have the boxes on site.", "Unopened if possible, so we can check parts before we dig."), ("Tell us what's underground.", "Sprinklers, yard lights, drains. Texas 811 marks utility lines, not private lines."), ("Check HOA rules.", "Some neighborhoods regulate goals; The Woodlands Township needs approval for play structures.")])}
{cite(["S-HB-CATALOG", "S-AP-INGROUND", "S-GR-HIRE", "S-AT-TX-HOOP", "S-TT-HOOP", "S-GL-MANUAL", "S-GR-INSTALL", "S-TX811", "S-WDL-STD"])}
<p class="small muted" style="margin-top:2em">By Brennan Brooks, Bluebonnet PlayGuard. Checked {DATE}. We'll add a Houston cost index from our own completed jobs once we have enough of them, with the sample size and dates.</p></article>
{aside_box("/instant-quote/?service=hoop", "Get a goal quote", [("/basketball-goals/foundation-requirements/", "Footing requirements by maker"), ("/basketball-goals/", "All basketball goals")])}</div></section>'''
    eq_page(path, "Basketball Goal Installation Cost in Houston (2026): Prices, What's Included",
            "What in-ground basketball goal installation costs in the Houston area, what's included, what changes the price, and how to get ready, with sources and dates.",
            "Basketball goal installation cost in Houston", "Published prices, what they include, and what changes the price, with sources and dates.",
            body, [("/", "Home"), ("/basketball-goals/", "Basketball goals"), (path, "Installation cost")], [article_schema("Basketball goal installation cost in Houston", "Prices and what's included.", path, DATE), service_node("basketball")], art="hoop")

# ---------------------------------------------------------------- trampoline pages
FIT_SIZES = [dict(label="8 ft round", dims=[8, 8]), dict(label="10 ft round", dims=[10, 10]), dict(label="12 ft round", dims=[12, 12]), dict(label="14 ft round", dims=[14, 14]),
             dict(label="15 ft round", dims=[15, 15]), dict(label="16 ft round", dims=[16, 16]), dict(label="ACON 16 HD rectangular (17 x 9.8 ft footprint)", dims=[17, 9.8])]
def fit_tool():
    return (f'<div class="fit" data-fit=\'{json.dumps(FIT_SIZES)}\'><form><label>Open width (ft)<input name="w" type="number" min="1" max="200" inputmode="decimal" required></label>'
            f'<label>Open length (ft)<input name="l" type="number" min="1" max="200" inputmode="decimal" required></label>'
            f'<label>Clear space each side (ft)<input name="c" type="number" min="0" max="15" value="6"></label><button class="btn btn-navy" type="submit">Check fit</button></form><div class="fit-out" aria-live="polite"></div></div>'
            '<p class="small">Round sizes are the frame diameter. Check your model\'s actual footprint, which can be larger. 6 ft is the larger side clearance ACON gives; Springfree summarizes makers at 3 to 5 ft.</p>')

def trampolines():
    models = [m for m in REG["models"] if m["category"] == "trampoline"]
    brands = [b for b in REG["brands"] if b["category"] == "trampoline"]
    hubs = [b for b in brands if brand_hub_ok(b["id"])]
    base = CATS["trampoline"]["path"]
    others = ", ".join(b["name"] for b in brands if b not in hubs)
    price_line = (f'<p><b>Round trampolines up to 12 ft: $249. 13 to 15 ft: $299. Rectangular and large: $369. Springfree: $349.</b> <span class="badge-draft">Draft</span> Wind anchors installed if your model includes them.</p>' if PMODE == "draft"
                  else '<p>Send us the brand and size for a fixed assembly price, with wind anchors installed.</p>') if PMODE != "approved" else \
                 '<p><b>Round trampolines up to 12 ft: $249. 13 to 15 ft: $299. Rectangular and large: $369. Springfree: $349.</b> Wind anchors installed if your model includes them.</p>'
    body = section(search_box("trampoline", examples=["14 ft round", "springless", "rectangular", "Springfree", "ACON 16", "under $300 to assemble"]),
                   head=("Find your trampoline", "Search trampolines by brand, size or type", "Sizes like 14 ft, 14-foot and 14' all work."))
    body += section(f'<div class="prose">{price_line}{steps([("Identify it.", "Search above or send the box label."), ("Check the space.", "Use the fit checker below: clear space on every side and 24 ft overhead."), ("We build and anchor it.", "Frame, springs or rods, mat, pads and enclosure, then wind anchors. Gulf Coast storms move unanchored trampolines.")])}</div>',
                    "cream", head=("How it works", "Trampoline assembly, start to finish"))
    body += section(tiles([(brand_url(b["id"]), "tramp", b["name"], f'{b["model_count"]} models in our records') for b in hubs]) + f'<p class="small" style="margin-top:14px">We also assemble {esc(others)} and other brands. We are an independent installer, not a dealer for any of these brands.</p>',
                    head=("Brands", "Trampoline brands we assemble"))
    body += section(fit_tool() + f'<p>{tlink(base + "space-and-clearance/", "Clearance guidance by manufacturer")}</p>', head=("Space", "Will it fit your yard?"))
    body += places_section("trampoline")
    faqs = [("How much does trampoline assembly cost in Houston?", 'See our <a href="/trampolines/assembly-cost-houston/">Houston trampoline assembly cost guide</a> for published ranges and what changes the price.'),
            ("How long does it take to put a trampoline together?", "Springfree estimates 2 to 3 hours with two people for its trampolines, and 3 to 6 hours for a 15 ft model; the net can add 30 to 60 minutes."),
            ("Do you install in-ground trampolines?", "We quote in-ground trampolines after a site visit, because they involve excavation and drainage. ACON says its standard trampolines are not meant to be sunk into the ground; use a model sold for in-ground use.")]
    sch = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Trampolines: brands, space needs and assembly", "url": SITE + base, "about": {"@id": SITE + "/#business"},
            "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + brand_url(b["id"]), "name": b["name"]} for i, b in enumerate(hubs)]}}, service_node("trampoline")]
    eq_page(base, "Trampoline Assembly & Brand Guide | Tomball, Cypress, Spring, Katy",
            "Search trampolines by brand and size, check if one fits your yard, compare clearance guidance by manufacturer, and get trampoline assembly in Tomball and Greater Houston.",
            "Trampolines: find yours, check the space, get it built", "Search by brand or size, check yard fit and clearance, and see what assembly costs in the Tomball and Houston area.",
            body, [("/", "Home"), (base, "Trampolines")], sch, art="tramp", cta=("/instant-quote/?service=trampoline", "Get a trampoline quote"), faqs=faqs)
    for b in hubs: brand_page(b, [m for m in models if m["brand"] == b["id"]])
    for m in models:
        if model_page_ok(m): model_page(m)
    clearance_guide(); tr_cost_guide()

def clearance_guide():
    path = "/trampolines/space-and-clearance/"
    rows = [[f'<b>{esc(BRANDS[c["brand"]]["name"])}</b>', esc(c["side"]), esc(c["overhead"]), esc(c["notes"]) + (" <b>Conflict:</b> two different figures from the same maker." if c["conflict"] else "")] for c in REG["clearance"]]
    body = f'''<section class="sec"><div class="wrap cols"><article class="prose">
<p><b>Short answer:</b> plan for 24 ft of clear space overhead and at least 3 to 6 ft on every side, depending on the maker. A 14 ft round trampoline needs about a 24 x 24 ft area by Springfree's guidance.</p>
<h2>What each maker says</h2>{table(["Maker", "Side clearance", "Overhead", "Notes"], rows)}
{cite(["S-ACON-16HD", "S-ACON-PLACE", "S-SF-SPACE", "S-SKY-YARD"])}
<h2>Check your yard</h2>{fit_tool()}
<h2>Houston-area placement</h2>{checks(["Level ground. Don't place it on concrete, asphalt or brick (ACON).", "Away from fences, sheds, trees, pools and other play equipment.", "Anchored against wind: storms here can move an empty trampoline. Use the maker's anchor kit.", "Not in a spot where water stands after rain, so the frame and mat dry out."])}
<p class="small muted" style="margin-top:2em">Compiled by Brennan Brooks, Bluebonnet PlayGuard. Checked {DATE}. Follow your manual if it differs.</p></article>
{aside_box("/instant-quote/?service=trampoline", "Get a trampoline quote", [("/trampolines/", "All trampolines"), ("/trampolines/assembly-cost-houston/", "Houston assembly cost guide")])}</div></section>'''
    eq_page(path, "How Much Space Does a Trampoline Need? Clearance by Manufacturer + Yard Fit Check",
            "Side and overhead clearance for trampolines from ACON, Springfree and Skywalker, with a yard fit checker and Houston-area placement tips.",
            "How much space does a trampoline need?", "Each maker's clearance guidance side by side, plus a quick check for your yard.",
            body, [("/", "Home"), ("/trampolines/", "Trampolines"), (path, "Space and clearance")], [article_schema("How much space does a trampoline need?", "Clearance by manufacturer.", path, DATE)], art="tramp")

def tr_cost_guide():
    path = "/trampolines/assembly-cost-houston/"
    ours = (f'<p><b>Our prices:</b> round up to 12 ft $249, 13 to 15 ft $299, rectangular and large $369, Springfree $349' + (' <span class="badge-draft">Draft</span>' if PMODE == "draft" else "") + ". Wind anchors installed when your model includes them.</p>") if show_prices() else ""
    body = f'''<section class="sec"><div class="wrap cols"><article class="prose">
<p><b>Short answer:</b> published trampoline assembly prices run from about $125 to over $700. Most standard round trampolines are listed at $150 to $300; rectangular, springless and large models cost more.</p>{ours}
<h2>What other sources show</h2>{market_table("trampoline")}
<p class="small">Method: advertised prices and customer-posted budgets from public pages on the dates shown. Customer budgets are what people offered to pay, not contractor quotes. We don't name individual competitors.</p>
<h2>What changes the price</h2>{checks(["Size and shape: rectangular frames have more springs and parts.", "Springless designs: Springfree estimates 2 to 3 hours with two people, longer for large models.", "Enclosure and accessories: the net adds 30 to 60 minutes (Springfree).", "Anchoring: whether your model includes a wind anchor kit.", "Moving or removing an existing trampoline."])}
<h2>Get ready for install day</h2>{steps([("Measure the space.", "Use our fit checker; keep 24 ft clear overhead."), ("Have all boxes on site.", "Many trampolines ship in several boxes; ACON advises waiting until the whole order arrives."), ("Pick level ground.", "Not concrete or brick.")])}
{cite(["S-HB-CATALOG", "S-WM-TRAMP", "S-SAMS-TRAMP", "S-SF-DELIVERY", "S-SF-TIME", "S-AT-HOU-TRAMP", "S-ACON-ASSY"])}
<p class="small muted" style="margin-top:2em">By Brennan Brooks, Bluebonnet PlayGuard. Checked {DATE}.</p></article>
{aside_box("/instant-quote/?service=trampoline", "Get a trampoline quote", [("/trampolines/space-and-clearance/", "Space and clearance"), ("/trampolines/", "All trampolines")])}</div></section>'''
    eq_page(path, "Trampoline Assembly Cost in Houston (2026): Prices by Size and Type",
            "What trampoline assembly costs in the Houston area by size and type, what's included, and how to get ready, with sources and dates.",
            "Trampoline assembly cost in Houston", "Published prices by size and type, what changes the price, and how to get ready.",
            body, [("/", "Home"), ("/trampolines/", "Trampolines"), (path, "Assembly cost")], [article_schema("Trampoline assembly cost in Houston", "Prices by size and type.", path, DATE), service_node("trampoline")], art="tramp")

# ---------------------------------------------------------------- equipment sales (units bought at retail for the customer, resold at retail + markup)
LINKS_FILE = os.path.join(HERE, "data", "square_links.json")
LINKS = json.load(open(LINKS_FILE)) if os.path.exists(LINKS_FILE) else {}
TERMS = REG.get("sales_terms", {})
MARKUP = TERMS.get("markup_pct", 20) / 100
def unit_install(u):
    """Install price for one sellable unit, using the same tiers as the price list."""
    if u["category"] == "basketball":
        bb = u.get("backboard_in") or 0
        return REG["owner_price"]["price"] if bb <= 50 else (695 if bb <= 60 else 795)
    sz = str(u.get("size_ft", "")); nums = [int(x) for x in re.findall(r"\d+", sz)]; big = max(nums) if nums else 0
    if u["brand"] == "springfree": return 349
    if u.get("shape") in ("rectangular", "oval") or big >= 16: return 369
    return 249 if big <= 12 else 299
def unit_row(u):
    sale = round(u["retail_avg"] * (1 + MARKUP), 2); deliv = TERMS.get("delivery_proposed", {}).get(u["category"], 0); inst = unit_install(u)
    return dict(u, sale=sale, delivery=deliv, install=inst, unit_delivered=round(sale + deliv, 2), total=round(sale + deliv + inst, 2))
def money(x): return f"${x:,.2f}"
def shop_page(cat):
    c = CATS[cat]; path = c["path"] + "buy/"
    rows = [unit_row(u) for u in REG.get("sellable", []) if u["category"] == cat]
    rows.sort(key=lambda r: (r["brand"], r["sale"]))
    draft = ' <span class="badge-draft">Draft</span>' if SMODE == "draft" else ""
    def btn(r, kind, label):
        url = LINKS.get(r["sku"], {}).get(kind) if SMODE == "live" else None
        if url: return f'<a class="btn btn-sm" href="{esc(url)}" rel="nofollow" data-buy="{esc(r["sku"])}:{kind}">{label}</a>'
        q = f'/instant-quote/?service={c["q"]}&amp;brand={esc(BRANDS[r["brand"]]["name"])}&amp;model={esc(r["name"])}'
        return f'<a class="btn btn-ghost btn-sm" href="{q}">{label.replace("Buy", "Request")}</a>'
    trs = []
    for r in rows:
        spec = (f'{r["backboard_in"]} in, {r["mount"]}' if cat == "basketball" else f'{r["size_ft"]} ft {r["shape"]}, {r["type"]}')
        seen = "; ".join(f'{money(o["price"])} {esc(o["seller"])}' for o in r["retail_obs"])
        trs.append([f'<b>{esc(r["name"])}</b><br><span class="small">{esc(spec)}</span>', f'{money(r["retail_avg"])}<br><span class="small">{seen}</span>',
                    f'<b>{money(r["sale"])}</b>', money(r["delivery"]), money(r["install"]), f'<b>{money(r["total"])}</b>',
                    btn(r, "unit", "Buy unit") + " " + btn(r, "installed", "Buy installed")])
    head = ["Model", "Average retail seen", "Our price", "Delivery", "Installation", "Delivered and installed", ""]
    body = section(
        f'<p>Pick a unit and pay online. We buy it new, bring it to your home and, if you choose, install it.{draft}</p>'
        + f'<p class="small">Prices checked {esc(DATE)}. Our price is the average retail price we saw at the maker\'s store and retailers, plus {int(MARKUP*100)}%. '
        + 'Delivery covers the trip inside our regular service area; farther addresses pay the trip fee on our price list. Sales tax is added at checkout.</p>'
        + table(head, trs), "", head=("Prices", f'{c["name"]} you can order'))
    body += section('<ul class="checks">'
        '<li>We are an independent installer, not an authorized dealer of these brands. We buy each unit new from a retailer for you.</li>'
        '<li>Manufacturer warranties can depend on where a unit was bought and who bought it. Check the maker\'s warranty terms before you order, and ask us if you are unsure.</li>'
        '<li>Retail prices and stock change. If the unit costs us more than shown when we place your order, we contact you before going ahead, and you can cancel for a full refund.</li>'
        '<li>In-ground goals need a Texas 811 utility locate and concrete cure time before the goal is mounted. Your install date follows the maker\'s cure time.</li></ul>',
        "cream", head=("Before you order", "How ordering works"))
    eq_page(path, f'Buy {c["name"]} Delivered and Installed | Tomball, Cypress, Spring, Katy', f'Order a {c["one"]} online with delivery and installation in Tomball and Greater Houston.',
            f'Order a {c["one"]} with installation', "Our price, delivery and installation for each unit, with online checkout.", body,
            [("/", "Home"), (c["path"], c["name"]), (path, "Order")], [], art=c["icon"])

def square_payloads():
    """Square Checkout API (CreatePaymentLink) bodies for each unit: unit+delivery and unit+delivery+install. Written to a private folder, never published."""
    loc = CFG.get("square_location_id", "LKDXPHK5GMS94"); out = []
    for u in REG.get("sellable", []):
        r = unit_row(u)
        def li(name, amt): return {"name": name, "quantity": "1", "base_price_money": {"amount": int(round(amt * 100)), "currency": "USD"}}
        base = [li(r["name"], r["sale"]), li("Delivery to your home (regular service area)", r["delivery"])]
        for kind, items in (("unit", base), ("installed", base + [li(f'Installation: {r["name"]}', r["install"])])):
            out.append({"sku": r["sku"], "kind": kind, "total": sum(i["base_price_money"]["amount"] for i in items) / 100,
                        "body": {"idempotency_key": f'pg-{r["sku"]}-{kind}-v1', "order": {"location_id": loc, "line_items": items},
                                 "checkout_options": {"ask_for_shipping_address": True, "redirect_url": SITE + "/order-received/"}, "description": f'{r["name"]} ({kind})'}})
    return out

# ---------------------------------------------------------------- public catalog endpoint
def public_catalog():
    out = dict(name="Bluebonnet PlayGuard equipment reference", publisher=SITE + "/#business", generated=DATE, license="https://creativecommons.org/licenses/by/4.0/",
               note="Equipment specs from manufacturers' published documents where marked 'manufacturer data'. We are an independent installer and do not sell these products.",
               brands=[dict(id=b["id"], name=b["name"], category=b["category"], manufacturer=b["manufacturer"], website=b["website"]) for b in REG["brands"]],
               foundations=[{k: v for k, v in f.items() if k != "kit_price"} | {"sources": [SRC[s]["url"] for s in f["sources"]]} for f in REG["foundations"]],
               clearance=[dict(c, sources=[SRC[s]["url"] for s in c["sources"]]) for c in REG["clearance"]],
               models=[{k: m.get(k) for k in ("id", "category", "brand", "name", "family", "mount", "backboard_in", "backboard_material", "size_ft", "shape", "type", "data_basis", "confidence", "last_checked")}
                       | ({"installation_price_usd": price_for(m)[0]} if PMODE == "approved" else {}) for m in REG["models"]])
    return json.dumps(out, indent=1)

def build():
    if not ENABLED: return []
    basketball(); trampolines()
    if SMODE in ("draft", "live"):
        shop_page("basketball"); shop_page("trampoline")
        for pg in PAGES:
            for cat, c in CATS.items():
                if pg["path"] == c["path"]:
                    pg["body"] = section(f'<p><b>Want us to supply the {c["one"]} too?</b> <a href="{c["path"]}buy/">See units you can order online with delivery and installation</a>.</p>', "") + pg["body"]
        eq_page("/order-received/", "Order received | Bluebonnet PlayGuard", "Thanks for your order.", "Thanks, your order is in",
                "We got your payment and will call or text you within one business day to set your delivery and install date.",
                section(f'<p>Your receipt comes from Square by email. Questions about your order: call or text <a href="tel:{CFG["phone_e164"]}">{esc(CFG["phone_display"])}</a>.</p>'
                        '<p>Before an in-ground goal goes in, we request a Texas 811 utility locate, which takes at least two business days.</p>', ""),
                [("/", "Home"), ("/order-received/", "Order received")])
        PAGES[-1]["noindex"] = True
    ASSETS["/assets/equipment-index.json"] = json.dumps(build_index(), separators=(",", ":"))
    ASSETS["/data/equipment-catalog.json"] = public_catalog()
    return PAGES
