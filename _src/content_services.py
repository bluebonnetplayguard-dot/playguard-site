from lib import *
from icons import icon

TODAY = "2026-12-10"

def svc(path, short, title, desc, h1, lead, art, group, body, faqs, related, cta=("/instant-quote/", "Request a quote"), extra_after=""):
    crumbs = [("/", "Home"), ("/services/", "Services"), (path, short)]
    return dict(path=path, title=title, desc=desc, h1=h1, lead=lead, art=art, crumbs=crumbs, group=group,
                body=f'<section class="sec"><div class="wrap cols"><div class="prose">{body}</div>{aside_box(cta[0], cta[1], related)}</div></section>'
                     + extra_after
                     + (section(faq_html(faqs), "cream", head=("Questions", "Common questions")) if faqs else ""),
                schema=[service_schema(short, desc, path)] + ([faq_schema(faqs)] if faqs else []),
                hero_cta=cta)

PLAY_RELATED = [("/services/playground-installation/", "Playground installation"), ("/services/playground-inspections/", "Safety inspections"),
                ("/services/hic-impact-testing/", "HIC impact testing"), ("/services/playground-surfacing/", "Playground surfacing"),
                ("/commercial/", "Commercial and contractor work"), ("/resources/fall-zones-and-surfacing/", "Guide: use zones and surfacing")]
ASM_RELATED = [("/services/playset-assembly/", "Playsets and swing sets"), ("/services/gazebo-assembly/", "Gazebos and pergolas"),
               ("/services/shed-assembly/", "Sheds and greenhouses"), ("/services/basketball-goal-installation/", "Basketball goals"),
               ("/services/trampoline-assembly/", "Trampolines"), ("/services/fitness-equipment-assembly/", "Fitness equipment"),
               ("/services/furniture-assembly/", "Furniture"), ("/retailer-installation/", "Bought it at a store?")]

PAGES = []
P = PAGES.append

# ---------------- Playground services ----------------
P(svc("/services/playground-installation/", "Playground installation",
  "Playground Installation: Commercial & Residential | Houston, SETX, SWLA",
  "Commercial and residential playground installation by a crew led by a Certified Playground Safety Inspector. Schools, cities, HOAs, churches, daycares and homeowners in Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Playground installation, checked by a certified inspector",
  "We install commercial and residential playground equipment to the manufacturer's instructions, then inspect it the way a Certified Playground Safety Inspector would before children use it.",
  "build", "play",
  f"""<h2>What we install</h2>
{tiles([("/commercial/","school","Schools and districts","Campus and early-childhood playgrounds, replacement projects and additions."),
        ("/commercial/","cityhall","Cities and parks","Park playgrounds, shade structures, site amenities and renovations."),
        ("/commercial/","hoa","HOAs and apartments","Community playgrounds and amenity upgrades for associations and property managers."),
        ("/commercial/","church","Churches and daycares","Outdoor and indoor play areas sized for the ages you serve."),
        ("/services/playset-assembly/","home","Homeowners","Backyard playsets and swing sets, wood or metal, from any retailer or brand."),
        ("/commercial/","handshake","Contractors and manufacturers","Installation crews for general contractors, dealers and manufacturers.")])}
<h2>How a playground installation runs</h2>
{steps([("Site visit and plan.","We confirm the layout, use zones, access for equipment and materials, utilities to locate, and how water drains off the site."),
        ("Utility locates and site preparation.","Utility locates are called in before any digging (811 in Texas and Louisiana). We clear, grade and prepare the base the surfacing manufacturer calls for."),
        ("Footings and assembly.","Posts and footings go in exactly as the manufacturer specifies. Structures are assembled, plumbed, squared and every connection is tightened."),
        ("Protective surfacing.","Engineered wood fiber, rubber mulch, poured-in-place rubber, rubber tiles or turf systems, installed to the depth or thickness the fall height requires."),
        ("Inspection and closeout.","A CPSI-led check of use zones, openings, hardware and surfacing, with photos and documentation you can keep on file.")])}
{callout("Standards we build to.", "Public playgrounds: the CPSC Public Playground Safety Handbook and ASTM F1487, with surfacing to ASTM F1292 and accessible routes to the 2010 ADA Standards and ASTM F1951. Home playsets: ASTM F1148 and the CPSC Outdoor Home Playground Safety Handbook. Always: the manufacturer's installation instructions.")}
<h2>What a certified inspector adds</h2>
<p>Most installers build to the instructions and leave. Because owner Brennan Brooks is a Certified Playground Safety Inspector, the same person responsible for the build looks at it the way an inspector would: use zones, entrapment openings, protrusions, hardware, footing exposure and surfacing depth. If something isn't right, it's fixed before we leave.</p>
<p>An installation inspection documents conditions at completion. It isn't a guarantee that no one will be hurt, and it doesn't replace the routine inspections and maintenance every playground needs.</p>
<h2>Removal, relocation and replacement</h2>
<p>We also take down old equipment, relocate structures to a new site and handle phased replacement projects. See <a href="/services/playground-repairs/">repairs, removal and relocation</a>.</p>""",
  [("Do you install equipment we bought from a manufacturer or dealer?", "Yes. Send the manufacturer, model or order number, drawings and the site address, and we'll quote installation. We are an independent installer; we don't sell equipment and don't claim any manufacturer authorization."),
   ("Who calls in utility locates?", "Digging should never start without locates. We call them in before excavation, and we'll ask you about private lines such as irrigation, lighting or septic that public locates don't mark."),
   ("Do you install the surfacing too?", "Yes. We install engineered wood fiber, rubber mulch, poured-in-place rubber, rubber tiles and turf systems, or coordinate with your surfacing vendor. See <a href='/services/playground-surfacing/'>playground surfacing</a>."),
   ("Can you work as a subcontractor on a bid project?", "Yes. General contractors can invite us to bid or request subcontractor pricing on the <a href='/commercial/'>commercial page</a>.")],
  PLAY_RELATED, ("/commercial/#inquiry", "Start a project inquiry")))

