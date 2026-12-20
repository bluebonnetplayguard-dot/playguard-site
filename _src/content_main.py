import json
from lib import *
from icons import icon
from art import hero_svg, diagram_svg, DIAGRAM
from content_areas import map_block, zipbox, AREA_LISTS

def img(base, alt, sizes="(max-width:760px) 100vw, 60vw", w=1320, h=990, eager=False):
    """Responsive picture for /assets/work/<base>-{640,full}.webp/.jpg"""
    big = {"backyard-playset-install-tower": 1320, "backyard-playset-install-layout": 1275}[base]
    return (f'<picture><source type="image/webp" srcset="/assets/work/{base}-640.webp 640w, /assets/work/{base}-{big}.webp {big}w" sizes="{sizes}">'
            f'<img src="/assets/work/{base}-{big}.jpg" srcset="/assets/work/{base}-640.jpg 640w, /assets/work/{base}-{big}.jpg {big}w" sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}" {"" if eager else "loading=\"lazy\""} decoding="async"></picture>')

OWNER_IMG = ('<picture><source type="image/webp" srcset="/assets/brennan-brooks-cpsi-560.webp 560w, /assets/brennan-brooks-cpsi-800.webp 800w, /assets/brennan-brooks-cpsi-1200.webp 1200w" sizes="(max-width:860px) 90vw, 40vw">'
             '<img src="/assets/brennan-brooks-cpsi-800.jpg" alt="Brennan Brooks, Certified Playground Safety Inspector, reviewing an inspection checklist at a public playground" width="800" height="420" loading="lazy" decoding="async"></picture>')

QUOTE = "If I would not allow my own children to use the equipment, then my company's name is not going on the installation."
TOWER = "Backyard playset installation: the tower is up and the roof gable trim is being assembled on the ground."
LAYOUT = "Backyard playset installation: laying out and checking every part before assembly starts."

def pledge(dark=True):
    words = "".join(f'<span class="w">{w}</span> ' for w in QUOTE.split())
    return f"""<section class="sec pledge {'dark blueprint' if dark else ''}"><div class="wrap">
<div class="pledge-photo" data-reveal="left">{OWNER_IMG}<div class="badge"><b>Brennan Brooks</b>Owner and Certified Playground Safety Inspector</div></div>
<figure data-reveal="right" style="margin:0"><span class="eyebrow on-dark">Our standard</span>
<blockquote><span class="q">“</span>{words}<span class="q">”</span></blockquote>
<figcaption><span><b>Brennan Brooks</b>Owner &amp; Certified Playground Safety Inspector, Bluebonnet PlayGuard LLC</span></figcaption>
<p class="note">It's the test every job has to pass before we leave. It sits on top of the manufacturer's instructions and the safety guidelines, never in place of them.</p></figure>
</div></section>"""

def final_cta():
    return f"""<section class="sec cta-final dark blueprint"><div class="wrap">
<span class="eyebrow on-dark">Let's talk about your project</span><h2>Built for play. Installed for safety.</h2>
<p class="lead">Tell us what you're installing, inspecting or testing. A real person reviews every request, usually within one business day.</p>
<div class="btn-row">{btn(sms(), "Text for a quote", "", "chat")}{btn("/instant-quote/", "Request an estimate", "btn-ghost on-dark")}{btn(CALL, f"Call {TELD}", "btn-ghost on-dark", "phone")}</div>
<div class="cta-choices">
<a href="/instant-quote/"><b>Homeowners</b><span>Playsets, gazebos, goals, trampolines and more.</span></a>
<a href="/commercial/#inquiry"><b>Schools, cities and contractors</b><span>Installations, bids and subcontract pricing.</span></a>
<a href="/contact/?type=inspection#inquiry"><b>Inspections and testing</b><span>CPSI inspections and HIC surface testing.</span></a></div>
</div></section>"""

