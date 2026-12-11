import json, os
from lib import *
from icons import icon
from art import map_svg, zip_data

HERE = os.path.dirname(__file__)
FACTS = {p["name"]: p for p in json.load(open(os.path.join(HERE, "content", "regional-facts.json")))["places"]}
COUNTIES = json.load(open(os.path.join(HERE, "content", "map_counties.json")))

SERVICES_LINKS = [("/services/playset-assembly/", "playset", "Playsets and swing sets", "Backyard sets from any store, checked by a CPSI."),
                  ("/services/playground-installation/", "slide", "Commercial playgrounds", "Schools, parks, churches, daycares, HOAs."),
                  ("/services/playground-inspections/", "clipboard", "Safety inspections", "CPSI audits and annual inspections."),
                  ("/services/hic-impact-testing/", "drop", "HIC impact testing", "Field testing of installed surfacing."),
                  ("/services/gazebo-assembly/", "gazebo", "Gazebos and pergolas", "Kits anchored for Gulf Coast wind."),
                  ("/services/basketball-goal-installation/", "hoop", "Basketball goals", "In-ground goals set in concrete."),
                  ("/services/trampoline-assembly/", "tramp", "Trampolines", "Assembled with enclosure and anchors."),
                  ("/services/shed-assembly/", "shed", "Sheds and greenhouses", "Built square on a level base."),
                  ("/services/fitness-equipment-assembly/", "dumbbell", "Fitness equipment", "Home gyms and commercial rooms."),
                  ("/services/furniture-assembly/", "chair", "Furniture", "Home, office and patio furniture.")]

def zipbox(note=""):
    return (f'<div class="zipbox"><h3>Check your ZIP code</h3><p class="small muted">See whether you\'re in our regular area or on a scheduled-trip route.</p>'
            f'<form id="zip-form" autocomplete="off"><label class="sr" for="zip">ZIP code</label><input id="zip" name="zip" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" placeholder="77701" required>'
            f'<button class="btn btn-navy" type="submit">Check</button></form><div id="zip-result" class="zip-result" role="status" aria-live="polite"></div>{note}</div>'
            f'<script type="application/json" id="zip-data">{zip_data()}</script>')

def map_block(highlight=None, side=None):
    leg = ('<div class="map-legend"><span><i style="background:rgba(91,124,240,.6)"></i>Regular service</span><span><i style="background:rgba(91,124,240,.28)"></i>Scheduled trips</span>'
           '<span><i style="background:#ffc21a;border-radius:50%"></i>Tomball base</span><span><i style="background:#ffc21a;height:3px;margin-top:5px"></i>I-10 corridor</span></div>')
    stage = f'<div class="map-stage">{map_svg(COUNTIES, highlight)}<div class="map-tip"></div>{leg}</div>'
    return f'<div class="areamap" data-reveal>{stage}<div>{side or zipbox()}</div></div>'

AREA_LISTS = """<div class="area-lists"><h4>Greater Houston</h4><p>Harris, Montgomery, Waller and Fort Bend counties regularly; Brazoria, Galveston, Chambers and Liberty on scheduled trips.</p>
<h4>Southeast Texas</h4><p>Jefferson, Orange and Hardin counties regularly; Jasper and Newton counties on scheduled trips.</p>
<h4>Southwest Louisiana</h4><p>Calcasieu Parish regularly; Cameron, Beauregard, Jefferson Davis, Allen and Vernon parishes on scheduled trips.</p></div>"""

def fact_box(names):
    rows = []
    for n in names:
        f = FACTS.get(n)
        if not f: continue
        sd = ", ".join(s["name"].split(" (")[0] for s in f.get("school_districts", []) if not s["name"].startswith("("))
        hw = ", ".join(h["name"].split(" (")[0] for h in f.get("highways", []))
        rows.append(f'<tr><td><b>{n}</b></td><td>{f["county_or_parish"]}</td><td>{f["population_2020"]:,}</td><td>{sd}</td></tr>')
    return ('<table><thead><tr><th>Community</th><th>County or parish</th><th>2020 population</th><th>Public schools</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table><p class="small muted">Population: U.S. Census Bureau, 2020 Census (P.L. 94-171), Table P1. School systems from each district or state directory.</p>')