P(svc("/services/playground-inspections/", "Playground safety inspections",
  "CPSI Playground Safety Inspections & Audits | Houston, Beaumont, Lake Charles",
  "Playground safety inspections and audits by a Certified Playground Safety Inspector, to the CPSC Public Playground Safety Handbook and ASTM F1487, with a written, prioritized report. Serving Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Playground safety inspections by a certified inspector",
  "A hands-on inspection of your playground against the CPSC Public Playground Safety Handbook and ASTM F1487, with a written report that ranks every hazard and the fix.",
  "inspect", "play",
  f"""<h2>Types of inspection</h2>
<table><thead><tr><th>Inspection</th><th>What it's for</th></tr></thead><tbody>
<tr><td><b>Comprehensive audit</b></td><td>A full baseline: every structure, use zone, surface and component compared against the CPSC Handbook and ASTM F1487. Good for a new owner, a new budget cycle or a playground you know little about.</td></tr>
<tr><td><b>Annual or periodic inspection</b></td><td>A detailed recheck on a set schedule to catch wear, damage and surfacing loss before it causes injuries.</td></tr>
<tr><td><b>Post-installation inspection</b></td><td>Confirms a new or renovated playground was installed to the manufacturer's instructions and the guidelines before it opens.</td></tr>
<tr><td><b>Post-storm or incident inspection</b></td><td>After a hurricane, flood or an injury: what changed, what's unsafe now and what needs to close.</td></tr>
</tbody></table>
<p>Routine visual checks by your own staff between inspections still matter. An annual inspection doesn't replace them, and no inspection is required by one single federal law for every playground; requirements depend on the owner, the funding and the licensing rules that apply.</p>
<h2>What you receive</h2>
{checks(["A written report with photos, measurements and the CPSC or ASTM guideline behind each finding.",
         "Each hazard ranked <b>fix now</b>, <b>fix soon</b> or <b>monitor</b>, with the repair that closes it.",
         "Use zones, fall heights and loose-fill depths measured on site.",
         "Optional ASTM F1292 surfacing impact testing at the fall height (see <a href='/services/hic-impact-testing/'>HIC testing</a>)."])}
<h2>Who orders inspections</h2>
<p>School districts and private schools, cities and park departments, HOAs and apartment communities, churches, daycares and child-care centers, property managers, and insurers or attorneys after an incident (see <a href="/services/expert-witness/">litigation support</a>).</p>
{callout("Independent advice.", "We tell you what the standards call for whether or not you hire us for the repairs.")}""",
  [("What is a CPSI?", "A Certified Playground Safety Inspector has passed the national certification exam run by the National Recreation and Park Association (NRPA) on playground hazards and the CPSC and ASTM guidelines. The certification is renewed every three years. See <a href='/credentials/'>how to verify it</a>."),
   ("How often should a public playground be inspected?", "It depends on use, age and the owner's risk program. The CPSC Handbook recommends routine inspections at a frequency based on use, and many owners add a detailed CPSI inspection at least once a year plus checks after storms."),
   ("Are the CPSC guidelines the law?", "The CPSC Handbook is a set of voluntary guidelines, not a federal regulation, but some states, licensing agencies, funders and contracts make them or the ASTM standards mandatory. For example, Texas law limits public spending on playground equipment that doesn't meet ASTM standards (Health and Safety Code 756.061)."),
   ("Do you inspect multiple sites under one contract?", "Yes. Districts, cities and property managers can set up multi-site or annual inspection programs. See <a href='/commercial/'>commercial and public agency work</a>.")],
  PLAY_RELATED, ("/contact/?type=inspection#inquiry", "Request an inspection")))

