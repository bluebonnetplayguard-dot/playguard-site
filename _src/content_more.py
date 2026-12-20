from lib import *
from icons import icon
from content_main import img, OWNER_IMG, pledge, final_cta, TOWER, LAYOUT, QUOTE

DATE = "2026-12-10"

# ---------------- RESOURCES ----------------
ARTICLES = []
def art(slug, title, desc, h1, lead, body, faqs=None):
    path = f"/resources/{slug}/"
    b = (f'<section class="sec"><div class="wrap cols"><article class="prose">{body}'
         f'<p class="small muted" style="margin-top:2em">Written by Brennan Brooks, Certified Playground Safety Inspector. Reviewed {DATE}. General information only; your manufacturer\'s instructions and the rules that apply to your facility come first.</p></article>'
         f'{aside_box("/instant-quote/", "Request a quote", [("/resources/","All guides"),("/services/playground-inspections/","Safety inspections"),("/services/playground-installation/","Playground installation")])}</div></section>')
    if faqs: b += section(faq_html(faqs), "cream", head=("Questions", "Related questions"))
    sch = [article_schema(h1, desc, path, DATE)] + ([faq_schema(faqs)] if faqs else [])
    ARTICLES.append(dict(path=path, title=title, desc=desc, h1=h1, lead=lead, art="book", crumbs=[("/", "Home"), ("/resources/", "Resources"), (path, h1)],
                         body=b, group="res", schema=sch, hero_cta=("/instant-quote/", "Request a quote")))

art("fall-zones-and-surfacing", "Playground Use Zones, Fall Height & Surfacing Depth Explained | CPSI Guide",
 "What a playground use zone is, how fall height works, and how deep surfacing needs to be, from the CPSC Public Playground Safety Handbook and ASTM F1292, explained by a CPSI.",
 "Use zones, fall height and surfacing, explained", "Three numbers decide most of a playground's fall protection. Here's what they mean and where they come from.",
 f"""<h2>Use zone</h2><p>The use zone is the area under and around equipment where a child might land after falling or jumping off. The CPSC Public Playground Safety Handbook calls for it to extend at least 6 ft in every direction from public equipment, kept clear of obstacles and covered with protective surfacing. Equipment with platforms higher than 30 in. should be spaced at least 9 ft apart.</p>
<h3>Swings need more</h3><p>For to-fro swings, the clear zone extends twice the height of the pivot point to the front and to the rear. For tire swings, it's 6 ft plus the length of the chain in every direction from the pivot. Swing zones shouldn't overlap other use zones.</p>
<h2>Fall height</h2><p>Fall height is the vertical distance from the highest designated play surface to the surface below. For swings, it's the pivot height. The surfacing must be rated for at least that height.</p>
<h2>Surfacing depth</h2><p>Loose fill such as wood chips, engineered wood fiber, rubber mulch, sand and pea gravel compresses at least 25% over time, so the CPSC recommends installing about 12 in. to keep about 9 in. in use. It should never fall below 9 in., except shredded rubber at 6 in. The current handbook's table:</p>
<table><thead><tr><th>Material (compressed depth)</th><th>Protects to a fall height of</th></tr></thead><tbody>
<tr><td>Shredded/recycled rubber, 6 in.</td><td>10 ft</td></tr><tr><td>Wood chips, 9 in.</td><td>10 ft</td></tr><tr><td>Wood mulch (non-CCA), 9 in.</td><td>7 ft</td></tr><tr><td>Pea gravel, 9 in.</td><td>5 ft</td></tr><tr><td>Sand, 9 in.</td><td>4 ft</td></tr></tbody></table>
<p>Engineered wood fiber isn't in that table; use the manufacturer's ASTM F2075 and F1292 test data. Unitary surfaces (poured rubber, tiles, turf systems) are rated by their ASTM F1292 test at a stated fall height.</p>
{callout("Not protective surfaces:", "concrete, asphalt, grass and packed dirt.")}
<h2>How to check yours</h2><p>Measure loose fill at swings, slide exits and below the highest decks, where it gets kicked out first. If the depth is short, or a unitary surface feels hard, a <a href="/services/hic-impact-testing/">field impact test</a> tells you whether it still meets ASTM F1292 at the fall height.</p>
<p class="small muted">Sources: CPSC Public Playground Safety Handbook (Pub. 325), sections 2 and 5; ASTM F1292; ASTM F2075.</p>""",
 [("Is 6 inches of wood chips enough?", "Not by the CPSC handbook, which calls for at least 9 in. of loose fill (6 in. only for shredded rubber), with about 12 in. installed to allow for compression."),
  ("Does a home playset need the same use zone?", "The CPSC Outdoor Home Playground Safety Handbook also recommends extending surfacing at least 6 ft in all directions and keeping equipment 6 ft from fences and structures.")])