def sources(names):
    seen, out = set(), []
    for n in names:
        f = FACTS.get(n, {})
        for lf in f.get("local_facts", []):
            u = lf["source"]
            if u not in seen: seen.add(u); out.append(u)
    if not out: return ""
    return '<h3>Sources</h3><ul class="small">' + "".join(f'<li><a href="{u}" rel="nofollow noopener">{esc(u.split("//")[1].split("/")[0])}</a></li>' for u in out) + "</ul>"

def retailers(names):
    shops = []
    for n in names:
        for r in (FACTS.get(n, {}).get("retailers_verified") or {}):
            nm = r.split(" (")[0]
            if nm not in shops: shops.append(nm)
    return shops

CITY = {}
def city(slug, state, name, others, h1, lead, intro, local, faqs, near, hl):
    names = [name] + others
    path = f"/service-areas/{'texas' if state=='TX' else 'louisiana'}/{slug}/"
    region = ("/service-areas/southeast-texas/", "Southeast Texas") if state == "TX" else ("/service-areas/southwest-louisiana/", "Southwest Louisiana")
    shops = retailers(names)
    shop_txt = (f"<p>Bought it locally? We regularly assemble equipment from stores in and around {name}, including {', '.join(shops[:-1]) + ' and ' + shops[-1] if len(shops)>1 else shops[0]}, and from online sellers. "
                "We're an independent installer, not part of any store's own installation program.</p>") if shops else \
               f"<p>We assemble equipment bought from any store or website, including the home-improvement, warehouse and sporting-goods stores near {name}. We're an independent installer, not part of any store's own installation program.</p>"
    body = f"""<section class="sec"><div class="wrap cols"><div class="prose">
<h2>Installation and playground safety in {name}</h2>{intro}
<h2>What we do in {name}</h2>{tiles([(h,i,t,x) for h,i,t,x in SERVICES_LINKS])}
<h2>Local conditions we plan for</h2>{local}
<h2>Equipment from local stores</h2>{shop_txt}
<h2>{name} at a glance</h2>{fact_box(names)}
<h2>Nearby communities</h2><p>{near}</p>
{sources(names)}
</div>{aside_box("/instant-quote/", "Get a quote", [(region[0], region[1] + " overview"), ("/service-areas/", "Full service area map"), ("/commercial/", "Commercial and public projects"), ("/resources/gulf-coast-installation/", "Guide: Gulf Coast installation")])}</div></section>
{section(map_block(hl), "dark blueprint", head=("Service area", f"Check your ZIP near {name}"))}
{section(faq_html(faqs), "cream", head=("Questions", f"{name} questions"))}"""
    title_city = f"{name}, {state}"
    CITY[slug] = dict(path=path, title=f"Playground Installation, Inspections & Assembly in {title_city} | Bluebonnet PlayGuard",
        desc=f"Playset and playground installation, CPSI safety inspections, HIC surface testing, and gazebo, basketball goal, trampoline and furniture assembly in {title_city} and nearby. Independent installer led by a Certified Playground Safety Inspector.",
        h1=h1, lead=lead, art="map", crumbs=[("/", "Home"), ("/service-areas/", "Service areas"), region, (path, name)], group="areas", body=body,
        schema=[service_schema("Playground installation, inspection and equipment assembly", f"Installation and safety services in {title_city}", path,
                               [{"@type": "City", "name": title_city}] + [{"@type": "City", "name": f"{o}, {state}"} for o in others])] + [faq_schema(faqs)],
        hero_cta=("/instant-quote/", "Get a quote"), place=name)

HARVEY = "Hurricane Harvey in August 2017 brought more than 40 inches of rain across much of Jefferson County, and the National Weather Service recorded its highest storm totals, about 60 inches, near Nederland and Groves."
LAURA = "Hurricane Laura came ashore in Cameron Parish on August 27, 2020 as a Category 4 storm, and Hurricane Delta followed on October 9. Louisiana's recovery plan reports that Calcasieu Parish had 59% of all damaged properties in the declared parishes."