P(svc("/services/hic-impact-testing/", "HIC impact testing",
  "Playground Surface Impact Testing (HIC, g-max) ASTM F1292 / F3313 | TX & LA",
  "Field impact testing of installed playground surfacing with the ASTM F3313 method, judged against ASTM F1292 limits (HIC and g-max), interpreted by a Certified Playground Safety Inspector. Southeast Texas, Southwest Louisiana and Greater Houston.",
  "Surfacing impact testing: HIC and g-max",
  "A drop test tells you whether the surface under your equipment still protects a child who falls from the highest point. A visual check can't.",
  "drop", "play",
  f"""<h2>Why test the surface</h2>
<p>Falls to the surface cause most serious playground injuries. Surfacing that met the limits when new can fail later: loose fill packs down, gets kicked out under swings and slide exits, or washes away in heavy rain, and rubber surfaces harden and wear.</p>
<h2>What the test measures</h2>
<p>In the field we follow the ASTM F3313 method: an instrumented headform is dropped onto the installed surface from the equipment's fall height. Results are compared with the performance limits in ASTM F1292, the playground surfacing specification:</p>
{checks(["<b>HIC (Head Injury Criterion)</b>: a measure of how severe the impact is over time. ASTM F1292 sets the limit at 1,000.",
         "<b>g-max</b>: the peak deceleration of the headform. ASTM F1292 sets the limit at 200 g.",
         "Tested where it matters most: under swings, at slide exits and below the highest platforms."])}
<h2>What you receive</h2>
{checks(["Test locations marked on a site sketch, with photos.","HIC and g-max for each location against the ASTM F1292 limits.","Fall height for each structure and the surfacing depth or condition measured.","Plain next steps: top up, re-grade, repair or replace."])}
<h2>Lab ratings versus the installed surface</h2>
<p>A product's laboratory rating (ASTM F1292 lab test) tells you what the material can do when installed correctly. A field test tells you how your installed surface performs today, at your fall heights, after weather and wear.</p>
{callout("Who orders it:", "schools, cities and parks, HOAs, apartment communities, churches, daycares, surfacing installers that need acceptance testing, and attorneys or insurers after an incident.")}""",
  [("What is HIC?", "HIC stands for Head Injury Criterion. It combines how hard and how long an impact lasts into one number used to judge the risk of a serious head injury. ASTM F1292 limits it to 1,000 at the tested fall height."),
   ("What's the difference between ASTM F1292 and F3313?", "ASTM F1292 is the specification that sets the impact limits for playground surfacing. ASTM F3313 is the method for testing installed surfaces in the field. A field test uses F3313's procedure and judges the results against F1292's limits."),
   ("How often should surfacing be tested?", "Common triggers are acceptance testing after installation, before a warranty runs out, after a storm or flood, when loose fill looks thin, and after an injury. We'll recommend a schedule for your site."),
   ("Can surfacing be tested after an injury?", "Yes. A field test measures the surface as it is now. If it has been raked, topped up or replaced since the incident, the report says so.")],
  PLAY_RELATED, ("/contact/?type=testing#inquiry", "Schedule testing")))