# ---------------- HOME ----------------
SEL = [
 ("tab-play", "slide", "Playground installation", "Commercial and backyard", [
   ("/services/playground-installation/", "slide", "Commercial playgrounds", "Schools, parks, churches, daycares, HOAs."),
   ("/services/playset-assembly/", "playset", "Backyard playsets", "Wood and metal sets, any store or brand."),
   ("/services/playground-surfacing/", "layers", "Protective surfacing", "Wood fiber, rubber, poured rubber, tiles, turf."),
   ("/services/playground-repairs/", "wrench", "Repairs and removal", "Close out findings, relocate, replace.")],
   "From a single backyard swing set to a full school playground, every installation is built to the manufacturer's instructions and checked by a Certified Playground Safety Inspector."),
 ("tab-safe", "shield", "Safety and testing", "Inspections, HIC, ADA", [
   ("/services/playground-inspections/", "clipboard", "CPSI inspections", "Audits, annual and post-storm checks."),
   ("/services/hic-impact-testing/", "drop", "HIC impact testing", "ASTM F1292 limits, F3313 field method."),
   ("/services/ada-compliance/", "access", "ADA play-area review", "2010 ADA Standards and ASTM F1951."),
   ("/services/expert-witness/", "scale", "Litigation support", "Independent inspections and reports.")],
   "Independent inspections and surfacing tests with a written report that cites the guideline behind every finding."),
 ("tab-out", "gazebo", "Outdoor structures", "Gazebos, pergolas, sheds", [
   ("/services/gazebo-assembly/", "gazebo", "Gazebos and pergolas", "Hardtop and soft-top kits, anchored."),
   ("/services/shed-assembly/", "shed", "Sheds and greenhouses", "Resin, metal and wood kits."),
   ("/retailer-installation/", "box", "Bought it at a store?", "Independent installs for any retailer."),
   ("/resources/gulf-coast-installation/", "wind", "Built for Gulf Coast wind", "Guide: anchoring and drainage.")],
   "Warehouse-club and home-store kits are big sails in a storm. We assemble them square and anchor them the way the manufacturer specifies."),
 ("tab-sport", "hoop", "Sports and fitness", "Goals, trampolines, gyms", [
   ("/services/basketball-goal-installation/", "hoop", "Basketball goals", "In-ground goals set in concrete."),
   ("/services/trampoline-assembly/", "tramp", "Trampolines", "With enclosure and wind anchors."),
   ("/services/fitness-equipment-assembly/", "dumbbell", "Fitness equipment", "Treadmills, racks, home gyms."),
   ("/services/furniture-assembly/", "chair", "Furniture", "Home, office, patio, commercial.")],
   "In-ground basketball goals, trampolines and home gyms, assembled to the instructions, leveled and anchored."),
 ("tab-com", "building", "Commercial and partners", "Bids, subcontracts, programs", [
   ("/commercial/", "building", "Commercial installation", "Bids, subcontracts and proposals."),
   ("/commercial/capabilities/", "doc", "Capabilities statement", "One page for procurement files."),
   ("/partners/", "handshake", "Retailers and manufacturers", "Regional installation coverage."),
   ("/service-areas/", "map", "Service area", "Greater Houston, SETX, SWLA.")],
   "Independent school districts, cities, parishes, general contractors and manufacturers: one crew for installation, inspection and documentation."),
]

def selector():
    tabs, panels = [], []
    for n, (tid, ic, t, s, items, blurb) in enumerate(SEL):
        on = n == 0
        tabs.append(f'<button role="tab" id="{tid}" aria-controls="{tid}-p" aria-selected="{str(on).lower()}" tabindex="{0 if on else -1}"><span class="ico">{icon(ic)}</span><span><b>{t}</b><span>{s}</span></span></button>')
        lis = "".join(f'<li><a href="{h}"><span class="ico">{icon(i)}</span><span><b>{tt}</b><span>{x}</span></span></a></li>' for h, i, tt, x in items)
        panels.append(f'<div class="sel-panel" role="tabpanel" id="{tid}-p" aria-labelledby="{tid}"{"" if on else " hidden"}><div class="panel-in"><h3>{t}</h3><p class="muted">{blurb}</p><ul class="svc-list">{lis}</ul></div></div>')
    return f'<div class="selector" data-reveal><div class="sel-tabs" role="tablist" aria-label="Service categories" aria-orientation="vertical">{"".join(tabs)}</div><div>{"".join(panels)}</div></div>'

PATHS = [("home", "Homeowners", "/services/playset-assembly/", "Playsets, gazebos, goals and trampolines."),
         ("school", "Schools and ISDs", "/commercial/#schools", "Campus playgrounds and inspection programs."),
         ("cityhall", "Cities and parishes", "/commercial/#public", "Park playgrounds, bids and vendor files."),
         ("park", "Parks and recreation", "/commercial/#public", "Installs, renovations, annual inspections."),
         ("hoa", "HOAs and apartments", "/services/playground-installation/", "Amenity playgrounds and safety checks."),
         ("blocks", "Daycares", "/services/playground-inspections/", "Licensing-ready playground reviews."),
         ("church", "Churches", "/services/playground-installation/", "Outdoor and indoor play areas."),
         ("building", "Developers", "/commercial/", "New-community amenity installs."),
         ("hardhat", "General contractors", "/commercial/#inquiry", "Invite us to bid or request sub pricing."),
         ("factory", "Manufacturers and dealers", "/partners/", "Regional installation coverage."),
         ("spark", "Indoor play facilities", "/services/playground-installation/", "Indoor equipment and flooring."),
         ("clipboard", "Property managers", "/services/playground-inspections/", "Multi-site inspection programs.")]

PROCESS = [("chat", "Consultation", "Tell us the site, the equipment and the goal."), ("search", "Site evaluation", "Access, ground, utilities, drainage, use zones."),
           ("doc", "Planning", "Scope, schedule and a written quote."), ("ruler", "Site preparation", "Locates called in, grading and base."),
           ("build_", "Installation", "Footings and assembly to the manufacturer's instructions."), ("layers", "Surfacing", "Depth or thickness for the fall height."),
           ("shield", "Inspection and closeout", "CPSI-led check, photos and documents.")]