art("playground-inspection-types", "Playground Safety Audit vs Inspection: Types of Playground Inspections | CPSI",
 "The difference between a comprehensive playground safety audit, an annual inspection, routine checks, post-installation and post-storm inspections, and how often to inspect.",
 "Audit, annual, routine, post-storm: which inspection do you need?", "Playground inspections come in several kinds. They do different jobs, and one doesn't replace another.",
 f"""<h2>Routine checks</h2><p>Quick visual checks by your own staff, often weekly or even daily on busy playgrounds: litter, vandalism, broken parts, surfacing kicked out. The CPSC handbook recommends a schedule based on how heavily the playground is used.</p>
<h2>Annual or periodic detailed inspection</h2><p>A detailed, hands-on inspection by a qualified inspector, often a CPSI, on a set schedule. It catches wear, loose hardware, corrosion, cracked components, footing exposure and surfacing loss.</p>
<h2>Comprehensive safety audit</h2><p>A full baseline comparison of every structure, use zone and surface against the CPSC Handbook and ASTM F1487. Useful when you take over a site, plan a budget or don't know a playground's history.</p>
<h2>Post-installation inspection</h2><p>Confirms new or renovated equipment was installed to the manufacturer's instructions and the guidelines before it opens.</p>
<h2>Post-storm and incident inspections</h2><p>After hurricanes and floods, check footings, washouts, debris and surfacing before reopening. After an injury, document conditions and what changed.</p>
{callout("No single federal rule.", "The CPSC handbook is voluntary guidance. Requirements come from state law, licensing rules (for example Texas child-care minimum standards), funders, insurers and contracts.")}
<p>{tlink("/services/playground-inspections/", "Schedule an inspection")}</p>""",
 [("How often should a playground be inspected?", "Routine checks at a frequency based on use, a detailed inspection at least annually for many public owners, and extra checks after storms or damage."),
  ("Does an annual inspection replace routine checks?", "No. Hazards appear between inspections; routine checks and maintenance still matter.")])

art("gulf-coast-installation", "Installing Playgrounds, Gazebos & Outdoor Equipment on the Gulf Coast | SETX & SWLA",
 "How heavy rain, hurricanes, wind, heat and clay soils in Southeast Texas and Southwest Louisiana affect playground and outdoor equipment installation, with anchoring and drainage tips.",
 "Installing outdoor equipment on the Gulf Coast", "Hurricanes, heavy rain, heat and soft soil all change how outdoor equipment should go in here.",
 f"""<h2>Rain and drainage</h2><p>Hurricane Harvey in 2017 dropped more than 40 inches across much of Jefferson County, with storm totals near 60 inches recorded near Nederland and Groves (National Weather Service). Even ordinary storms wash loose fill out of playgrounds and soften soil around footings. Plan grading and a free-draining base before the equipment goes in, and use borders to hold loose fill.</p>
<h2>Wind and anchoring</h2><p>The Texas Department of Insurance's windstorm map puts much of the Golden Triangle in its 110 to 130 mph design wind zones, and Hurricane Laura struck Southwest Louisiana in 2020 as a Category 4 with 150 mph winds. Gazebos, pergolas, trampolines and playsets should be anchored exactly as the manufacturer specifies; many trampolines and gazebos need an anchor kit sold separately.</p>
<h2>Heat</h2><p>Metal slides, decks and some rubber surfaces get very hot in summer sun. Orientation, shade structures and material choices help.</p>
<h2>Soil</h2><p>Expansive clay is common around Houston and parts of Southeast Texas; sandy soils show up farther north. Footings set to the manufacturer's depth on undisturbed or compacted soil keep equipment plumb.</p>
<h2>After a storm</h2>{checks(["Keep children off until it's checked.", "Look for exposed or loose footings and leaning posts.", "Check surfacing depth under swings and slide exits.", "Remove debris from use zones.", "Call for a post-storm inspection on public playgrounds."])}
<p class="small muted">Sources: National Weather Service Lake Charles, Hurricane Harvey summary; Texas Department of Insurance windstorm maps; Louisiana Office of Community Development 2020-21 storms action plan.</p>""")

art("site-preparation", "How to Prepare a Site for a Playset, Playground or Gazebo Installation",
 "Step-by-step site preparation for a backyard playset, commercial playground or gazebo: location, level ground, utilities, drainage, access and surfacing.",
 "How to prepare your site for installation", "A good site makes the install faster, safer and longer-lasting. Here's what we look for.",
 f"""{steps([("Pick the location.","Level, well-drained ground with room for the use zone: at least 6 ft around a playset, more for swings. Keep it 6 ft from fences, buildings and trees."),("Check utilities.","Public locates (call 811 in Texas or Louisiana) before any digging, and tell us about private lines: irrigation, lighting, septic, pool lines."),("Plan for water.","Avoid low spots. If water stands after rain, plan a base and drainage."),("Make access.","We need a clear path from the driveway for parts and tools. Gates should be at least 36 in. wide for most kits."),("Choose surfacing.","Grass and dirt aren't protective. Decide on wood fiber, rubber or another surface before install day."),("Check HOA and city rules.","Larger gazebos, sheds and pergolas may need approval or a permit.")])}""")