P(svc("/services/playground-surfacing/", "Playground surfacing",
  "Playground Surfacing Installation: EWF, Rubber Mulch, Poured Rubber, Tiles, Turf",
  "Playground surfacing installation and top-ups: engineered wood fiber, rubber mulch, poured-in-place rubber, rubber tiles and turf systems, sized to the fall height. Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Playground surfacing, sized to the fall height",
  "The surface does the most work on any playground. We install it to the depth or thickness the equipment's fall height calls for, on a base that drains.",
  "layers", "play",
  f"""<h2>Surfacing options</h2>
<table><thead><tr><th>Surface</th><th>Good to know</th></tr></thead><tbody>
<tr><td><b>Engineered wood fiber (EWF)</b></td><td>Lower first cost and accessible when installed and maintained to ASTM F1951. Loose fill compresses, so it needs regular raking and top-ups. Specified under ASTM F2075.</td></tr>
<tr><td><b>Rubber mulch (shredded rubber)</b></td><td>Holds its depth better than wood. The CPSC handbook lists 6 in. as the minimum depth for shredded rubber.</td></tr>
<tr><td><b>Poured-in-place rubber</b></td><td>Seamless and low-maintenance, with thickness set by the fall height. Higher first cost; needs a proper base and repairs when worn.</td></tr>
<tr><td><b>Rubber tiles</b></td><td>Modular and replaceable; thickness rated to a fall height. Needs a flat, firm base.</td></tr>
<tr><td><b>Artificial turf systems</b></td><td>Turf over an impact-absorbing pad. Protection depends on the pad system's tested rating, not the turf.</td></tr>
</tbody></table>
{callout("Never under equipment:", "concrete, asphalt, packed dirt or grass. The CPSC handbook says these are not protective surfaces.")}
<h2>Depth and top-ups</h2>
<p>Loose fill compresses at least 25% over time, so about 12 in. installed gives about 9 in. in use. The CPSC handbook calls for at least 9 in. of loose fill (6 in. for shredded rubber), and the product's ASTM F1292 test data should show protection at your fall height.</p>
<h2>Gulf Coast conditions</h2>
<p>Heavy rain washes loose fill out of high-traffic spots and off sloped pads. A free-draining base, containment borders and a top-up schedule after big storms keep the surface where it needs to be. See our guide to <a href="/resources/gulf-coast-installation/">installing outdoor equipment on the Gulf Coast</a>.</p>""",
  [("How much engineered wood fiber do we need?", "Plan the area of every use zone at about 12 in. deep initially, then confirm the depth against the product's test data for your fall height. We'll measure and quote it."),
   ("Is engineered wood fiber accessible?", "It can be when it's the right product and installed and maintained to ASTM F1951. Accessible routes inside play areas must meet F1951 and, within use zones, F1292."),
   ("Can you test our existing surface?", "Yes. See <a href='/services/hic-impact-testing/'>HIC impact testing</a>.")],
  PLAY_RELATED, ("/instant-quote/?service=surfacing", "Request a surfacing quote")))