def process():
    lis = "".join(f'<li style="--i:{n}"><span class="dot">{icon("playset" if ic=="build_" else ic)}</span><div><span class="num">STEP {n+1:02d}</span><b>{t}</b><p>{x}</p></div></li>' for n, (ic, t, x) in enumerate(PROCESS))
    return f'<ol class="process"><span class="bar" aria-hidden="true"></span>{lis}</ol>'

def diagram():
    chips = "".join(f'<button type="button" data-key="{k}" aria-pressed="false">{n+1}. {v["title"]}</button>' for n, (k, v) in enumerate(DIAGRAM.items()))
    first = DIAGRAM["surfacing"]
    return f"""<div class="diagram" data-diagram data-reveal>
<div><div class="diagram-stage"><div class="diagram-toggle" role="group" aria-label="Diagram view"><button type="button" data-view="plan" aria-pressed="true">Above ground</button><button type="button" data-view="section" aria-pressed="false">Cross-section</button></div>
{diagram_svg()}<span class="diagram-note">Conceptual illustration, not an engineered plan</span></div>
<div class="diagram-chips">{chips}</div></div>
<div class="diagram-info" aria-live="polite"><span class="tag">Choose a numbered point</span><h3>How a safe playground goes together</h3><p>Select any numbered point on the drawing, or a button below it, to see what we check and why. Switch to <b>Cross-section</b> to see what's under the surface.</p>
<ul class="facts"><li>{icon("check")}<span>Based on the CPSC Public Playground Safety Handbook, ASTM standards and manufacturer instructions.</span></li><li>{icon("check")}<span>Every point here is part of our installation closeout and our inspections.</span></li></ul><p class="src">Illustration is conceptual. Your manufacturer's instructions govern your equipment.</p></div>
</div><script type="application/json" id="diagram-data">{json.dumps(DIAGRAM)}</script>"""