art("questions-school-districts-should-ask", "Questions School Districts Should Ask Playground Contractors",
 "A checklist of questions school districts, cities and procurement officers should ask a playground installation contractor before awarding work.",
 "Questions school districts should ask a playground contractor", "Use these when you evaluate bids or quotes for playground installation.",
 checks(["Who will be on site, and is a Certified Playground Safety Inspector involved in closeout?",
         "Do you install to the manufacturer's instructions, and will you provide completion photos and documentation?",
         "How do you handle utility locates, site prep, drainage and surfacing base?",
         "Can you provide a certificate of insurance at the limits our district requires?",
         "Will surfacing be field-tested against ASTM F1292 at acceptance?",
         "How will the work meet the 2010 ADA Standards for play areas, including ASTM F1951 surfaces on accessible routes?",
         "What's your schedule, crew size and plan for weather delays?",
         "Who handles removal and disposal of old equipment?",
         "What warranty do you provide on workmanship, separate from the manufacturer's warranty?"]) + f'<p>{tlink("/commercial/", "Commercial installation")}</p>')

art("questions-homeowners-should-ask", "Questions to Ask Before Hiring a Playset or Swing Set Installer",
 "What homeowners should ask before hiring someone to assemble and install a backyard playset, swing set, trampoline or gazebo.",
 "Questions to ask before hiring a playset installer", "Not every assembler treats a playset like a child-safety job. Ask these first.",
 checks(["Will you inventory the parts before you start?", "How will the set be anchored, and with what?", "Will you check for head-entrapment openings, protruding bolts and open S-hooks when you finish?",
         "How much clear space does my set need, and what surfacing do you recommend?", "What happens if parts are missing or damaged?", "Are you insured?",
         "Do you haul away the packaging?", "Is the price fixed, and is there a trip charge?"]) + f'<p>{tlink("/services/playset-assembly/", "Our playset installation")}</p>')

art("residential-vs-commercial-equipment", "Residential vs Commercial Playground Equipment: What's the Difference?",
 "How home playground equipment (ASTM F1148) differs from public playground equipment (ASTM F1487), and why it matters for HOAs, churches and daycares.",
 "Residential vs commercial playground equipment", "A backyard playset and a public playground are built to different standards. Using the wrong one is a common mistake.",
 f"""<h2>Two standards</h2><p>Home playground equipment is covered by ASTM F1148 and the CPSC Outdoor Home Playground Safety Handbook. Public (commercial) equipment is covered by ASTM F1487 and the CPSC Public Playground Safety Handbook. Public equipment is designed for heavier, unsupervised use by many children.</p>
<h2>Why it matters</h2><p>HOAs, apartment communities, churches and daycares sometimes buy residential sets to save money. Residential equipment isn't designed for public use, and the manufacturer's warranty and the public guidelines usually don't support it. If your playground is open to the public or used by a program, ask for commercial equipment.</p>
<h2>Equipment for toddlers</h2><p>ASTM F2373 covers public play equipment for children 6 to 23 months. Age-appropriate areas should be separated.</p>""")

def resources_hub():
    t = [(a["path"], "book", a["h1"], a["desc"][:90].rsplit(" ", 1)[0] + "…") for a in ARTICLES]
    t.append(("/playground-safety-standards-faq/", "shield", "CPSC and ASTM standards FAQ", "CPSI answers on standards, use zones and inspections."))
    body = section(tiles(t), "", head=("Guides", "Playground safety and installation guides", "Plain answers from a Certified Playground Safety Inspector, with sources.")) + final_cta()
    return dict(path="/resources/", title="Playground Safety & Installation Guides | Bluebonnet PlayGuard Resource Center",
                desc="Guides on playground use zones, surfacing depth, inspection types, site preparation, Gulf Coast installation, and choosing an installer, written by a Certified Playground Safety Inspector.",
                h1="Resource center", lead="Guides for homeowners, schools, cities and property managers.", art="book",
                crumbs=[("/", "Home"), ("/resources/", "Resources")], body=body, group="res", hero_cta=("/instant-quote/", "Request a quote"))