P(svc("/services/playground-repairs/", "Repairs, removal and relocation",
  "Playground Repairs, Removal, Relocation & Replacement | Bluebonnet PlayGuard",
  "Playground repairs that close out inspection findings, equipment removal and disposal, relocation, and phased replacement for schools, cities, HOAs, churches and daycares.",
  "Repairs, removal, relocation and replacement",
  "We close out inspection findings, take down worn-out equipment, move structures to a new site and plan phased replacements.",
  "build", "play",
  f"""<h2>Repairs</h2>
{checks(["Replace worn or missing components with the manufacturer's parts where available.","Tighten, replace or cover hardware; remove protrusions and open S-hooks.","Re-level and re-anchor structures; repair exposed footings.","Top up, regrade or repair surfacing, and fix washouts and drainage."])}
<p>Replacement parts should come from the original manufacturer or an equivalent the manufacturer approves. We'll tell you when a structure is past repair.</p>
<h2>Removal and relocation</h2>
<p>We disassemble equipment, cut and remove footings, restore the area and haul debris. When equipment is worth moving, we label and document parts so it goes back together correctly at the new site.</p>
<h2>Replacement planning</h2>
<p>For aging playgrounds we can inspect, prioritize and phase replacement over budget years, and install the new equipment when it arrives.</p>""",
  [("Will repairs void the manufacturer's warranty?", "Using non-approved parts or altering equipment can. We use manufacturer parts where available and document what we replaced."),
   ("Can you remove a backyard playset?", "Yes. Removal, hauling and relocation of residential playsets and swing sets is available too.")],
  PLAY_RELATED, ("/instant-quote/?service=repair", "Request a quote")))

P(svc("/services/expert-witness/", "Litigation support",
  "Playground Litigation Support & Safety Consultant, CPSI | Texas & Louisiana",
  "Independent playground site inspections, ASTM F1292 surfacing tests and standards analysis for attorneys and insurers on playground injury claims, by a Certified Playground Safety Inspector.",
  "Playground litigation support",
  "When a child is hurt on a playground, the case usually turns on what the equipment and surface were like, what the guidelines called for, and whether the owner inspected and maintained it.",
  "scale", "play",
  f"""<h2>What we provide</h2>
{checks(["Site inspection of the equipment, layout, use zones and surfacing, with measurements and photographs.",
         "ASTM F1292 field impact testing (ASTM F3313 method) at the fall height of the equipment involved.",
         "Standards analysis under the CPSC Public Playground Safety Handbook, ASTM F1487, F1292, F2223, F2373 and the 2010 ADA Standards for play areas.",
         "Records review: installation documents, manufacturer instructions, inspection and maintenance logs, incident reports and photographs.",
         "A written report in plain language with each standard cited."])}
<h2>How we work</h2>
<p>Findings are objective and documented: observed facts are kept separate from professional opinion, test conditions are recorded, and original photographs and data are preserved. We note which edition of each standard applied at installation, at the time of the incident and at the time of inspection. We don't alter findings for any party and don't give legal advice.</p>
{callout("Start with a conflict check.", "Send the parties' names, jurisdiction and playground location only. Please don't send case facts, medical details or documents until conflicts are cleared and we've been retained.")}
<p>Deposition and trial testimony experience and fees are discussed directly; ask during the conflict check.</p>""",
  [("Can the surface be tested after the incident?", "Yes. ASTM F1292 field tests measure the surface as it is now. If it has been raked, topped up or replaced since, the report says so, and photographs and maintenance records help fill the gap."),
   ("Do you work for plaintiffs or defendants?", "We work with attorneys, insurers, risk pools and owners. We'll tell you about any prior involvement with the site or parties during the conflict check."),
   ("Where do you work?", "We're based in Tomball, Texas, and focus on Texas and Louisiana. Ask about other locations.")],
  PLAY_RELATED, ("/contact/?type=legal#legal", "Request a conflict check")))