def home():
    trust = [("badge", "CPSI certified", "Certified Playground Safety Inspector"), ("search", "NRPA registry", "Listed on the national CPSI registry"),
             ("star", "BBB Accredited", "Better Business Bureau"), ("map", "TX and LA", "Houston, SETX and SWLA"), ("doc", "Written closeout", "Photos and documentation")]
    trust_html = "".join(f'<li>{icon(i)}<span><b>{t}</b><span>{x}</span></span></li>' for i, t, x in trust)
    paths = "".join(f'<a class="path" href="{h}" data-reveal style="--rd:{(n%4)*0.06:.2f}s">{icon(i)}<b>{t}</b><span>{x}</span></a>' for n, (i, t, h, x) in enumerate(PATHS))
    body = f"""
<section class="hero blueprint"><div class="hero-glow"></div><div class="wrap">
<div><span class="eyebrow on-dark">Playground installation · Safety inspections · Assembly</span>
<h1><span class="line"><span>Built for play.</span></span><span class="line"><span>Installed for safety.</span></span></h1>
<p class="lead">Professional playground installation, CPSI safety inspections, protective surfacing and equipment assembly for families, schools, communities and commercial facilities across Greater Houston, Southeast Texas and Southwest Louisiana.</p>
<div class="btn-row">{btn("/instant-quote/", "Request a project estimate")}{btn("#services", "Explore our services", "btn-ghost on-dark", "chev")}</div>
<div class="hero-meta"><span>{icon("clipboard")}<a href="/services/playground-inspections/" style="color:inherit">Schedule a safety inspection</a></span><span>{icon("chat")}<a href="{sms()}" style="color:inherit">Text {TELD}</a></span><span>{icon("phone")}<a href="{CALL}" style="color:inherit">Call</a></span></div></div>
<div class="hero-art">{hero_svg()}</div></div>
<div class="hero-scroll" aria-hidden="true">Scroll<i></i></div></section>
<section class="trust" aria-label="Credentials"><div class="wrap"><ul>{trust_html}</ul></div></section>
{section(selector(), "", "services", ("What we do", "What are you installing, inspecting or testing?", "Choose a category. Every job, from a flat-pack desk to a school playground, gets the same care and a final check before we leave."))}
<section class="sec dark blueprint" id="who"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Who we serve</span><h2>One crew for every kind of customer</h2><p class="lead">Pick your path. Each one leads to the details that matter to you.</p></div>
<div class="paths">{paths}</div></div></section>
{section(process(), "", "process", ("How it works", "From first call to final inspection", "Seven steps on a commercial playground. Backyard installs use the same order, just faster."))}
<section class="sec dark" id="safety"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Interactive safety guide</span><h2>See what makes a playground safe</h2><p class="lead">Most of what protects a child is invisible once the job is done: the use zone, the footings, the surfacing depth, the drainage. Explore it here.</p></div>
{diagram()}
<div class="stats" style="margin-top:56px">
<div class="stat"><b><span data-count="6">6</span><small>FT</small></b><span>minimum use zone around public equipment</span><cite>CPSC Public Playground Safety Handbook</cite></div>
<div class="stat"><b><span data-count="1000" data-format="comma">1,000</span></b><span>HIC limit for playground surfacing at the fall height</span><cite>ASTM F1292</cite></div>
<div class="stat"><b><span data-count="25">25</span><small>%</small></b><span>how much loose fill compresses over time, at least</span><cite>CPSC Public Playground Safety Handbook</cite></div>
<div class="stat"><b><span data-count="3">3</span><small>YR</small></b><span>CPSI recertification cycle</span><cite>National Recreation and Park Association</cite></div>
</div></div></section>
<section class="sec" id="work"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Recent work</span><h2>From the job site</h2><p class="lead">Photos from our own jobs. More projects are added as they're finished.</p></div>
<div class="split"><div data-reveal="left"><div class="compare" aria-label="Before and during: parts laid out, then the tower assembled">{img("backyard-playset-install-layout", LAYOUT, eager=False).replace("<img ", "<img class=\"before\" ")}<div class="after" style="position:absolute;inset:0">{img("backyard-playset-install-tower", TOWER)}</div><span class="lbl l">Parts laid out</span><span class="lbl r">Tower up</span><span class="handle"></span><input type="range" min="0" max="100" value="50" aria-label="Slide to compare the two stages of the installation"></div></div>
<div data-reveal="right"><h3>Every part counted before the first bolt</h3><p class="muted">On this backyard install we laid out and checked every part against the manufacturer's list before assembly started, kept the structure square and level as it went up, and finished with a safety check of openings, hardware and the space around the swings and slide.</p>
{checks(["Parts inventory before assembly", "Square, plumb and level as it goes up", "Anchored to the manufacturer's specifications", "CPSI-led safety check at completion"])}{tlink("/projects/", "See the project gallery")}</div></div></div></section>
{pledge()}
<section class="sec" id="area"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Service area</span><h2>Along I-10, from Houston to Lake Charles</h2><p class="lead">Based in Tomball. Regular service across Greater Houston, the Golden Triangle and Calcasieu Parish, with scheduled trips to the counties and parishes around them.</p></div>
<div class="dark" style="border-radius:22px;padding:clamp(14px,2vw,22px)">{map_block(side=zipbox(AREA_LISTS.replace('class="area-lists"','class="area-lists" style="color:#4a5672"')))}</div>
<p style="margin-top:18px">{tlink("/service-areas/", "All service areas and community pages")}</p></div></section>
<div class="dark marquee" aria-hidden="true"><div>{("<span>Playsets</span><em>✦</em><span>Commercial playgrounds</span><em>✦</em><span>CPSI inspections</span><em>✦</em><span>HIC testing</span><em>✦</em><span>Gazebos</span><em>✦</em><span>Basketball goals</span><em>✦</em><span>Trampolines</span><em>✦</em><span>Fitness equipment</span><em>✦</em>")*2}</div></div>
{final_cta()}"""
    faqs = [("Who installs playgrounds in Southeast Texas and Southwest Louisiana?", "Bluebonnet PlayGuard LLC, based in Tomball, Texas, installs commercial and backyard playgrounds across Greater Houston, Southeast Texas (Beaumont, Port Arthur, Orange) and Southwest Louisiana (Lake Charles, Sulphur, Moss Bluff). Owner Brennan Brooks is a Certified Playground Safety Inspector."),
            ("Can you assemble equipment I bought at a store or online?", "Yes. We assemble playsets, gazebos, sheds, basketball goals, trampolines, fitness equipment and furniture from any retailer or website. We're an independent installer, not part of any store's own program."),
            ("Do you do playground safety inspections?", "Yes. CPSI inspections and audits to the CPSC Public Playground Safety Handbook and ASTM F1487, and field impact testing of surfacing against ASTM F1292.")]
    body = body.replace(final_cta(), section(faq_html(faqs), "cream", head=("Quick answers", "Common questions")) + final_cta())
    return dict(path="/", title="Playground Installation, CPSI Inspections & Equipment Assembly | Houston, SETX, SWLA",
                desc="Bluebonnet PlayGuard installs commercial and backyard playgrounds, performs CPSI playground safety inspections and HIC surface testing, and assembles playsets, gazebos, basketball goals and more across Greater Houston, Southeast Texas and Southwest Louisiana.",
                body=body, home=True, schema=[faq_schema(faqs)], crumbs=None, group="home")