# ---------------- ABOUT / CREDENTIALS / PROJECTS ----------------
def about():
    body = f"""<section class="sec"><div class="wrap split"><div data-reveal="left"><div class="pledge-photo" style="aspect-ratio:4/3">{OWNER_IMG}</div></div>
<div class="prose" data-reveal="right"><span class="eyebrow">About</span><h2>Brennan Brooks, Owner and CPSI</h2>
<p>Brennan Brooks founded Bluebonnet PlayGuard LLC in Tomball, Texas, in 2026. He is a Certified Playground Safety Inspector (CPSI), the national certification run by the National Recreation and Park Association, and is listed on NRPA's national CPSI registry.</p>
<p>Bluebonnet PlayGuard installs playgrounds and inspects them, tests playground surfacing, supports attorneys on playground injury cases, and assembles outdoor and indoor equipment for homes and businesses across Greater Houston, Southeast Texas and Southwest Louisiana.</p>
<p>The company runs on one idea: the person responsible for building it should be the person willing to sign off on it.</p>{tlink("/credentials/", "How to verify the CPSI certification")}</div></div></section>
{pledge()}
{section(features([("eye","Thorough, never rushed","A child's safety is the point of every job."),("doc","Plain documentation","Every finding names the standard behind it and the fix."),("scale","Honest advice","We tell you what the standards call for, whether or not you hire us for the work.")]), "", head=("What we stand for","How we work"))}
{final_cta()}"""
    return dict(path="/about/", title="About Bluebonnet PlayGuard & Brennan Brooks, CPSI | Tomball, TX",
                desc="Bluebonnet PlayGuard LLC, Tomball, Texas: playground installation, inspections, impact testing and equipment assembly led by Certified Playground Safety Inspector Brennan Brooks.",
                h1="The installer is the inspector", lead="A Tomball company built around one standard: if it isn't safe enough for the owner's own children, it isn't finished.",
                art="people", crumbs=[("/", "Home"), ("/about/", "About")], body=body, group="about", hero_cta=("/contact/", "Contact us"),
                schema=[{"@context": "https://schema.org", "@type": "Person", "@id": SITE + "/#owner", "name": CFG["owner_name"], "jobTitle": "Owner and Certified Playground Safety Inspector",
                         "worksFor": {"@id": SITE + "/#business"}, "image": SITE + "/assets/brennan-brooks-cpsi-800.jpg",
                         "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Certified Playground Safety Inspector (CPSI)", "recognizedBy": {"@type": "Organization", "name": "National Recreation and Park Association"}}}])

def credentials():
    num = f"<p>CPSI number: <b>{CFG['cpsi_number']}</b>" + (f", valid until {CFG['cpsi_valid_until']}" if CFG.get('cpsi_valid_until') else "") + ".</p>" if CFG.get("cpsi_number") else ""
    body = f"""<section class="sec"><div class="wrap cols"><div class="prose">
<h2>Certified Playground Safety Inspector (CPSI)</h2>
<p>Brennan Brooks, owner of Bluebonnet PlayGuard LLC, is a Certified Playground Safety Inspector and is listed on the National Recreation and Park Association (NRPA) national CPSI registry.</p>{num}
<h2>What the certification means</h2><p>The CPSI program is run by NRPA. Inspectors pass a national exam on playground hazards, the CPSC Public Playground Safety Handbook and the ASTM playground standards. The certification lasts three years and is renewed by re-examination or continuing education.</p>
<h2>How to verify it</h2>{steps([("Open the NRPA CPSI registry.","<a href='https://www.nrpa.org/certification/CPSI/cpsi-online-registry/' rel='noopener'>nrpa.org CPSI online registry</a>."),("Search Texas.","Look for Brooks."),("Ask us.","Agencies and attorneys can request a copy of the current certificate.")])}
<p class="small muted">A registry listing confirms the certification. It is not an endorsement by NRPA, and the CPSC and ASTM do not certify companies.</p>
<h2>Other standing</h2>{checks(["BBB Accredited Business.", "Texas limited liability company based in Tomball, Texas."])}
<h2>Standards we work to</h2><p>CPSC Public Playground Safety Handbook; CPSC Outdoor Home Playground Safety Handbook; ASTM F1487, F1148, F1292, F3313, F1951, F2075, F2223, F2373; 2010 ADA Standards for Accessible Design (sections 240 and 1008); manufacturer installation instructions.</p>
</div>{aside_box()}</div></section>"""
    return dict(path="/credentials/", title="CPSI Certification & NRPA Registry | Bluebonnet PlayGuard",
                desc="Brennan Brooks of Bluebonnet PlayGuard is a Certified Playground Safety Inspector listed on the NRPA national CPSI registry. What the certification means and how to verify it.",
                h1="Credentials you can verify", lead="What the CPSI certification is, who runs it, and how to check it yourself.", art="inspect",
                crumbs=[("/", "Home"), ("/about/", "About"), ("/credentials/", "Credentials")], body=body, group="about", hero_cta=("/contact/", "Contact us"))