P(svc("/services/ada-compliance/", "ADA play-area review",
  "Playground ADA Accessibility Review | 2010 ADA Standards, ASTM F1951",
  "Review of play areas against the 2010 ADA Standards for Accessible Design (sections 240 and 1008) and ASTM F1951 surfacing accessibility, with practical fixes.",
  "Accessible play area review",
  "New and altered public play areas must meet the 2010 ADA Standards. We review routes, surfaces, ground-level and elevated components and transfer points, and tell you what to fix first.",
  "access", "play",
  f"""<h2>What we look at</h2>
{checks(["Accessible routes into and through the play area, including slopes, widths and changes in level.","Surfaces on accessible routes: ASTM F1951 accessibility, and ASTM F1292 impact attenuation inside use zones (2010 ADA Standards 1008.2.6).","The number and variety of ground-level and elevated play components that are on an accessible route (section 240).","Transfer platforms and ramps on composite structures."])}
<p>Loose-fill surfaces can meet F1951 when installed and maintained correctly, but they shift. Routine raking and top-ups along accessible routes matter as much as the original install.</p>""",
  [("Does the ADA apply to existing playgrounds?", "Section 240 applies to newly designed and constructed play areas and to altered play areas. Owners covered by the ADA also have obligations for existing facilities; your attorney or ADA coordinator can tell you how they apply to you."),
   ("Is engineered wood fiber ADA compliant?", "Products can be tested to ASTM F1951, but compliance depends on the installed and maintained surface. Loose fill that has shifted or thinned may no longer be firm and stable.")],
  PLAY_RELATED, ("/contact/?type=inspection#inquiry", "Request a review")))

# ---------------- Assembly & installation ----------------
def asm(path, short, title, desc, h1, lead, art, cat, intro, includes, notes, faqs):
    body = f"""{intro}
<h2>What's included</h2>{checks(includes)}
<h2>Before we arrive</h2>
{steps([("Send the model.","Retailer, brand and model or item number, plus a photo of the box label if you have it."),("Check the spot.","Level ground, room around the item, and clear access from the driveway. Tell us about slopes, sprinklers or buried lines."),("Have the boxes on site.","Unopened if possible, so missing or damaged parts are found during inventory, not halfway through.")])}
<h2>Good to know</h2>{notes}
<p>We're an independent installer. We're not affiliated with any retailer or manufacturer unless a page says so, and we follow each manufacturer's instructions.</p>"""
    return svc(path, short, title, desc, h1, lead, art, "asm", body, faqs, ASM_RELATED, (f"/instant-quote/?service={cat}", "Get a quote"))

P(asm("/services/playset-assembly/", "Playset and swing set assembly",
  "Playset & Swing Set Assembly and Installation | Houston, Beaumont, Lake Charles",
  "Backyard playset and swing set assembly and installation, wood or metal, from any retailer or brand, checked by a Certified Playground Safety Inspector before your kids play. Greater Houston, SETX and SWLA.",
  "Backyard playset and swing set installation", "Wooden playsets, metal swing sets, climbers and playhouses, assembled to the manufacturer's instructions, anchored, and checked by a certified playground inspector before your kids climb on.",
  "build", "playset",
  "<h2>Why it's different here</h2><p>A backyard playset is the one assembly job where a mistake can hurt a child. Every set we build gets the same check a public playground would: openings that can trap a head, protruding bolts, open S-hooks, swing spacing and the clear space around the set.</p><p>Home equipment is covered by ASTM F1148 and the CPSC Outdoor Home Playground Safety Handbook. We follow those and the manufacturer's instructions.</p>",
  ["Parts inventory before assembly starts.", "Full assembly, squared, plumbed and leveled.", "Anchoring with the manufacturer's anchors or a method they specify.", "A CPSI-led safety check at completion.", "Packaging broken down and hauled off (ask about disposal for large jobs)."],
  "<p>Many wooden playsets are a full day or more of work for two people; we'll give you our time estimate for your exact model. Keep at least 6 ft of clear space around the set and 6 ft from fences and buildings (CPSC home handbook), with protective surfacing under it, not grass or dirt. We can install that too.</p>",
  [("Do you install playsets bought at Lowe's, Home Depot, Sam's Club, Walmart, Costco or Amazon?", "Yes. We install sets from any store or website. We're independent; tell us the brand and model and where you bought it."),
   ("What if parts are missing?", "We inventory parts first. If something's missing or damaged, we help you request it from the manufacturer and come back to finish."),
   ("Can you move or take down an old playset?", "Yes. Removal, haul-off and relocation are available.")]))