city("beaumont", "TX", "Beaumont", [], "Installation and playground safety in Beaumont, Texas",
 "Playsets, commercial playgrounds, safety inspections and equipment assembly across Beaumont and the Golden Triangle, from a crew led by a Certified Playground Safety Inspector.",
 "<p>Beaumont is the largest city in the Golden Triangle and the Jefferson County seat. We work for homeowners in neighborhoods across the city, and for schools, churches, daycares, apartment communities and city parks that need a playground installed, inspected or repaired.</p><p>Beaumont families buy a lot of outdoor equipment locally, so a big share of our Beaumont work is assembly: backyard playsets, gazebo kits, in-ground basketball goals and trampolines.</p>",
 f"<p>{HARVEY} Flooding like that is why we plan drainage under every playground pad and check footings and surfacing after big storms.</p><p>The Texas Department of Insurance places Beaumont in its Inland II windstorm zone (110 mph design wind speed). Gazebos, pergolas and trampolines get anchored to the manufacturer's specifications, every time.</p>",
 [("Do you install playsets in Beaumont?", "Yes. Backyard playsets and swing sets from any store or brand, assembled, anchored and checked by a Certified Playground Safety Inspector."),
  ("Can a Beaumont school or daycare get a playground inspection?", "Yes. We do CPSI inspections and audits to the CPSC Handbook and ASTM F1487, with optional ASTM F1292 surface testing. Texas child-care rules also set playground requirements of their own; we'll walk you through what applies."),
  ("Is there a trip charge to Beaumont?", "Any trip charge is shown on your quote before you book. Beaumont is in our regular service area.")],
 "Port Arthur, Nederland, Port Neches, Groves, Lumberton, Vidor, China, Nome, Hamshire, Fannett and Bevil Oaks.", ["48245"])

city("port-arthur", "TX", "Port Arthur", [], "Installation and playground safety in Port Arthur, Texas",
 "Playground installation, safety inspections and equipment assembly in Port Arthur, Sabine Pass and Pleasure Island.",
 "<p>Port Arthur sits on Sabine Lake at the coastal edge of the Golden Triangle. We install and inspect playgrounds for schools, churches, daycares and parks, and assemble playsets, basketball goals, trampolines and gazebos for homeowners.</p>",
 f"<p>{HARVEY} Port Arthur was among the hardest-hit areas.</p><p>The Texas Department of Insurance windstorm map puts parts of Port Arthur in the Inland I zone (120 mph) and Pleasure Island and Sabine Pass in the Seaward zone (130 mph). Outdoor structures near the coast need the anchoring the manufacturer specifies, and corrosion checks matter more on metal equipment.</p>",
 [("Do you assemble basketball goals in Port Arthur?", "Yes, including in-ground goals set in concrete. Most in-ground installs take two visits so the concrete can cure."),
  ("Do you inspect playgrounds after hurricanes?", "Yes. After a storm we check footings, washouts, surfacing depth and damaged components, and document what needs to close before the playground reopens.")],
 "Nederland, Port Neches, Groves, Sabine Pass, Pleasure Island, Bridge City and Beaumont.", ["48245"])

city("nederland", "TX", "Nederland", ["Port Neches", "Groves"], "Installation and playground safety in Nederland, Port Neches and Groves",
 "Mid-County service for playsets, playgrounds, inspections and assembly in Nederland, Port Neches and Groves, Texas.",
 "<p>Nederland, Port Neches and Groves (Mid-County) sit between Beaumont and Port Arthur. We serve all three for backyard playsets and swing sets, gazebos, trampolines and basketball goals, and for school, church and park playground work.</p>",
 f"<p>{HARVEY} Those storm totals near Nederland and Groves are a reminder that playground pads and gazebo footings here need somewhere for water to go.</p><p>The Texas Department of Insurance lists Nederland, Port Neches and Groves in its Inland I windstorm zone (120 mph design wind speed).</p>",
 [("Do you cover Port Neches and Groves too?", "Yes. All of Mid-County is in our regular service area."),
  ("Which schools are in the area?", "Nederland ISD serves Nederland, and Port Neches-Groves ISD serves Port Neches and Groves. We can inspect or install school playgrounds for either district or private schools.")],
 "Beaumont, Port Arthur, Lakeview, Central Gardens and Bridge City.", ["48245"])