def projects():
    body = f"""<section class="sec"><div class="wrap"><div class="sec-head" data-reveal><span class="eyebrow">Gallery</span><h2>Our own job photos</h2><p class="lead">Every photo on this page is from our own work. Select a photo to view it full size. New projects are added as they're finished.</p></div>
<div class="gallery">
<figure data-reveal>{img("backyard-playset-install-tower", TOWER, "(max-width:760px) 100vw, 58vw")}<figcaption><b>Backyard playset installation</b>Tower assembled, roof trim being built on the ground.</figcaption><button class="zoom" data-zoom="/assets/work/backyard-playset-install-tower-1320.jpg" data-alt="{esc(TOWER)}" aria-label="View larger: {esc(TOWER)}"></button></figure>
<figure data-reveal style="--rd:.08s">{img("backyard-playset-install-layout", LAYOUT, "(max-width:760px) 100vw, 40vw")}<figcaption><b>Parts inventory</b>Every part laid out and checked before assembly.</figcaption><button class="zoom" data-zoom="/assets/work/backyard-playset-install-layout-1275.jpg" data-alt="{esc(LAYOUT)}" aria-label="View larger: {esc(LAYOUT)}"></button></figure>
<figure class="placeholder" data-reveal style="--rd:.16s"><div style="padding:22px;display:flex;flex-direction:column;justify-content:flex-end;height:100%">{icon("camera")}<b>Your project could be next</b><span>Commercial installs, inspections and testing photos are added with each owner's permission.</span><p style="margin:10px 0 0">{tlink("/instant-quote/", "Start a project")}</p></div></figure>
</div></div></section>
<dialog class="lightbox" id="lightbox"><button type="button" aria-label="Close">×</button><img alt=""><p></p></dialog>
{final_cta()}"""
    return dict(path="/projects/", title="Project Gallery: Playground & Playset Installations | Bluebonnet PlayGuard",
                desc="Photos from Bluebonnet PlayGuard's own playground and playset installation jobs.", h1="Project gallery",
                lead="Real photos from our own installations, inspections and testing.", art="build",
                crumbs=[("/", "Home"), ("/projects/", "Projects")], body=body, group="about", hero_cta=("/instant-quote/", "Start a project"))

# ---------------- CONTACT ----------------
def lead_form(kind, subject, fields, submit, fid):
    f = "".join(fields)
    return (f'<form class="form" id="{fid}" data-lead="{kind}" data-subject="{subject}" data-mailto="{CFG.get("email_inspections", EMAIL) if kind in ("inspection","legal") else CFG.get("email_sales", EMAIL)}" data-tel="{TEL}" data-tel-display="{TELD}" data-endpoint="{CFG.get("form_endpoint","")}">{f}'
            '<div class="hp" aria-hidden="true"><label>Leave blank<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>'
            f'<div class="actions"><button class="btn btn-navy" type="submit">{submit}{icon("arrow")}</button><span class="small muted">Or <a href="{sms()}">text</a> or <a href="{CALL}">call</a> {TELD}</span></div>'
            '<div class="form-msg" role="status" aria-live="polite"></div><p class="fine">We use your details only to respond. See our <a href="/privacy/">privacy notice</a>.</p></form>')

_N = 0
import re
def fld(label, name, typ="text", req=True, full=False, opts=None, ph="", ac=""):
    global _N
    _N += 1
    i = "f" + str(_N) + "-" + re.sub(r"[^a-z0-9]+", "-", name.lower())[:16]
    r = " required" if req else ""
    o = '' if req else ' <span class="opt">(optional)</span>'
    if opts: ctl = f'<select id="{i}" name="{name}"{r}>' + "".join(f"<option>{x}</option>" for x in opts) + "</select>"
    elif typ == "textarea": ctl = f'<textarea id="{i}" name="{name}"{r} placeholder="{ph}"></textarea>'
    else: ctl = f'<input id="{i}" type="{typ}" name="{name}"{r} placeholder="{ph}"{f" autocomplete={chr(34)}{ac}{chr(34)}" if ac else ""}>'
    return f'<div class="{"full" if full else ""}"><label for="{i}">{label}{o}</label>{ctl}<p class="err">Please fill this in.</p></div>'