# ---------------- SERVICES HUB ----------------
def services_hub():
    play = [("/services/playground-installation/", "slide", "Playground installation", "Commercial and residential playgrounds."),
            ("/services/playground-inspections/", "clipboard", "Safety inspections", "CPSI audits, annual and post-storm."),
            ("/services/hic-impact-testing/", "drop", "HIC impact testing", "Field tests against ASTM F1292."),
            ("/services/playground-surfacing/", "layers", "Playground surfacing", "EWF, rubber, poured rubber, tiles, turf."),
            ("/services/playground-repairs/", "wrench", "Repairs, removal, relocation", "Close out findings, move, replace."),
            ("/services/ada-compliance/", "access", "ADA play-area review", "2010 ADA Standards, ASTM F1951."),
            ("/services/expert-witness/", "scale", "Litigation support", "Independent inspections and reports.")]
    asm = [("/services/playset-assembly/", "playset", "Playsets and swing sets", "Any store, any brand, CPSI-checked."),
           ("/services/gazebo-assembly/", "gazebo", "Gazebos and pergolas", "Kits anchored for Gulf Coast wind."),
           ("/services/shed-assembly/", "shed", "Sheds and greenhouses", "Square on a level base."),
           ("/services/basketball-goal-installation/", "hoop", "Basketball goals", "In-ground, portable, wall-mount."),
           ("/services/trampoline-assembly/", "tramp", "Trampolines", "Enclosure and wind anchors."),
           ("/services/fitness-equipment-assembly/", "dumbbell", "Fitness equipment", "Home gyms and commercial rooms."),
           ("/services/furniture-assembly/", "chair", "Furniture", "Home, office, patio, commercial.")]
    body = (section(tiles(play), "", head=("Playground services", "Playground installation, safety and testing", "Our specialty: playgrounds built, inspected and tested by a certified inspector."))
            + section(tiles(asm), "cream", head=("Assembly and installation", "Equipment assembly, done like it matters", "Outdoor structures, sports and fitness equipment and furniture, bought anywhere."))
            + section(tiles([("/commercial/", "building", "Commercial and contractor work", "Bids, subcontracts, proposals."), ("/partners/", "handshake", "Retailer and manufacturer partners", "Regional installation coverage."), ("/retailer-installation/", "box", "Bought it at a store?", "Independent installs for any retailer.")]), "", head=("Business customers", "Commercial, retail and manufacturer work"))
            + final_cta())
    return dict(path="/services/", title="Services: Playground Installation, Inspections, HIC Testing & Assembly | Bluebonnet PlayGuard",
                desc="All services: commercial and residential playground installation, CPSI safety inspections, ASTM F1292 impact testing, surfacing, repairs, litigation support, and assembly of playsets, gazebos, sheds, basketball goals, trampolines, fitness equipment and furniture.",
                h1="Everything we install, inspect and test", lead="Playground services led by a Certified Playground Safety Inspector, plus professional assembly and installation for homes and businesses.",
                art="build", crumbs=[("/", "Home"), ("/services/", "Services")], body=body, group="play", hero_cta=("/instant-quote/", "Request a quote"))

# ---------------- COMMERCIAL ----------------
def commercial_form():
    return f"""<form class="form" data-lead="commercial" data-subject="Commercial project inquiry" data-mailto="{CFG.get('email_sales', EMAIL)}" data-tel="{TEL}" data-tel-display="{TELD}" data-endpoint="{CFG.get('form_endpoint','')}" id="inquiry-form">
<div class="full"><label>I'd like to</label><div class="choice-grid">
{"".join(f'<label><input type="radio" name="Request" value="{v}" {"required" if n==0 else ""}>{icon(i)}{v}</label>' for n,(i,v) in enumerate([("doc","Invite you to bid"),("hardhat","Get subcontractor pricing"),("clipboard","Request qualifications"),("building","Request an installation proposal"),("handshake","Discuss a manufacturer partnership"),("cityhall","Vendor registration")]))}</div></div>
<div><label for="c-name">Name</label><input id="c-name" name="Name" required autocomplete="name"><p class="err">Please enter your name.</p></div>
<div><label for="c-org">Organization</label><input id="c-org" name="Organization" required autocomplete="organization"><p class="err">Please enter your organization.</p></div>
<div><label for="c-email">Email</label><input id="c-email" type="email" name="Email" required autocomplete="email"><p class="err">Please enter a valid email.</p></div>
<div><label for="c-phone">Phone</label><input id="c-phone" type="tel" name="Phone" autocomplete="tel"></div>
<div><label for="c-loc">Project location (city, county or parish)</label><input id="c-loc" name="Project location" required><p class="err">Please enter the location.</p></div>
<div><label for="c-type">Project type</label><select id="c-type" name="Project type"><option>School playground</option><option>Park or municipal playground</option><option>HOA or apartment amenity</option><option>Church or daycare</option><option>Indoor play area</option><option>Outdoor fitness or site amenities</option><option>Shade structure</option><option>Inspection program or impact testing</option><option>Other</option></select></div>
<div><label for="c-mfr">Equipment manufacturer <span class="opt">(if known)</span></label><input id="c-mfr" name="Equipment manufacturer"></div>
<div><label for="c-sched">Estimated schedule</label><input id="c-sched" name="Estimated schedule" placeholder="e.g., install in March"></div>
<div><label for="c-bid">Bid deadline <span class="opt">(if any)</span></label><input id="c-bid" type="date" name="Bid deadline"></div>
<div><label for="c-proc">Procurement method</label><select id="c-proc" name="Procurement method"><option>Not sure yet</option><option>Formal bid or RFP</option><option>Cooperative purchasing contract</option><option>Direct quote</option><option>Subcontract to a GC</option></select></div>
<div class="full"><label for="c-scope">Scope of work</label><textarea id="c-scope" name="Scope of work" required placeholder="Equipment, surfacing, demolition, site prep, number of sites..."></textarea><p class="err">Please describe the scope.</p></div>
<div class="full callout" style="margin:0"><b>Drawings, specs and equipment lists:</b> after you send this form, reply to our email with the files attached, or send them to <a href="mailto:{EMAIL}">{EMAIL}</a>. We don't collect files through the website so your documents stay in your control.</div>
<div class="hp" aria-hidden="true"><label>Leave blank<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
<div class="actions"><button class="btn btn-navy" type="submit">Send project inquiry{icon("arrow")}</button><span class="small muted">Or <a href="{sms()}">text</a> or <a href="{CALL}">call</a> {TELD}</span></div>
<div class="form-msg" role="status" aria-live="polite"></div>
<p class="fine">We use your details only to respond to this inquiry. See our <a href="/privacy/">privacy notice</a>.</p></form>"""