P(asm("/services/gazebo-assembly/", "Gazebo and pergola assembly",
  "Gazebo & Pergola Assembly and Installation | SETX, SWLA, Houston",
  "Gazebo, pergola and pavilion kit assembly and installation, hardtop and soft-top, from warehouse clubs, home stores and online, anchored as the manufacturer specifies. Southeast Texas, Southwest Louisiana and Greater Houston.",
  "Gazebo and pergola assembly", "Hardtop and soft-top gazebos, pergolas and pavilion kits, assembled, squared and anchored the way the manufacturer specifies.",
  "gazebo", "gazebo",
  "<h2>Built for Gulf Coast wind</h2><p>Gazebo and pergola kits are big sails. The anchoring method matters more than anything else in the build: into concrete, onto a deck, or into soil with the manufacturer's ground anchors. We'll tell you what your kit and surface need before the day of the install.</p>",
  ["Inventory and staging of all parts.", "Assembly with a lift or ladders as needed for roof panels.", "Anchoring to concrete, deck or ground per the manufacturer.", "Final check of fasteners, roof panels and drainage gutters."],
  "<p>Ask your HOA and city whether a permit or approval is needed before you buy, especially for larger hardtop structures. We don't do electrical, plumbing or gas connections; a licensed trade should handle fans, lights or heaters wired to the structure.</p>",
  [("Do you assemble Costco and Sam's Club gazebos?", "Yes. Warehouse-club and home-store gazebo kits are some of the most common jobs. Send the brand and model number."),
   ("Do I need a concrete pad?", "Not always. Some kits can anchor to soil with ground anchors; others need concrete or a deck. We'll check the manufacturer's requirements for your model."),
   ("How long does it take?", "It depends on the kit. Larger hardtop gazebos are often a full day or more for a crew. We'll give you an estimate for your model.")]))

P(asm("/services/shed-assembly/", "Shed and greenhouse assembly",
  "Storage Shed & Greenhouse Kit Assembly | Beaumont, Lake Charles, Houston",
  "Resin, metal and wood storage shed kits and greenhouse kits assembled on a level base and anchored. Southeast Texas, Southwest Louisiana and Greater Houston.",
  "Storage shed and greenhouse assembly", "Resin, metal and wood shed kits and greenhouse kits, built square on a level base and anchored against wind.",
  "build", "shed",
  "<h2>It starts with the base</h2><p>Most shed kit problems, such as doors that won't close and panels that won't line up, come from a base that isn't level. We check the base first and tell you if it needs work before we start.</p>",
  ["Base check: concrete, pavers, gravel pad or the manufacturer's floor kit.", "Full assembly, doors adjusted and aligned.", "Anchoring with the kit's anchor system.", "Shelving and accessories that came with the kit."],
  "<p>Larger sheds may need HOA approval or a city permit. We can build or level a gravel pad for many kits; ask when you request a quote.</p>",
  [("Do you build the base?", "We can prepare a leveled gravel pad for many shed kits. Concrete slabs are quoted separately."),
   ("Which brands do you assemble?", "Any brand: resin, metal or wood kits from home stores, warehouse clubs and online sellers.")]))

P(asm("/services/basketball-goal-installation/", "Basketball goal installation",
  "In-Ground Basketball Goal Installation & Hoop Assembly | Houston, SETX, SWLA",
  "In-ground basketball goal installation with concrete footing, portable hoop assembly and wall-mounted goals. Any brand. Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Basketball goal installation", "In-ground goals set in concrete, portable hoops assembled and filled, and wall-mounted goals, any brand.",
  "hoop", "hoop",
  "<h2>In-ground goals</h2><p>An in-ground goal is only as good as its footing. We follow the manufacturer's anchor kit and hole dimensions, set the anchor plumb and level, and let the concrete cure for the time the manufacturer specifies before the pole and backboard go up. That usually means two visits.</p>",
  ["Utility locates called in before digging.", "Hole dug to the manufacturer's size and depth; anchor kit set in concrete.", "Return visit for pole, backboard and rim assembly, adjusted and leveled.", "Portable hoops: base filled with water or sand as you prefer."],
  "<p>Tell us about sprinkler lines, buried cables and where you want the goal relative to the driveway. Concrete removal and new driveway pads aren't included unless quoted.</p>",
  [("How long does concrete need to cure?", "Follow the manufacturer: many in-ground systems call for about 72 hours before the pole goes on. That's why most installs are two visits."),
   ("Do you install goals bought at Academy or Dick's?", "Yes. Any store, any brand. We're independent; just send the brand and model.")]))