def contact():
    insp = lead_form("inspection", "Playground inspection or testing request", [
        fld("Name", "Name", ac="name"), fld("Organization", "Organization", req=False, ac="organization"), fld("Email", "Email", "email", ac="email"), fld("Phone", "Phone", "tel", req=False, ac="tel"),
        fld("What do you need?", "Service", opts=["CPSI inspection or audit", "HIC / ASTM F1292 surface testing", "Inspection plus testing", "ADA play-area review", "Post-storm inspection", "Installation", "Partnership", "Something else"]),
        fld("Facility type", "Facility", opts=["School or district", "City, county or parish park", "HOA or apartment community", "Daycare or child-care center", "Church", "Home", "Other"]),
        fld("Location (city and ZIP)", "Location"), fld("Number of playgrounds or sites", "Sites", req=False),
        fld("Details", "Details", "textarea", req=False, full=True, ph="Equipment, timing, procurement needs...")], "Send request", "inquiry-form")
    legal = lead_form("legal", "Conflict check request", [
        fld("Your name", "Name", ac="name"), fld("Firm", "Firm"), fld("Email", "Email", "email", ac="email"), fld("Phone", "Phone", "tel", req=False, ac="tel"),
        fld("Parties (plaintiff, defendants, insurers)", "Parties", "textarea", full=True), fld("Jurisdiction or court", "Jurisdiction"), fld("Playground location (city and state)", "Playground location"),
        fld("Deadlines we should know about", "Deadlines", req=False, full=True)], "Request a conflict check", "legal-form")
    body = f"""<section class="sec"><div class="wrap cols"><div>
<div id="inquiry"><span class="eyebrow">Inspections, installations and general</span><h2>Send us a request</h2><p class="muted">Homeowners looking for a price on assembly: the <a href="/instant-quote/">quote request</a> is faster. Commercial bids: use the <a href="/commercial/#inquiry">commercial inquiry</a>.</p>{insp}</div>
<div id="legal" style="margin-top:64px"><span class="eyebrow">Attorneys and insurers</span><h2>Request a conflict check</h2><p class="muted">Please send only the information below. Don't include case facts, medical details or documents until we've cleared conflicts and you've retained us.</p>{legal}</div>
</div><aside class="aside"><div class="box navy"><h3>Reach us directly</h3><a class="phone" href="{CALL}">{TELD}</a><p>{btn(sms(), "Text us", "", "chat")}</p><p class="small"><a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="small">{ADDR}</p><p class="small">{CFG['hours_text']}</p></div>
<div class="box"><h3>How forms work</h3><p class="small">When you press send, your email program opens with the request filled in. Press send there to reach us. If nothing opens, call or email us directly.</p></div></aside></div></section>"""
    return dict(path="/contact/", title="Contact Bluebonnet PlayGuard | Playground Installation & Inspections, Tomball TX",
                desc=f"Contact Bluebonnet PlayGuard: {TELD}, {EMAIL}. Requests for playground installation, CPSI inspections, HIC testing, assembly and attorney conflict checks.",
                h1="Contact us", lead=f"Text or call {TELD}, email us, or send a request below. A person reads every message.", art="map",
                crumbs=[("/", "Home"), ("/contact/", "Contact")], body=body, group="about", hero_cta=(sms(), f"Text {TELD}"))

# ---------------- INSTANT QUOTE ----------------
CATS = [("playground", "slide", "Playground (commercial)"), ("playset", "playset", "Backyard playset"), ("gazebo", "gazebo", "Gazebo or pergola"),
        ("shed", "shed", "Shed or greenhouse"), ("hoop", "hoop", "Basketball goal"), ("trampoline", "tramp", "Trampoline"),
        ("fitness", "dumbbell", "Fitness equipment"), ("furniture", "chair", "Furniture"), ("surfacing", "layers", "Surfacing"),
        ("inspection", "clipboard", "Inspection or testing"), ("repair", "wrench", "Repair or removal"), ("other", "box", "Something else")]