city("orange", "TX", "Orange", ["Bridge City", "Vidor"], "Installation and playground safety in Orange, Bridge City and Vidor",
 "Playsets, playgrounds, inspections and assembly across Orange County, Texas, on the Louisiana line.",
 "<p>Orange County sits on the Sabine River across from Louisiana, along I-10. We serve Orange, West Orange, Bridge City, Vidor, Pinehurst and Mauriceville for backyard installs, and schools, churches and parks for playground installation and inspections.</p>",
 "<p>Hurricane Harvey's 30 to 50 inches of rain flooded more than 27,700 homes in Orange County in 2017, and water covered parts of I-10 near Orange, Rose City and Vidor (National Weather Service). Low, wet ground is common here, so we look hard at grading and drainage before we set footings or spread surfacing.</p>",
 [("Do you work in Vidor and Bridge City?", "Yes. Vidor, Bridge City, West Orange and Pinehurst are all in our regular Orange County service area."),
  ("Do you go across the river into Louisiana?", "Yes. We also serve the Lake Charles area. See <a href='/service-areas/southwest-louisiana/'>Southwest Louisiana</a>.")],
 "West Orange, Pinehurst, Mauriceville, Orangefield, Rose City, Vidor, Bridge City and Vinton, LA.", ["48361"])

city("lumberton", "TX", "Lumberton", ["Silsbee"], "Installation and playground safety in Lumberton and Silsbee",
 "Playsets, playgrounds, inspections and assembly in Lumberton, Silsbee and Hardin County, Texas.",
 "<p>Lumberton and Silsbee are Hardin County's largest towns, north of Beaumont along US-69/287 and US-96. Many families here have room for larger backyard playsets, trampolines and in-ground basketball goals, and we install all three.</p>",
 "<p>Hurricane Harvey dropped 20 to 40 inches of rain on Hardin County in 2017 and flooded almost 10,000 homes, with the worst flooding around Lumberton, Silsbee, Sour Lake and Kountze; the US-96 bridge over Village Creek near Silsbee collapsed (National Weather Service). Sandy and clay soils both show up in this area, so footing depth and drainage get checked on every job.</p>",
 [("Do you serve Kountze and Sour Lake?", "Yes. All of Hardin County is in our regular service area."),
  ("Can you install a playset under trees?", "Yes, with care: we check for low limbs inside the use zone and roots where footings or anchors go.")],
 "Silsbee, Kountze, Sour Lake, Rose Hill Acres and Beaumont.", ["48199"])

city("lake-charles", "LA", "Lake Charles", [], "Installation and playground safety in Lake Charles, Louisiana",
 "Playground installation, CPSI safety inspections, surface testing and equipment assembly in Lake Charles and across Calcasieu Parish.",
 "<p>Lake Charles is the hub of Southwest Louisiana and the Calcasieu Parish seat. We install and inspect playgrounds for schools, churches, daycares, apartment communities and recreation districts, and assemble playsets, gazebos, sheds, basketball goals, trampolines and fitness equipment for homeowners.</p><p>Our business phone is a 337 number, so Lake Charles customers can call us like a local business: <a href='tel:+13372877543'>337-287-7543</a>.</p>",
 f"<p>{LAURA} Rebuilding after those storms is still going on in places (HUD, 2023), and many playgrounds and backyard structures were replaced. We plan every outdoor install for hurricane wind: anchoring to the manufacturer's specifications, and a post-storm inspection when a big one comes through.</p><p>Louisiana's own DOTD is building a new I-10 Calcasieu River Bridge, so allow extra time when we schedule across the river.</p>",
 [("Do you install playsets in Lake Charles?", "Yes. Backyard playsets and swing sets from any store, assembled, anchored and checked by a Certified Playground Safety Inspector."),
  ("Can you inspect playgrounds for a Louisiana daycare or school?", "Yes. We inspect to the CPSC Handbook and ASTM F1487 and can test surfacing to ASTM F1292. Louisiana child-care licensing has its own outdoor play rules; your licensing consultant has the final word on what applies."),
  ("Is Lake Charles a regular service area?", "Yes. Calcasieu Parish is in our regular service area; outlying parishes are served on scheduled trips.")],
 "Sulphur, Westlake, Moss Bluff, Carlyss, Prien, Iowa, Vinton, DeQuincy and Starks.", ["22019"])