P(asm("/services/trampoline-assembly/", "Trampoline assembly",
  "Trampoline Assembly & In-Ground Trampoline Installation | SETX, SWLA, Houston",
  "Above-ground trampoline assembly with safety enclosure, springless trampolines and anchoring. Southeast Texas, Southwest Louisiana and Greater Houston.",
  "Trampoline assembly", "Above-ground and springless trampolines assembled with their enclosure and anchored so wind can't move them.",
  "tramp", "trampoline",
  "<h2>Anchored, every time</h2><p>An empty trampoline can be lifted by a strong gust. We install the manufacturer's wind stakes or anchor kit, or recommend one if your model didn't come with it.</p>",
  ["Frame, springs or rods, mat and pads assembled to the instructions.", "Safety enclosure net and poles installed.", "Placement check: level ground and clearance from fences, trees and structures.", "Wind anchors installed."],
  "<p>Manufacturers list a clear zone around each trampoline; we'll place it to match. In-ground trampoline installs involve excavation and drainage and are quoted after a site look.</p>",
  [("Do I need anchors?", "Yes, we strongly recommend them on the Gulf Coast. Many models sell a wind-anchor kit separately."),
   ("Do you install springless trampolines?", "Yes, including rod-based designs.")]))

P(asm("/services/fitness-equipment-assembly/", "Fitness equipment assembly",
  "Home Gym & Fitness Equipment Assembly: Treadmills, Racks, Bikes | Houston, SETX, SWLA",
  "Treadmill, exercise bike, elliptical, power rack and home gym assembly, plus commercial fitness equipment installation. Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Fitness equipment assembly", "Treadmills, bikes, ellipticals, power racks and home gyms, assembled, leveled and tested. Commercial fitness rooms too.",
  "fitness", "fitness",
  "<h2>Home and commercial</h2><p>From one treadmill in a spare room to a full garage gym or an apartment-community fitness room, we assemble to the manufacturer's instructions and check every adjustment before we leave.</p>",
  ["Assembly to the manufacturer's instructions and torque values where given.", "Leveling, cable routing and function check.", "Racks anchored to the floor where the manufacturer requires it.", "Packaging broken down."],
  "<p>We connect equipment to an existing standard outlet only. New circuits or dedicated outlets need a licensed electrician.</p>",
  [("Can you move equipment upstairs?", "Tell us about stairs and the weight of the boxes when you request a quote; heavy items may need an extra crew member."),
   ("Do you do commercial fitness rooms?", "Yes, for apartment communities, offices, schools and facilities. See <a href='/commercial/'>commercial work</a>.")]))

P(asm("/services/furniture-assembly/", "Furniture assembly",
  "Furniture Assembly: Home, Office & Commercial | Beaumont, Lake Charles, Houston",
  "Flat-pack furniture assembly for homes and offices, outdoor and patio furniture, storage and garage shelving, and commercial furniture installation. Greater Houston, Southeast Texas and Southwest Louisiana.",
  "Furniture assembly", "Flat-pack furniture, office desks and workstations, patio sets, storage racks and garage shelving, assembled and anchored where needed.",
  "chair", "furniture",
  "<h2>Tip-over safety</h2><p>Dressers, bookcases and tall storage units can tip onto a child. We install the anti-tip kit that comes with the furniture into the wall, and we'll tell you when a wall type needs different anchors.</p>",
  ["Assembly of home, office and outdoor furniture.", "Anti-tip anchoring for tall furniture.", "Garage shelving, storage racks and workbenches.", "Commercial: office workstations, shelving and site furniture."],
  "<p>For larger orders (for example a whole office or several units in an apartment community) we'll quote by the job.</p>",
  [("Do you assemble IKEA, Wayfair and Amazon furniture?", "Yes, any brand and any store. We're independent."),
   ("Do you mount TVs?", "Not as a stand-alone service. Ask if it's part of a larger furniture job.")]))