def commercial():
    body = f"""<section class="sec"><div class="wrap cols"><div class="prose">
<h2>An installation partner that also inspects</h2>
<p>Bluebonnet PlayGuard installs commercial playground and recreation equipment for independent school districts, cities, counties, parishes, parks departments, developers, property managers and general contractors across Greater Houston, Southeast Texas and Southwest Louisiana.</p>
<p>The difference is the closeout. Owner Brennan Brooks is a Certified Playground Safety Inspector, so the same company that builds your playground checks it against the CPSC Handbook and ASTM F1487 before it opens, and can field-test the surfacing against ASTM F1292.</p>
<h2 id="scope">Commercial scope</h2>
{checks(["Playground equipment installation from manufacturer drawings and instructions", "Demolition and removal of existing equipment and footings", "Site preparation, base and drainage for surfacing", "Engineered wood fiber, rubber mulch, poured-in-place rubber, tiles and turf systems", "Shade structures, site amenities, outdoor fitness equipment and benches (to the manufacturer's instructions)", "Post-installation CPSI inspection and documentation; ASTM F1292 field testing", "Multi-site annual inspection programs"])}
<h2 id="schools">School districts and private schools</h2>
<p>We install, inspect and test campus playgrounds and early-childhood play areas, and can build inspection programs across every campus in a district. Texas law limits public spending on playground equipment that doesn't meet ASTM standards (Health and Safety Code 756.061); our inspections reference the current CPSC Handbook and ASTM editions and note what applied at installation.</p>
<h2 id="public">Cities, counties, parishes and parks departments</h2>
<p>Park playground installations and renovations, replacement planning, annual inspections and post-storm inspections. We'll complete vendor registration paperwork for your agency and respond to bids and requests for quotes where our qualifications fit.</p>
<h2>General contractors, architects and landscape architects</h2>
<p>Invite us to bid playground and amenity scopes, or request subcontractor pricing from your drawings. We coordinate with your schedule, superintendent and inspections.</p>
<h2>Manufacturers and dealers</h2>
<p>Need installation coverage along I-10 between Houston and Lake Charles? See <a href="/partners/">partnerships</a>. We don't claim any manufacturer authorization we haven't been given.</p>
<h2>Qualifications on request</h2>
<p>Ask for our capabilities statement, certificate of insurance, W-9 and CPSI certificate when you invite us to bid. {tlink("/commercial/capabilities/", "View the capabilities statement")}</p>
</div>{aside_box("#inquiry", "Start an inquiry", [("/commercial/capabilities/", "Capabilities statement"), ("/services/playground-inspections/", "Inspection programs"), ("/services/hic-impact-testing/", "HIC impact testing"), ("/service-areas/", "Service area")])}</div></section>
{process_section_light()}
<section class="sec cream" id="inquiry"><div class="wrap narrow"><div class="sec-head" data-reveal><span class="eyebrow">Commercial inquiry</span><h2>Tell us about the project</h2><p class="lead">Bids, subcontract pricing, proposals, qualifications or vendor paperwork. A person reviews every inquiry.</p></div>{commercial_form()}</div></section>"""
    faqs = [("Do you work as a subcontractor?", "Yes. General contractors can invite us to bid playground, surfacing and amenity scopes, or request subcontractor pricing from drawings."),
            ("Can you provide a certificate of insurance?", "Yes, on request when you invite us to bid or issue a purchase order."),
            ("Do you sell playground equipment?", "No. We install, inspect and test. You buy equipment from the manufacturer, a dealer or a cooperative contract, and we install it.")]
    body += section(faq_html(faqs), "", head=("Questions", "Commercial questions"))
    return dict(path="/commercial/", title="Commercial Playground Installation & Contractor Partnerships | TX & LA",
                desc="Commercial playground installation and contractor partnerships for school districts, cities, parishes, parks, developers, general contractors and manufacturers in Greater Houston, Southeast Texas and Southwest Louisiana. Invite us to bid or request subcontractor pricing.",
                h1="Commercial Playground Installation & Contractor Partnerships", lead="Installation, inspection and documentation from one crew, for public agencies, schools, developers, general contractors and manufacturers.",
                art="commercial", crumbs=[("/", "Home"), ("/commercial/", "Commercial")], body=body, group="com",
                schema=[service_schema("Commercial playground installation", "Commercial playground installation and subcontracting", "/commercial/"), faq_schema(faqs)], hero_cta=("#inquiry", "Start an inquiry"))