city("sulphur", "LA", "Sulphur", ["Westlake"], "Installation and playground safety in Sulphur and Westlake",
 "Playsets, playgrounds, inspections and assembly in Sulphur, Westlake and Carlyss, Louisiana.",
 "<p>Sulphur and Westlake sit just west of Lake Charles along I-10. We serve both for backyard playsets, trampolines, gazebos and basketball goals, and for playground work at schools, churches, daycares and recreation district parks.</p>",
 f"<p>{LAURA} Sulphur and Westlake were inside the hardest-hit parish, which is why we anchor every gazebo, pergola, trampoline and playset to the manufacturer's specifications.</p>",
 [("Do you serve Carlyss?", "Yes. Carlyss is part of our regular Calcasieu Parish service area."),
  ("Who runs parks in Sulphur?", "Sulphur's recreation programs are run by a recreation district (SPAR) rather than a city department. We work with recreation districts, schools and churches on installation and inspection.")],
 "Lake Charles, Carlyss, Moss Bluff, Vinton, DeQuincy and Hackberry.", ["22019"])

city("moss-bluff", "LA", "Moss Bluff", [], "Installation and playground safety in Moss Bluff, Louisiana",
 "Backyard playsets, trampolines, basketball goals and gazebos in Moss Bluff, plus playground work for local recreation and schools.",
 "<p>Moss Bluff is a growing community north of Lake Charles, with plenty of families and backyards. Most of our Moss Bluff work is backyard: playsets and swing sets, trampolines, in-ground basketball goals and gazebo kits.</p><p>Moss Bluff's community center and playground are run by a Ward 1 recreation district; we install and inspect for recreation districts, schools and churches too.</p>",
 f"<p>{LAURA} Moss Bluff is in Calcasieu Parish, and storm-ready anchoring is standard on every outdoor install we do here.</p>",
 [("Is Moss Bluff in your regular service area?", "Yes. It's part of Calcasieu Parish."),
  ("Can you install an in-ground basketball goal?", "Yes. Most in-ground goals take two visits so the concrete footing can cure before the pole and backboard go on.")],
 "Lake Charles, Westlake, Gillis, Ragley and Sulphur.", ["22019"])

city("deridder", "LA", "DeRidder", [], "Installation and playground safety in DeRidder, Louisiana",
 "Playground installation, inspections and equipment assembly in DeRidder and Beauregard Parish on scheduled trips.",
 "<p>DeRidder is the Beauregard Parish seat, about 50 miles north of Lake Charles on US-171. We serve DeRidder on scheduled trips for playground installations and inspections, and for backyard assembly when we can group jobs on the same day.</p>",
 "<p>After Hurricane Laura in 2020, Beauregard Parish reported a complete power outage and damage second only to Calcasieu (Louisiana Office of Community Development). Wind anchoring and post-storm inspections matter here as much as on the coast.</p>",
 [("How do scheduled trips work?", "We group DeRidder jobs on set days. Your quote shows the date and any trip charge before you book."),
  ("Do you inspect school or park playgrounds in Beauregard Parish?", "Yes, including multi-site programs.")],
 "Longville, Ragley, Merryville, Singer and Moss Bluff.", ["22011"])