def quote():
    cats = "".join(f'<label><input type="radio" name="Category" value="{v}" {"required" if n==0 else ""}>{icon(i)}{t}</label>' for n, (v, i, t) in enumerate(CATS))
    wiz = f"""<form class="wizard form" style="display:block" data-wizard data-lead="quote" data-subject="Installation quote request" data-mailto="{CFG.get('email_sales', EMAIL)}" data-tel="{TEL}" data-tel-display="{TELD}" data-endpoint="{CFG.get('form_endpoint','')}" id="quote-form">
<ol class="wiz-steps"><li>1. What</li><li>2. The item</li><li>3. Where</li><li>4. The site</li><li>5. Contact</li></ol>
<div class="wiz-body">
<div class="wiz-pane"><h2 style="font-size:1.5rem">What do you need installed?</h2><div class="choice-grid">{cats}</div></div>
<div class="wiz-pane" hidden><h2 style="font-size:1.5rem">Tell us about the item</h2><div class="form">
{fld("Where did you buy it (or plan to)?", "Retailer", opts=["Not bought yet", "Home-improvement store", "Warehouse club", "Sporting-goods store", "Online seller", "Farm and ranch store", "Manufacturer or dealer", "Other"])}
{fld("Brand or manufacturer", "Brand", req=False)}{fld("Model name or number", "Model", req=False, ph="From the box label or order email")}
{fld("How many items?", "Quantity", "number", req=False)}</div></div>
<div class="wiz-pane" hidden><h2 style="font-size:1.5rem">Where is the job?</h2><div class="form">
<div><label for="q-zip">ZIP code</label><input id="q-zip" name="zip" inputmode="numeric" pattern="[0-9]{{5}}" maxlength="5" required data-prefill="zip"><p class="err">Please enter a 5-digit ZIP code.</p></div>
{fld("City", "City", req=False)}{fld("Property type", "Property type", opts=["Home", "School", "Park or public property", "HOA or apartment community", "Church or daycare", "Business", "Other"])}</div></div>
<div class="wiz-pane" hidden><h2 style="font-size:1.5rem">About the site</h2><div class="form">
{fld("Ground where it goes", "Ground", opts=["Grass or soil, level", "Grass or soil, sloped", "Concrete", "Deck", "Indoors", "Not sure"])}
{fld("Are the boxes already delivered?", "Delivered", opts=["Yes", "Not yet", "Need pickup"])}
{fld("Extras", "Extras", opts=["None", "Remove old equipment", "Protective surfacing", "Haul away packaging", "Several of these"])}
{fld("Preferred timing", "Timing", req=False, ph="e.g., next two weeks")}
{fld("Anything else we should know?", "Notes", "textarea", req=False, full=True, ph="Gate width, slopes, trees, sprinklers...")}</div></div>
<div class="wiz-pane" hidden><h2 style="font-size:1.5rem">Where should we send your quote?</h2><div class="form">
{fld("Name", "Name", ac="name")}{fld("Phone", "Phone", "tel", ac="tel")}{fld("Email", "Email", "email", ac="email")}
{fld("Best way to reach you", "Contact by", opts=["Phone call", "Text", "Email"])}
<div class="full callout" id="quote-estimate" style="margin:0" aria-live="polite"></div>
<div class="hp" aria-hidden="true"><label>Leave blank<input name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
<div class="form-msg" role="status" aria-live="polite"></div></div></div>
<div class="wiz-nav"><button type="button" class="btn btn-ghost" data-prev>Back</button><button type="button" class="btn btn-navy" data-next>Next{icon("arrow")}</button><button type="submit" class="btn" data-submit hidden>Send my quote request{icon("arrow")}</button></div>
</div></form>"""
    body = f"""<section class="sec cream"><div class="wrap cols"><div id="quote-calculator">{wiz}</div>
<aside class="aside"><div class="box navy"><h3>Prefer to talk?</h3><a class="phone" href="{CALL}">{TELD}</a><p>{btn(sms(), "Text us", "", "chat")}</p><p class="small">{CFG['hours_text']}</p></div>
<div class="box"><h3>How quotes work</h3>{checks(["A person reviews every request.", "Your quote shows the price, any trip charge for your ZIP and the first open date.", "No charge for the quote."])}</div>
<div class="box"><h3>Not sure of your area?</h3>{tlink("/service-areas/", "Check your ZIP code")}</div></aside></div></section>"""
    return dict(path="/instant-quote/", title="Request an Installation Quote | Playsets, Playgrounds, Gazebos, Goals & More",
                desc="Request a quote for playground installation, playset assembly, gazebo, shed, basketball goal, trampoline, fitness equipment or furniture assembly in Greater Houston, Southeast Texas and Southwest Louisiana.",
                h1="Request a quote", lead="Five quick steps. Tell us what it is, where it goes and how to reach you.", art="build",
                crumbs=[("/", "Home"), ("/instant-quote/", "Quote")], body=body, group="quote", hero_cta=None)

def payments():
    pay = CFG.get("payment_url", "")
    sales, insp = CFG.get("email_sales", EMAIL), CFG.get("email_inspections", EMAIL)
    paybtn = f'<p><a class="btn" href="{esc(pay)}" rel="noopener">Make a Secure Payment{icon("arrow")}</a></p>' if pay else ""
    body = f"""<section class="sec"><div class="wrap split"><div class="prose" data-reveal="left">
<h2>Pay an invoice, deposit or balance</h2>
<p>Payments go through Square's secure checkout. You enter your card on Square's page, so card numbers never pass through or stay on this website.</p>
{paybtn}
<p class="small">Have your invoice, estimate or quote number ready, and pay the exact amount shown on it. Put that number and your name in the payment note so we can match it.</p>
<h2>What you can pay here</h2>{checks(["Outstanding invoices","Approved project deposits and remaining balances","Playground installation","Residential equipment assembly","Playground safety inspections","Commercial projects","Equipment purchases, replacement parts and accessories"])}
<h2>Equipment, parts and shipping</h2>
<p>Before you pay for equipment, parts or accessories, we confirm the item total, shipping and any sales tax that applies to your delivery address in writing. Please don't pay an estimated amount.</p>
<p><b>Freight Shipping Quote Required — Contact Us for Accurate Delivery Pricing.</b> Most playground systems ship by freight, so we quote delivery for each order.</p></div>
<div data-reveal="right"><div class="box navy" style="padding:24px;border-radius:12px"><h3>Questions about a payment?</h3>
<p><a class="phone" href="{CALL}">{TELD}</a></p><p>{btn(sms(), "Text us", "", "chat")}</p>
<p class="small">General: <a href="mailto:{EMAIL}">{EMAIL}</a><br>Equipment sales and installation: <a href="mailto:{sales}">{sales}</a><br>Inspections: <a href="mailto:{insp}">{insp}</a></p>
<p class="small">{CFG['hours_text']}</p></div></div></div></section>"""
    return dict(path="/payments/", title="Make a Secure Payment | Bluebonnet PlayGuard",
                desc="Pay a Bluebonnet PlayGuard invoice, deposit or balance online through Square's secure checkout. Installation, assembly, inspections, commercial projects and equipment.",
                h1="Make a secure payment", lead="Invoices, deposits and balances, paid through Square's secure checkout.",
                art="build", crumbs=[("/", "Home"), ("/payments/", "Make a payment")], body=body, group="about")