def process_section_light():
    return section(process(), "", head=("How it works", "Our commercial process"))

def capabilities():
    body = f"""<section class="sec"><div class="wrap narrow"><div class="prose" id="capstmt">
<div style="display:flex;gap:16px;align-items:center;margin-bottom:20px"><img src="/assets/logo-mark.png" alt="" width="64" height="64"><div><b style="font-family:var(--display);font-size:1.4rem;color:var(--navy)">{NAME}</b><br><span class="muted">Capabilities statement · {CFG['city']}, {CFG['state']}</span></div></div>
<table><tbody>
<tr><th>Company</th><td>{NAME}, a Texas limited liability company. Office: {ADDR}.</td></tr>
<tr><th>Contact</th><td>{CFG['owner_name']}, Owner · {TELD} · <a href="mailto:{EMAIL}">{EMAIL}</a> · {SITE.replace('https://','')}</td></tr>
<tr><th>Core capabilities</th><td>Commercial and residential playground equipment installation; playground demolition and removal; protective surfacing installation (engineered wood fiber, rubber mulch, poured-in-place rubber, rubber tiles, turf systems); CPSI playground safety inspections and audits; ASTM F1292 field impact testing (ASTM F3313 method); ADA play-area review; equipment assembly (outdoor structures, sports and fitness equipment, furniture).</td></tr>
<tr><th>Credentials</th><td>Certified Playground Safety Inspector (CPSI), National Recreation and Park Association; listed on the NRPA national CPSI registry. BBB Accredited Business.</td></tr>
<tr><th>Standards</th><td>CPSC Public Playground Safety Handbook; ASTM F1487, F1292, F3313, F1951, F2075, F2223, F1148; 2010 ADA Standards for Accessible Design (sections 240, 1008); manufacturer installation instructions.</td></tr>
<tr><th>Service area</th><td>Greater Houston (Harris, Montgomery, Waller, Fort Bend counties); Southeast Texas (Jefferson, Orange, Hardin counties; Jasper and Newton by schedule); Southwest Louisiana (Calcasieu Parish; Cameron, Beauregard, Jefferson Davis, Allen and Vernon parishes by schedule).</td></tr>
<tr><th>Customers served</th><td>School districts and schools, cities, counties, parishes and park departments, HOAs and apartment communities, churches, daycares, property managers, general contractors, manufacturers and dealers, homeowners.</td></tr>
<tr><th>Differentiator</th><td>The installer is the inspector: every installation closes with a CPSI-led inspection and documentation.</td></tr>
<tr><th>Available on request</th><td>Certificate of insurance, W-9, CPSI certificate. Registration codes (UEI, CAGE, NAICS) and HUB status: to be added once confirmed.</td></tr>
</tbody></table>
<div class="btn-row no-print"><button class="btn btn-navy" onclick="window.print()" type="button">Print or save as PDF{icon("doc")}</button>{btn("/commercial/#inquiry", "Invite us to bid", "btn-ghost")}</div>
</div></div></section>"""
    return dict(path="/commercial/capabilities/", title="Capabilities Statement | Bluebonnet PlayGuard LLC",
                desc="Capabilities statement for Bluebonnet PlayGuard LLC: playground installation, CPSI inspections, ASTM F1292 impact testing, surfacing and equipment assembly in Greater Houston, Southeast Texas and Southwest Louisiana.",
                h1="Capabilities statement", lead="One page for procurement files and bid packages. Print it or save it as a PDF from your browser.",
                art="doc" if False else "commercial", crumbs=[("/", "Home"), ("/commercial/", "Commercial"), ("/commercial/capabilities/", "Capabilities")], body=body, group="com", hero_cta=("/commercial/#inquiry", "Invite us to bid"))