city("jennings", "LA", "Jennings", [], "Installation and playground safety in Jennings, Louisiana",
 "Playground installation, inspections and equipment assembly in Jennings and Jefferson Davis Parish on scheduled trips.",
 "<p>Jennings is the Jefferson Davis Parish seat, east of Lake Charles on I-10, and part of the Lake Charles metro area. We serve Jennings, Welsh and Lake Arthur on scheduled trips for playground installation and inspection, and for backyard assembly when jobs can be grouped.</p>",
 "<p>Jefferson Davis Parish was among the parishes in the 2020 hurricane disaster declarations. We anchor outdoor structures to the manufacturer's specifications and check surfacing and footings after storms.</p>",
 [("How far east do you go?", "We serve Jefferson Davis Parish on scheduled trips. For Acadiana and beyond, call and we'll tell you honestly whether we can help."),
  ("Does Jennings have a city parks department?", "Yes, the City of Jennings runs a parks and recreation department. We install and inspect for cities, schools and churches.")],
 "Welsh, Lake Arthur, Elton, Roanoke and Iowa.", ["22053"])

# ---------------- hubs ----------------
def hub(path, title, desc, h1, lead, crumbs, inner, faqs, schema_area):
    return dict(path=path, title=title, desc=desc, h1=h1, lead=lead, art="map", crumbs=crumbs, group="areas",
                body=inner + (section(faq_html(faqs), "cream", head=("Questions", "Service area questions")) if faqs else ""),
                schema=[service_schema("Playground installation, inspection and equipment assembly", desc, path, schema_area)] + ([faq_schema(faqs)] if faqs else []),
                hero_cta=("/instant-quote/", "Get a quote"))

def city_links(slugs):
    out = []
    for s in slugs:
        c = CITY[s]; out.append((c["path"], "pin", c["place"], c["h1"].replace("Installation and playground safety in ", "")))
    return tiles(out)

AREA_PAGES = []
AREA_PAGES.append(hub("/service-areas/", "Service Area: Greater Houston, Southeast Texas & Southwest Louisiana | Bluebonnet PlayGuard",
 "Where we install, assemble and inspect: Greater Houston, Southeast Texas (Beaumont, Port Arthur, Orange) and Southwest Louisiana (Lake Charles, Sulphur, Moss Bluff). Check your ZIP code.",
 "One I-10 corridor, three regions", "Based in Tomball, Texas, we work along the I-10 corridor from Greater Houston through the Golden Triangle to Lake Charles. Check your ZIP code below.",
 [("/", "Home"), ("/service-areas/", "Service areas")],
 section(map_block(side=zipbox(AREA_LISTS)), "dark blueprint", head=("Coverage map", "Where we work", "Darker areas are covered on our regular schedule. Lighter areas are served on scheduled trips, grouped by route."))
 + section(f"""<div class="feature-row">
<div class="feature" data-reveal>{icon("building")}<h3><a href="/service-areas/greater-houston/">Greater Houston</a></h3><p>Our home base in Tomball, with regular service across Harris, Montgomery, Waller and Fort Bend counties.</p></div>
<div class="feature" data-reveal style="--rd:.08s">{icon("pin")}<h3><a href="/service-areas/southeast-texas/">Southeast Texas</a></h3><p>Beaumont, Port Arthur, Mid-County, Orange County and Hardin County: the Golden Triangle.</p></div>
<div class="feature" data-reveal style="--rd:.16s">{icon("map")}<h3><a href="/service-areas/southwest-louisiana/">Southwest Louisiana</a></h3><p>Lake Charles, Sulphur, Westlake and Moss Bluff, plus scheduled trips to DeRidder and Jennings.</p></div></div>
<h2 style="margin-top:56px">Community pages</h2>{city_links(["beaumont","port-arthur","nederland","orange","lumberton","lake-charles","sulphur","moss-bluff","deridder","jennings"])}
<p class="small muted" style="margin-top:20px">We have one office, in Tomball, Texas. We don't have local offices in the communities listed; we travel to them.</p>"""),
 [("Do you charge for travel?", "Some locations carry a trip charge, and it's always shown on your quote before you book. Commercial projects are quoted with mobilization included."),
  ("Do you work outside these areas?", "For commercial installs, inspection programs, impact testing and litigation support, sometimes. Call and we'll tell you honestly."),
  ("Why a 337 phone number?", "337 is the Southwest Louisiana area code. It's our main business line for all areas.")],
 None))