def privacy():
    body = section(f"""<div class="prose"><h2>What we collect</h2><p>Only what you send us: your name, contact details and the information you put in a form, email or call. Forms on this site open your own email program, so your request travels by your email, not through a website database{" or through our form service" if CFG.get("form_endpoint") else ""}.</p>
<h2>How we use it</h2><p>To answer your request, quote and schedule work, and keep records of jobs we perform. We don't sell your information.</p>
<h2>Cookies and analytics</h2><p>This site sets no advertising cookies. {"We use Google Analytics to count visits." if CFG.get("ga4_id") else "We don't currently run analytics on this site."}</p>
<h2>Legal inquiries</h2><p>Attorneys: please send only conflict-check information until we've been retained.</p>
<h2>Accessibility</h2><p>We aim to meet WCAG 2.2 AA. If anything on this site is hard to use, text or call {TELD} or email <a href="mailto:{EMAIL}">{EMAIL}</a> and we'll help and fix it.</p>
<h2>Contact</h2><p>{NAME}, {ADDR}. {TELD}.</p><p class="small muted">Updated {DATE}.</p></div>""")
    return dict(path="/privacy/", title="Privacy & Accessibility | Bluebonnet PlayGuard", desc="Privacy and accessibility notice for playguardpros.com.",
                h1="Privacy and accessibility", lead="Short version: we use your details only to answer you.", art="doc" if False else "inspect",
                crumbs=[("/", "Home"), ("/privacy/", "Privacy")], body=body, group="about", hero_cta=None)

def standards_faq():
    faqs = [("What is a CPSI?", "A Certified Playground Safety Inspector has passed the national exam run by the National Recreation and Park Association (NRPA) on playground hazards and the CPSC and ASTM guidelines. Certification lasts three years."),
            ("What is the CPSC Public Playground Safety Handbook?", "Guidance from the U.S. Consumer Product Safety Commission on public playground layout, equipment, surfacing and maintenance. It's voluntary guidance, not a federal regulation, though some states and agencies require it."),
            ("What does ASTM F1487 cover?", "ASTM F1487 is the standard consumer safety performance specification for public playground equipment."),
            ("What does ASTM F1148 cover?", "ASTM F1148 covers home playground equipment, such as backyard playsets and swing sets."),
            ("What does ASTM F1292 cover?", "ASTM F1292 sets impact attenuation requirements for surfacing under and around playground equipment, including the HIC 1,000 and g-max 200 limits at the fall height."),
            ("What is ASTM F3313?", "The test method for measuring impact attenuation of playground surfaces in the field, used to check installed surfacing against ASTM F1292."),
            ("What does ASTM F1951 cover?", "Accessibility of surface systems under and around playground equipment: whether wheelchairs can move across them."),
            ("Do the ADA Standards apply to playgrounds?", "Yes. The 2010 ADA Standards for Accessible Design include play areas (sections 240 and 1008) for newly constructed and altered play areas."),
            ("How big is a playground use zone?", "At least 6 ft in all directions from public equipment, larger for swings and slides (CPSC)."),
            ("How deep should wood chips or wood fiber be?", "About 12 in. installed to keep at least 9 in. after compression (CPSC). Check the product's ASTM F1292 data for your fall height."),
            ("Does Texas law reference playground standards?", "Texas Health and Safety Code section 756.061 restricts public spending on playground equipment and surfacing that don't meet specified ASTM standards, and Texas child-care minimum standards include playground rules of their own.")]
    body = section(faq_html(faqs), "", head=("Standards FAQ", "CPSC and ASTM playground standards, answered", "Short answers from a Certified Playground Safety Inspector.")) + final_cta()
    return dict(path="/playground-safety-standards-faq/", title="CPSC & ASTM Playground Safety Standards FAQ | CPSI Answers",
                desc="CPSI answers on the CPSC Public Playground Safety Handbook, ASTM F1487, F1148, F1292, F3313, F1951, ADA play areas, use zones and surfacing depth.",
                h1="Playground safety standards FAQ", lead="CPSC, ASTM and ADA, in plain language.", art="book",
                crumbs=[("/", "Home"), ("/resources/", "Resources"), ("/playground-safety-standards-faq/", "Standards FAQ")], body=body, group="res", schema=[faq_schema(faqs)], hero_cta=None)

def notfound():
    body = section(f'<div class="center"><p class="lead">That page has moved or doesn\'t exist.</p><div class="btn-row" style="justify-content:center">{btn("/", "Go to the home page")}{btn("/services/", "See all services", "btn-ghost")}</div></div>')
    return dict(path="/404.html", title="Page not found | Bluebonnet PlayGuard", desc="Page not found.", h1="Page not found", lead="", art="map",
                crumbs=None, body=body, group="", hero_cta=None, noindex=True)