def partners():
    body = f"""<section class="sec"><div class="wrap cols"><div class="prose">
<h2>Regional installation coverage along I-10</h2>
<p>Retailers, manufacturers, distributors and national installation networks need dependable local crews. We cover Greater Houston, Southeast Texas and Southwest Louisiana from our Tomball base, for residential and commercial assembly and installation.</p>
<h2>What partners get</h2>
{features([("shield","A certified inspector on staff","Playground and playset installs close with a CPSI-led safety check."),("camera","Completion documentation","Photos of the finished install and any issues, for your records and your customer."),("calendar","Clear scheduling","Customer contact, appointment windows and status updates you can rely on.")])}
<h2 style="margin-top:2em">Ways to work together</h2>
{checks(["<b>Retailers:</b> local fulfillment for products sold with or without installation.","<b>Manufacturers and dealers:</b> regional installer coverage for direct-to-consumer and commercial orders, warranty and replacement-part visits.","<b>National installation networks:</b> subcontracted jobs in our service area.","<b>White-label installs:</b> we perform the work under your program's standards, by written agreement."])}
<h2>What we need from you</h2>
<p>Your program requirements: insurance limits, background checks, documentation, service-level expectations and payment terms. We'll tell you plainly whether we meet them today.</p>
{callout("No claimed partnerships.", "We don't display retailer or manufacturer logos or say we're authorized by any company unless we have that company's written permission.")}
</div>{aside_box("/contact/?type=partner#inquiry", "Start a partnership conversation", [("/commercial/","Commercial installation"),("/commercial/capabilities/","Capabilities statement"),("/service-areas/","Service area map")])}</div></section>"""
    return dict(path="/partners/", title="Retailer & Manufacturer Installation Partnerships | Houston, SETX, SWLA",
                desc="Regional assembly and installation coverage for retailers, manufacturers, dealers and installation networks in Greater Houston, Southeast Texas and Southwest Louisiana.",
                h1="Installation partner for retailers and manufacturers", lead="Local crews for the products you sell: playsets, outdoor structures, sports and fitness equipment, furniture and commercial playgrounds.",
                art="people", crumbs=[("/", "Home"), ("/partners/", "Partnerships")], body=body, group="com", hero_cta=("/contact/?type=partner#inquiry", "Start a conversation"))

def retailer():
    body = f"""<section class="sec"><div class="wrap cols"><div class="prose">
<h2>Bought it anywhere? We'll put it together.</h2>
<p>Most of what we assemble was bought at a big-box home store, a warehouse club, a sporting-goods store or online. Tell us where you bought it and the model, and we'll quote the install.</p>
<h2>Where customers usually buy</h2>
<table><thead><tr><th>Store type</th><th>What we often install from them</th></tr></thead><tbody>
<tr><td>Home-improvement stores</td><td>Playsets, swing sets, gazebos, pergolas, sheds, storage, shelving</td></tr>
<tr><td>Warehouse clubs</td><td>Wooden playsets, hardtop gazebos, sheds, trampolines, basketball goals</td></tr>
<tr><td>Sporting-goods stores</td><td>Basketball goals, trampolines, fitness equipment, batting cages</td></tr>
<tr><td>Online sellers</td><td>Furniture, fitness equipment, playsets, gazebo and pergola kits</td></tr>
<tr><td>Farm and ranch stores</td><td>Sheds, outdoor structures, playsets</td></tr>
</tbody></table>
{callout("Independent installer.", "We aren't part of any retailer's own installation program and aren't affiliated with any store unless we say so on this site. Store names are used only so you can tell us where your equipment came from.")}
<h2>Before you book</h2>
{steps([("Find the model number.","It's on the box label, the receipt or the order email."),("Keep the boxes closed.","We inventory parts on site, so missing pieces are found right away."),("Check the spot.","Level ground and room around the item. Tell us about slopes, trees and buried lines.")])}
<h2>Popular installs</h2>
{tiles([("/services/playset-assembly/","playset","Playsets and swing sets","Wood and metal."),("/services/gazebo-assembly/","gazebo","Gazebos and pergolas","Hardtop and soft-top."),("/services/shed-assembly/","shed","Sheds","Resin, metal, wood."),("/services/basketball-goal-installation/","hoop","Basketball goals","In-ground and portable."),("/services/trampoline-assembly/","tramp","Trampolines","With anchors."),("/services/fitness-equipment-assembly/","dumbbell","Fitness equipment","Home and commercial."),("/services/furniture-assembly/","chair","Furniture","Any brand.")])}
</div>{aside_box("/instant-quote/", "Get an installation quote", [("/service-areas/","Check your ZIP"),("/partners/","For retailers and manufacturers")])}</div></section>"""
    faqs = [("Can you install something I bought online?", "Yes. Online orders are some of our most common jobs. Send the seller, brand and model."),
            ("What if the store offers its own installation?", "That's your choice. Ours is an independent service you book directly with us, with a certified inspector checking every playset."),
            ("What if parts are missing or damaged?", "We find out during the parts inventory, help you request replacements from the manufacturer, and come back to finish.")]
    body += section(faq_html(faqs), "cream", head=("Questions", "Retail purchase questions"))
    return dict(path="/retailer-installation/", title="Installation for Equipment Bought at Any Store or Online | SETX, SWLA, Houston",
                desc="Independent assembly and installation for playsets, gazebos, sheds, basketball goals, trampolines, fitness equipment and furniture bought at home-improvement stores, warehouse clubs, sporting-goods stores or online.",
                h1="Bought it at a store? We'll install it.", lead="Independent assembly and installation for equipment from any retailer or website, across Greater Houston, Southeast Texas and Southwest Louisiana.",
                art="build", crumbs=[("/", "Home"), ("/retailer-installation/", "Retail purchases")], body=body, group="asm", schema=[faq_schema(faqs)], hero_cta=("/instant-quote/", "Get a quote"))