AREA_PAGES.append(hub("/service-areas/southeast-texas/", "Southeast Texas Playground Installation, Inspections & Assembly | Golden Triangle",
 "Playground installation, CPSI inspections, HIC surface testing and equipment assembly in Southeast Texas: Beaumont, Port Arthur, Nederland, Port Neches, Groves, Orange, Bridge City, Vidor, Lumberton and Silsbee.",
 "Southeast Texas and the Golden Triangle", "Jefferson, Orange and Hardin counties are in our regular service area, with Jasper and Newton counties on scheduled trips.",
 [("/", "Home"), ("/service-areas/", "Service areas"), ("/service-areas/southeast-texas/", "Southeast Texas")],
 section(f"""<div class="cols"><div class="prose"><h2>Serving the Golden Triangle</h2>
<p>Beaumont, Port Arthur and Orange form the Golden Triangle, and Jefferson, Orange and Hardin counties make up the Beaumont-Port Arthur metro area (U.S. Office of Management and Budget, 2023). It's a region of school districts, refinery-town neighborhoods, churches and growing subdivisions, and of hurricanes and flooding.</p>
<p>We install backyard and commercial playgrounds, inspect and test them, and assemble outdoor and indoor equipment across the region. Every playground and playset is checked by owner Brennan Brooks, a Certified Playground Safety Inspector.</p>
<h2>Communities</h2>{city_links(["beaumont","port-arthur","nederland","orange","lumberton"])}
<h2>Gulf Coast conditions</h2><p>{HARVEY} The Texas Department of Insurance's windstorm map puts most of the area in its 110 to 130 mph design wind zones. That's why we plan drainage under playground pads, anchor every outdoor structure to the manufacturer's specifications and offer post-storm inspections.</p>
<p>Other communities we serve include China, Nome, Hamshire, Fannett, Sabine Pass, Mauriceville, Orangefield, Kountze, Sour Lake, and on scheduled trips Jasper, Buna, Kirbyville, Newton and Deweyville.</p>
</div>{aside_box("/instant-quote/", "Get a quote", [("/service-areas/","Service area map"),("/commercial/","School and city projects"),("/resources/gulf-coast-installation/","Guide: Gulf Coast installation")])}</div>""")
 + section(map_block(["48245", "48361", "48199"]), "dark blueprint", head=("Check your ZIP", "Southeast Texas coverage")),
 [("Do you have an office in Beaumont?", "No. Our office is in Tomball, and Southeast Texas is in our regular service area. We don't list addresses where we don't have an office."),
  ("Can school districts in Southeast Texas get inspection programs?", "Yes. See <a href='/commercial/'>commercial and public agency work</a> for multi-site programs and vendor paperwork.")],
 [{"@type": "AdministrativeArea", "name": n} for n in ("Jefferson County, TX", "Orange County, TX", "Hardin County, TX", "Jasper County, TX", "Newton County, TX")]))

AREA_PAGES.append(hub("/service-areas/southwest-louisiana/", "Southwest Louisiana Playground Installation, Inspections & Assembly | Lake Charles",
 "Playground installation, CPSI inspections, HIC surface testing and equipment assembly in Southwest Louisiana: Lake Charles, Sulphur, Westlake, Moss Bluff, DeRidder and Jennings.",
 "Southwest Louisiana", "Calcasieu Parish is in our regular service area, with Cameron, Beauregard, Jefferson Davis, Allen and Vernon parishes on scheduled trips.",
 [("/", "Home"), ("/service-areas/", "Service areas"), ("/service-areas/southwest-louisiana/", "Southwest Louisiana")],
 section(f"""<div class="cols"><div class="prose"><h2>Serving the Lake Charles area</h2>
<p>The Lake Charles metro area takes in Calcasieu, Cameron and Jefferson Davis parishes (U.S. Office of Management and Budget, 2023). We install, inspect and test playgrounds and assemble outdoor and indoor equipment across the region, with Calcasieu Parish on our regular schedule.</p>
<h2>Communities</h2>{city_links(["lake-charles","sulphur","moss-bluff","deridder","jennings"])}
<h2>After Laura and Delta</h2><p>{LAURA} Many playgrounds, fences and backyard structures in the region were replaced after those storms. New equipment deserves an install that holds up to the next one: anchoring to the manufacturer's specifications, good drainage and post-storm inspections.</p>
<p>Other communities we serve include Carlyss, Prien, Iowa, Vinton, DeQuincy, Starks, Hackberry, Cameron, Longville, Ragley, Welsh, Lake Arthur, Kinder, Oberlin and Leesville.</p>
</div>{aside_box("/instant-quote/", "Get a quote", [("/service-areas/","Service area map"),("/commercial/","School and parish projects"),("/services/playground-inspections/","Post-storm inspections")])}</div>""")
 + section(map_block(["22019", "22023", "22011", "22053"]), "dark blueprint", head=("Check your ZIP", "Southwest Louisiana coverage")),
 [("Are you licensed in Louisiana?", "Ask us about the work you need. Louisiana requires contractor licensing for some types and sizes of work; we'll tell you up front what applies to your project and won't take work we're not qualified to do."),
  ("Do you have a Louisiana office?", "No. Our office is in Tomball, Texas, and we travel to Southwest Louisiana.")],
 [{"@type": "AdministrativeArea", "name": n} for n in ("Calcasieu Parish, LA", "Cameron Parish, LA", "Beauregard Parish, LA", "Jefferson Davis Parish, LA", "Allen Parish, LA", "Vernon Parish, LA")]))

AREA_PAGES.append(hub("/service-areas/greater-houston/", "Greater Houston Playground Installation, Inspections & Assembly | Tomball, The Woodlands, Katy",
 "Playground installation, CPSI inspections, HIC surface testing and equipment assembly across Greater Houston from our Tomball base: Houston, Cypress, Spring, The Woodlands, Magnolia, Conroe, Katy and more.",
 "Greater Houston, from our Tomball base", "Our office is in Tomball, so Harris, Montgomery, Waller and Fort Bend counties are home territory.",
 [("/", "Home"), ("/service-areas/", "Service areas"), ("/service-areas/greater-houston/", "Greater Houston")],
 section(f"""<div class="cols"><div class="prose"><h2>Home territory</h2>
<p>Bluebonnet PlayGuard is based at 410 Chestnut Business Park Dr in Tomball. From here we serve Tomball, Magnolia, Cypress, Spring, Klein, The Woodlands, Conroe, Montgomery, Waller, Hockley, Katy, Houston, Humble, Kingwood, Sugar Land and Richmond regularly, and Pearland, League City, Galveston, Baytown, Mont Belvieu, Dayton and Liberty on scheduled trips.</p>
<h2>What we do here</h2>{tiles(SERVICES_LINKS)}
<h2>Houston-area conditions</h2><p>Expansive clay soil is common across the Houston area: it swells when wet and shrinks in drought. Footings set to the manufacturer's depth, compacted bases and good drainage keep playsets, gazebos and goals plumb over time.</p>
</div>{aside_box("/instant-quote/", "Get a quote", [("/service-areas/","Service area map"),("/commercial/","School and city projects")])}</div>""")
 + section(map_block(["48201", "48339", "48473", "48157"]), "dark blueprint", head=("Check your ZIP", "Greater Houston coverage")),
 [("Do you serve The Woodlands and Conroe?", "Yes. All of Montgomery County is in our regular service area."),
  ("Do you serve Katy and Sugar Land?", "Yes. Katy and Fort Bend County are in our regular service area.")],
 [{"@type": "AdministrativeArea", "name": n} for n in ("Harris County, TX", "Montgomery County, TX", "Waller County, TX", "Fort Bend County, TX")]))

AREA_PAGES += list(CITY.values())
