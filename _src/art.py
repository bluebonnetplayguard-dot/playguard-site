# Original blueprint-style illustrations, the interactive safety diagram and the service-area map.
import json, math

B = "#8fb0ff"   # blueprint line
Y = "#ffc21a"   # callout yellow
W = "#e6ecff"

def _d(i):  # stagger
    return f'style="--d:{i:.2f}s"'

def hero_svg():
    g = []
    a = g.append
    a(f'<svg viewBox="0 0 600 600" class="draw" role="img" aria-labelledby="ht hd"><title id="ht">Blueprint drawing of a play structure</title>'
      f'<desc id="hd">Conceptual line drawing showing a play structure with its six-foot use zone, fall height, protective surfacing and footings.</desc>'
      f'<g fill="none" stroke="{B}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">')
    # ground + surfacing band
    a(f'<line x1="20" y1="440" x2="580" y2="440" {_d(0)}/>')
    a(f'<line x1="40" y1="470" x2="560" y2="470" stroke-dasharray="6 6" {_d(.2)} opacity=".7"/>')
    for x in range(50, 560, 26):
        a(f'<line x1="{x}" y1="470" x2="{x+18}" y2="442" stroke-width="1" opacity=".45" {_d(.3+x/2000)}/>')
    # footings
    for x in (170, 250, 330, 410):
        a(f'<rect x="{x-14}" y="472" width="28" height="56" stroke-dasharray="4 4" opacity=".8" {_d(.5)}/>')
    # posts
    for x in (170, 250, 330, 410):
        a(f'<line x1="{x}" y1="528" x2="{x}" y2="{200 if x in (250,330) else 300}" {_d(.6)}/>')
    # decks
    a(f'<line x1="160" y1="340" x2="260" y2="340" stroke-width="3" {_d(.9)}/>')
    a(f'<line x1="240" y1="300" x2="420" y2="300" stroke-width="3" {_d(1.0)}/>')
    # roof
    a(f'<path d="M232 200 L290 140 L348 200 Z" {_d(1.1)}/>')
    a(f'<line x1="250" y1="200" x2="330" y2="200" {_d(1.1)}/>')
    # guardrails
    for x in range(256, 330, 12):
        a(f'<line x1="{x}" y1="300" x2="{x}" y2="262" stroke-width="1.2" {_d(1.2)}/>')
    a(f'<line x1="250" y1="262" x2="330" y2="262" {_d(1.2)}/>')
    # slide from high deck
    a(f'<path d="M410 300 C450 300 470 330 490 380 C500 410 515 425 548 428" stroke-width="3" {_d(1.3)}/>')
    a(f'<path d="M420 286 C460 288 482 322 500 372 C510 400 524 414 552 416" {_d(1.35)}/>')
    # steps / climber
    a(f'<path d="M170 340 L120 440" {_d(1.4)}/><path d="M186 340 L136 440" {_d(1.4)}/>')
    for i in range(1, 5):
        y = 340 + i*20; x1 = 170 - i*10; a(f'<line x1="{x1}" y1="{y}" x2="{x1+16}" y2="{y}" {_d(1.45)}/>')
    # swing beam
    a(f'<path d="M60 440 L90 250 L120 440" {_d(1.5)}/><line x1="90" y1="250" x2="170" y2="250" stroke-width="3" {_d(1.55)}/>')
    a(f'<line x1="118" y1="252" x2="118" y2="395" stroke-width="1.4" {_d(1.6)}/><line x1="142" y1="252" x2="142" y2="395" stroke-width="1.4" {_d(1.6)}/>')
    a(f'<rect x="112" y="395" width="36" height="7" rx="3" {_d(1.65)}/>')
    a('</g>')
    # callouts (yellow)
    a(f'<g fill="none" stroke="{Y}" stroke-width="1.6" stroke-linecap="round">')
    a(f'<line x1="440" y1="300" x2="440" y2="440" stroke-dasharray="5 5" {_d(1.9)}/>')
    a(f'<path d="M434 306l6-6 6 6M434 434l6 6 6-6" {_d(1.9)}/>')
    a(f'<line x1="410" y1="560" x2="560" y2="560" {_d(2.0)}/><path d="M416 554l-6 6 6 6M554 554l6 6-6 6" {_d(2.0)}/>')
    a(f'<line x1="410" y1="550" x2="410" y2="570" {_d(2.0)}/><line x1="560" y1="550" x2="560" y2="570" {_d(2.0)}/>')
    a('</g>')
    t = f'font-family="Archivo,sans-serif" font-weight="800" letter-spacing="1.5"'
    a(f'<g fill="{Y}" font-size="13" {t}>')
    a(f'<text x="450" y="378" class="pop" style="--d:2.2s">FALL HEIGHT</text>')
    a(f'<text x="436" y="590" class="pop" style="--d:2.3s">USE ZONE 6 FT MIN.</text>')
    a(f'<text x="44" y="498" class="pop" style="--d:2.4s" fill="{W}" font-size="11">PROTECTIVE SURFACING</text>')
    a(f'<text x="200" y="548" class="pop" style="--d:2.5s" fill="{W}" font-size="11">FOOTINGS PER MANUFACTURER</text>')
    a('</g>')
    a(f'<circle cx="440" cy="300" r="7" fill="{Y}" class="pulse"/><circle cx="290" cy="140" r="5" fill="{Y}" class="pulse" style="animation-delay:.8s"/>')
    a(f'<text x="22" y="40" fill="#8fa3dc" font-size="11" {t}>SHEET PG-01 · CONCEPTUAL · NOT FOR CONSTRUCTION</text>')
    a('</svg>')
    return "".join(a for a in g)


def page_art(kind):
    """Small blueprint illustration for inner-page heroes."""
    s = f'<svg viewBox="0 0 320 320" class="draw" aria-hidden="true"><g fill="none" stroke="{B}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    s += f'<circle cx="160" cy="160" r="140" stroke-dasharray="4 8" opacity=".5"/><circle cx="160" cy="160" r="110" opacity=".25"/>'
    shapes = {
     "inspect": f'<rect x="100" y="70" width="120" height="170" rx="10"/><path d="M130 70v-14h60v14"/><path d="M125 120l15 15 30-30" stroke="{Y}" stroke-width="3"/><path d="M125 175h70M125 200h50"/><circle cx="215" cy="215" r="34" stroke="{Y}"/><path d="M240 240l30 30" stroke="{Y}" stroke-width="4"/>',
     "drop": f'<line x1="160" y1="40" x2="160" y2="170" stroke-dasharray="6 6"/><circle cx="160" cy="70" r="26" stroke="{Y}" stroke-width="3"/><path d="M60 250h200"/><path d="M60 270h200" stroke-dasharray="5 5"/><path d="M150 230l10 15 10-15" stroke="{Y}"/><path d="M80 200c20-30 40 30 60 0s40 30 60 0 40 30 60 0" stroke="{Y}" opacity=".8"/>',
     "build": f'<path d="M70 250h180M90 250V140l40-40 40 40v110M90 180h80M170 150h60l20 40M230 150v100"/><path d="M60 270h200" stroke-dasharray="5 5" stroke="{Y}"/>',
     "gazebo": f'<path d="M50 140l110-70 110 70z"/><path d="M70 140v110M250 140v110M120 140v110M200 140v110M40 250h240"/><path d="M160 70v-20" stroke="{Y}"/><path d="M60 270h200" stroke-dasharray="5 5" stroke="{Y}"/>',
     "hoop": f'<path d="M110 270V80h60"/><rect x="160" y="60" width="90" height="60" rx="4"/><path d="M185 120h40l-8 40h-24z" stroke="{Y}"/><path d="M80 270h70"/><rect x="95" y="270" width="30" height="30" stroke-dasharray="4 4" stroke="{Y}"/>',
     "tramp": f'<ellipse cx="160" cy="150" rx="120" ry="34"/><path d="M50 160l8 90M270 160l-8 90M110 182l-4 70M210 182l4 70M40 250h240"/><path d="M160 60v60" stroke="{Y}" stroke-dasharray="5 5"/>',
     "fitness": f'<path d="M60 160h200"/><rect x="70" y="110" width="22" height="100" rx="4" stroke="{Y}"/><rect x="228" y="110" width="22" height="100" rx="4" stroke="{Y}"/><rect x="96" y="125" width="16" height="70" rx="3"/><rect x="208" y="125" width="16" height="70" rx="3"/>',
     "chair": f'<rect x="100" y="60" width="120" height="110" rx="8"/><rect x="80" y="170" width="160" height="40" rx="6" stroke="{Y}"/><path d="M100 210v60M220 210v60"/>',
     "commercial": f'<path d="M50 260V110l80-30v180M130 130h120v130M40 260h240"/><path d="M75 130h25M75 170h25M75 210h25M160 160h25M210 160h25M160 210h25M210 210h25" stroke="{Y}"/>',
     "map": f'<path d="M50 100l70-30 80 30 70-30v170l-70 30-80-30-70 30z"/><path d="M120 70v170M200 100v170"/><path d="M60 200c40-20 70 10 100-10s60-20 100-30" stroke="{Y}" stroke-width="3"/><circle cx="150" cy="160" r="8" stroke="{Y}"/>',
     "book": f'<path d="M60 80h80a20 20 0 0 1 20 20v160a20 20 0 0 0-20-20H60z"/><path d="M260 80h-80a20 20 0 0 0-20 20v160a20 20 0 0 1 20-20h80z"/><path d="M80 120h50M80 150h50M190 120h50M190 150h50" stroke="{Y}"/>',
     "scale": f'<path d="M160 60v200M110 260h100M70 100h180"/><path d="M70 100l-30 70a30 30 0 0 0 60 0zM250 100l-30 70a30 30 0 0 0 60 0z" stroke="{Y}"/>',
     "layers": f'<path d="M160 70l120 55-120 55-120-55z"/><path d="M40 160l120 55 120-55M40 200l120 55 120-55" stroke="{Y}"/>',
     "people": f'<circle cx="120" cy="110" r="30"/><circle cx="210" cy="120" r="24"/><path d="M60 250c0-50 30-80 60-80s60 30 60 80M170 250c0-40 20-70 40-70s40 30 40 70" stroke="{Y}"/>',
     "access": f'<circle cx="160" cy="70" r="18"/><path d="M100 110l60 12 60-12M160 122v50l-35 70M160 172l35 70" stroke="{Y}"/><path d="M50 270h220" stroke-dasharray="5 5"/>',
    }
    s += shapes.get(kind, shapes["build"]) + '</g></svg>'
    return s


# ---------------- Interactive safety diagram ----------------
DIAGRAM = {
 "surfacing": {"tag": "Impact protection", "title": "Protective surfacing", "view": "section",
   "body": "Most serious playground injuries come from falls to the ground, so the surface under and around equipment matters as much as the equipment. Grass, packed dirt, concrete and asphalt are not protective surfaces.",
   "facts": ["Loose fill compresses at least 25% over time, so about 12 in. installed gives about 9 in. in use (CPSC).",
             "Keep at least 9 in. of loose fill, or 6 in. for shredded rubber (CPSC).",
             "Engineered wood fiber and unitary rubber should be backed by the product's ASTM F1292 test data at the fall height."],
   "src": "Source: CPSC Public Playground Safety Handbook (Pub. 325); ASTM F1292."},
 "usezone": {"tag": "Layout", "title": "Use zone", "view": "plan",
   "body": "The use zone is the area under and around equipment where a child could land after falling or jumping. It has to be clear of obstacles and covered with protective surfacing.",
   "facts": ["At least 6 ft in every direction from public equipment (CPSC).",
             "Equipment with platforms over 30 in. high is spaced at least 9 ft apart (CPSC).",
             "We lay the zone out on the ground before assembly starts, not after."],
   "src": "Source: CPSC Public Playground Safety Handbook, section 5."},
 "swing": {"tag": "Layout", "title": "Swing zones", "view": "plan",
   "body": "Swings need more room than anything else on a playground, because a child can leave the seat at the top of the arc.",
   "facts": ["To-fro swings: clear zone of twice the pivot height to the front and to the rear (CPSC).",
             "Tire swings: 6 ft plus the chain length in every direction from the pivot (CPSC).",
             "Swing zones should not overlap any other use zone."],
   "src": "Source: CPSC Public Playground Safety Handbook, section 5.3."},
 "footing": {"tag": "Below grade", "title": "Footings and anchoring", "view": "section",
   "body": "Posts are set in concrete footings or anchored exactly as the manufacturer specifies: depth, diameter and hardware. On the Gulf Coast, soft clay and saturated soil after heavy rain are good reasons not to cut corners here.",
   "facts": ["We follow the manufacturer's installation instructions for footing size, depth and cure time.",
             "Footings and anchors should be buried or covered so they can't trip a child (CPSC).",
             "Anything below grade is checked before the surfacing goes in, when it can still be seen."],
   "src": "Sources: manufacturer installation instructions; CPSC handbooks (Pubs. 324 and 325)."},
 "drain": {"tag": "Below grade", "title": "Drainage", "view": "section",
   "body": "Standing water washes out loose fill, softens soil around footings and shortens the life of the surface. A playground pad needs somewhere for water to go.",
   "facts": ["Site grading and a free-draining base under the surfacing are planned before the equipment goes up.",
             "Where a site holds water, we talk through options such as a gravel base, drainage fabric or a drain line.",
             "After storms, check for washouts under swings and slide exits first."],
   "src": "General installation practice; follow the surfacing manufacturer's base and drainage requirements."},
 "fallheight": {"tag": "Measurement", "title": "Fall height", "view": "plan",
   "body": "Fall height is the vertical distance from the highest designated play surface down to the protective surface beneath it. It sets how much impact protection the surface must give.",
   "facts": ["The surface must be rated for at least the fall height of the equipment above it (ASTM F1292).",
             "For swings, fall height is the height of the pivot point.",
             "We can field-test installed surfacing at the fall height and report HIC and g-max."],
   "src": "Sources: CPSC Public Playground Safety Handbook; ASTM F1292 and F3313."},
 "slide": {"tag": "Equipment", "title": "Slide exit", "view": "plan",
   "body": "The slide exit is one of the busiest spots on any playground and one of the first places loose fill gets kicked out.",
   "facts": ["The use zone in front of a slide exit extends farther as the slide gets taller (CPSC).",
             "Slide exits should be kept clear of other equipment and traffic.",
             "We check the surface depth at slide exits on every inspection."],
   "src": "Source: CPSC Public Playground Safety Handbook, section 5.3.6."},
 "hardware": {"tag": "Equipment", "title": "Hardware and openings", "view": "plan",
   "body": "Loose bolts, protruding hardware, open S-hooks and openings that can trap a child's head are among the hazards a certified inspector looks for on every structure.",
   "facts": ["Every connection is tightened and checked against the manufacturer's instructions at completion.",
             "Openings between 3.5 and 9 in. can be a head entrapment hazard (CPSC).",
             "Protrusions and open hooks are fixed before children use the equipment."],
   "src": "Source: CPSC Public Playground Safety Handbook, sections 2 and 5."},
 "access": {"tag": "Accessibility", "title": "Accessible route", "view": "plan",
   "body": "New and altered public play areas must have accessible routes that let children who use wheelchairs or walkers reach the play components.",
   "facts": ["Surfaces on accessible routes must meet ASTM F1951 (2010 ADA Standards, 1008.2.6).",
             "Inside use zones, those surfaces must also meet ASTM F1292 impact limits.",
             "We review play areas against the 2010 ADA Standards for Accessible Design."],
   "src": "Source: 2010 ADA Standards for Accessible Design, sections 240 and 1008."},
}

def diagram_svg():
    o = []
    a = o.append
    a('<svg viewBox="0 0 900 560" class="view-plan" role="img" aria-labelledby="dgt dgd"><title id="dgt">Interactive playground safety diagram</title>'
      '<desc id="dgd">A conceptual playground with numbered points for surfacing, use zone, swing zone, footings, drainage, fall height, slide exit, hardware and accessible route. Choose a point to read about it.</desc>')
    a('<defs><pattern id="ewf" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="10" stroke="#c99a52" stroke-width="3" opacity=".55"/></pattern>'
      '<pattern id="grav" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="2" fill="#8a94b4"/><circle cx="9" cy="8" r="1.6" fill="#6f7aa0"/></pattern>'
      '<linearGradient id="sky" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#12296a"/><stop offset="1" stop-color="#0e2154"/></linearGradient></defs>')
    a('<rect width="900" height="560" fill="url(#sky)"/>')
    # grid
    a('<g stroke="rgba(143,170,255,.08)">' + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="560"/>' for x in range(0, 900, 30)) + "".join(f'<line x1="0" y1="{y}" x2="900" y2="{y}"/>' for y in range(0, 560, 30)) + '</g>')
    # below-grade layer
    a('<g class="layer below">'
      '<rect x="40" y="380" width="820" height="40" fill="url(#ewf)"/><rect x="40" y="420" width="820" height="26" fill="url(#grav)" opacity=".8"/>'
      '<rect x="40" y="446" width="820" height="90" fill="#3a2f2a" opacity=".55"/>'
      '<line x1="40" y1="420" x2="860" y2="420" stroke="#e6ecff" stroke-dasharray="4 4" opacity=".6"/>'
      '<circle cx="760" cy="470" r="11" fill="none" stroke="#8fb0ff" stroke-width="3"/><path d="M760 470 L860 470" stroke="#8fb0ff" stroke-width="3" stroke-dasharray="8 6"/>'
      + "".join(f'<rect x="{x-16}" y="400" width="32" height="96" fill="#9aa6c8" opacity=".55" stroke="#e6ecff"/>' for x in (330, 430, 530, 610)) +
      '<g fill="#e6ecff" font-family="Inter,sans-serif" font-size="12" font-weight="600">'
      '<text x="54" y="404">Protective surfacing (e.g., engineered wood fiber)</text><text x="54" y="438">Free-draining base</text><text x="54" y="500">Compacted subgrade</text>'
      '<text x="650" y="500">Drain line (where needed)</text><text x="360" y="520">Concrete footings per manufacturer</text></g></g>')
    # above-ground layer
    a('<g class="layer above">')
    # use zone dashed outline
    a('<rect x="250" y="250" width="420" height="140" rx="40" fill="rgba(255,194,26,.08)" stroke="#ffc21a" stroke-dasharray="10 8" stroke-width="2"/>')
    a('<rect x="60" y="300" width="170" height="90" rx="30" fill="rgba(91,124,240,.15)" stroke="#5b7cf0" stroke-dasharray="10 8" stroke-width="2"/>')
    # ground line + surfacing top
    a('<rect x="40" y="380" width="820" height="12" fill="#c99a52" opacity=".55"/>')
    a('<g fill="none" stroke="#dbe5ff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">')
    a('<path d="M90 384 L130 210 L170 384"/><line x1="130" y1="210" x2="230" y2="210" stroke-width="7"/>'
      '<line x1="160" y1="212" x2="160" y2="330" stroke-width="2"/><line x1="185" y1="212" x2="185" y2="330" stroke-width="2"/><rect x="152" y="330" width="40" height="8" rx="3" fill="#dbe5ff"/>')
    a('<line x1="330" y1="384" x2="330" y2="230"/><line x1="430" y1="384" x2="430" y2="150"/><line x1="530" y1="384" x2="530" y2="150"/><line x1="610" y1="384" x2="610" y2="230"/>'
      '<line x1="320" y1="290" x2="440" y2="290" stroke-width="7"/><line x1="420" y1="240" x2="620" y2="240" stroke-width="7"/>'
      '<path d="M415 150 L480 95 L545 150 Z" fill="rgba(255,194,26,.25)"/>')
    a('<path d="M610 240 C660 240 690 280 710 330 C722 360 740 376 780 380" stroke-width="7"/>')
    a('<path d="M330 290 L280 384M300 290 L250 384" stroke-width="3"/><path d="M262 360h24M272 340h24M282 320h24M292 300h20" stroke-width="3"/>')
    # ramp accessible route
    a('<path d="M30 520 L250 520" stroke="#7ee0a8" stroke-width="6" stroke-dasharray="2 12"/>')
    a('</g>')
    # fall height dimension
    a('<g stroke="#ffc21a" stroke-width="2" fill="none"><line x1="645" y1="240" x2="645" y2="380" stroke-dasharray="6 5"/><path d="M639 246l6-6 6 6M639 374l6 6 6-6"/></g>')
    a('<text x="655" y="312" fill="#ffc21a" font-family="Archivo,sans-serif" font-weight="800" font-size="13" letter-spacing="1">FALL HEIGHT</text>')
    a('<text x="420" y="270" fill="#ffc21a" font-family="Archivo,sans-serif" font-weight="800" font-size="12" letter-spacing="1" opacity=".85">USE ZONE 6 FT MIN.</text>')
    a('<text x="70" y="294" fill="#9fb3ff" font-family="Archivo,sans-serif" font-weight="800" font-size="12" letter-spacing="1">SWING ZONE</text>')
    a('<text x="34" y="548" fill="#7ee0a8" font-family="Archivo,sans-serif" font-weight="800" font-size="12" letter-spacing="1">ACCESSIBLE ROUTE</text>')
    a('</g>')
    hot = [("surfacing", 1, 200, 392), ("usezone", 2, 670, 270), ("swing", 3, 130, 250), ("footing", 4, 430, 470),
           ("drain", 5, 760, 445), ("fallheight", 6, 645, 210), ("slide", 7, 790, 360), ("hardware", 8, 480, 200), ("access", 9, 260, 520)]
    for key, n, x, y in hot:
        a(f'<g class="hot" data-key="{key}" tabindex="0" role="button" aria-pressed="false" aria-label="{n}. {DIAGRAM[key]["title"]}" transform="translate({x} {y})">'
          f'<circle class="ring pulse" r="20" style="animation-delay:{n*.2:.1f}s"/><circle class="core" r="13"/><text text-anchor="middle" y="5">{n}</text></g>')
    a('</svg>')
    return "".join(o)


# ---------------- Service area map ----------------
TIER1 = {"48201", "48339", "48473", "48157", "48245", "48361", "48199", "22019"}   # regular service
TIER2 = {"48039", "48167", "48071", "48291", "48241", "48351", "48457", "48373", "48407", "48185", "48015",
         "22023", "22011", "22053", "22003", "22115"}   # scheduled trips

CITIES = [  # name, lat, lon, kind
 ("Tomball (base)", 30.097, -95.616, "base"), ("Houston", 29.760, -95.370, ""), ("The Woodlands", 30.166, -95.461, "minor"),
 ("Katy", 29.786, -95.824, "minor"), ("Conroe", 30.312, -95.456, "minor"), ("Baytown", 29.735, -94.977, "minor"),
 ("Beaumont", 30.080, -94.127, ""), ("Port Arthur", 29.885, -93.940, ""), ("Orange", 30.093, -93.736, "minor"),
 ("Lumberton", 30.265, -94.199, "minor"), ("Lake Charles", 30.226, -93.217, ""), ("Sulphur", 30.236, -93.377, "minor"),
 ("DeRidder", 30.846, -93.289, "minor"), ("Jennings", 30.222, -92.657, "minor"), ("Galveston", 29.301, -94.798, "minor"),
]
I10 = [(-95.95, 29.79), (-95.62, 29.785), (-95.37, 29.77), (-95.15, 29.79), (-94.98, 29.80), (-94.68, 29.83), (-94.40, 29.87),
       (-94.20, 29.98), (-94.10, 30.07), (-93.90, 30.10), (-93.74, 30.11), (-93.58, 30.18), (-93.38, 30.22), (-93.22, 30.235),
       (-93.00, 30.22), (-92.66, 30.22), (-92.40, 30.21)]

LON0, LON1, LAT0, LAT1 = -96.45, -92.25, 28.85, 31.35
KX = math.cos(math.radians(30.1))
W_ = 900
H_ = round(W_ * (LAT1 - LAT0) / ((LON1 - LON0) * KX))

def _p(lon, lat):
    x = (lon - LON0) / (LON1 - LON0) * W_
    y = (LAT1 - lat) / (LAT1 - LAT0) * H_
    return x, y

def _ring(coords):
    pts = []; last = None
    for lon, lat in coords:
        x, y = _p(lon, lat); q = (round(x, 1), round(y, 1))
        if q != last: pts.append(q); last = q
    if len(pts) < 3: return ""
    return "M" + " L".join(f"{x} {y}" for x, y in pts) + "Z"

def map_svg(counties, highlight=None):
    o = [f'<svg viewBox="0 0 {W_} {H_}" role="img" aria-labelledby="mpt mpd"><title id="mpt">Service area map</title>'
         f'<desc id="mpd">Map of Greater Houston, Southeast Texas and Southwest Louisiana. Counties and parishes in our regular service area are shaded darker; scheduled-trip areas are lighter. Interstate 10 links the region.</desc>']
    for fips, c in sorted(counties.items()):
        g = c["geom"]; polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = "".join(_ring(poly[0]) for poly in polys)
        tier = " t1" if fips in TIER1 else (" t2" if fips in TIER2 else "")
        if highlight and fips in highlight: tier += " hl"
        kind = "Parish, LA" if fips.startswith("22") else "County, TX"
        o.append(f'<path class="cty{tier}" data-fips="{fips}" data-name="{c["name"]} {kind}" d="{d}"/>')
    # state line approx (Sabine River) drawn as dashed line
    sx = [(-93.70, 31.35), (-93.60, 31.0), (-93.55, 30.70), (-93.73, 30.35), (-93.72, 30.06), (-93.86, 29.93), (-93.84, 29.68)]
    o.append('<path class="state" d="M' + " L".join("%.1f %.1f" % _p(*p) for p in sx) + '"/>')
    o.append('<path class="i10" d="M' + " L".join("%.1f %.1f" % _p(*p) for p in I10) + '"/>')
    x, y = _p(-94.62, 29.885); o.append(f'<text class="lab" x="{x:.0f}" y="{y:.0f}" fill="#ffc21a">I-10</text>')
    for lab, lon, lat in (("TEXAS", -95.9, 31.15), ("LOUISIANA", -93.15, 31.15), ("GULF OF MEXICO", -94.6, 29.05)):
        x, y = _p(lon, lat); o.append(f'<text class="lab" x="{x:.0f}" y="{y:.0f}">{lab}</text>')
    for name, lat, lon, kind in CITIES:
        x, y = _p(lon, lat)
        r = 6 if kind == "base" else (4.5 if kind == "" else 3.5)
        o.append(f'<g class="city {kind}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"/>'
                 f'<text x="{x+8:.1f}" y="{y+4:.1f}">{name}</text></g>')
    o.append('</svg>')
    return "".join(o)

AREAS = {  # key -> label, fips, tier
 "harris": ("Harris County, TX", "48201", 1), "montgomery": ("Montgomery County, TX", "48339", 1), "waller": ("Waller County, TX", "48473", 1),
 "fortbend": ("Fort Bend County, TX", "48157", 1), "jefferson": ("Jefferson County, TX", "48245", 1), "orange": ("Orange County, TX", "48361", 1),
 "hardin": ("Hardin County, TX", "48199", 1), "calcasieu": ("Calcasieu Parish, LA", "22019", 1),
 "brazoria": ("Brazoria County, TX", "48039", 2), "galveston": ("Galveston County, TX", "48167", 2), "chambers": ("Chambers County, TX", "48071", 2),
 "liberty": ("Liberty County, TX", "48291", 2), "jasper": ("Jasper County, TX", "48241", 2), "newton": ("Newton County, TX", "48351", 2),
 "cameron": ("Cameron Parish, LA", "22023", 2), "beauregard": ("Beauregard Parish, LA", "22011", 2), "jeffdavis": ("Jefferson Davis Parish, LA", "22053", 2),
 "allen": ("Allen Parish, LA", "22003", 2), "vernon": ("Vernon Parish, LA", "22115", 2),
}
# ZIP codes we know belong to each place (USPS). Unknown ZIPs fall back to the 3-digit prefix check.
ZIPS = {
 "jefferson": {"Beaumont": "77701 77702 77703 77705 77706 77707 77708 77713", "Port Arthur": "77640 77642", "Nederland": "77627",
               "Port Neches": "77651", "Groves": "77619", "Hamshire": "77622", "Sabine Pass": "77655", "China": "77613", "Nome": "77629"},
 "orange": {"Orange": "77630 77632", "Bridge City": "77611", "Vidor": "77662", "Mauriceville": "77626", "Orangefield": "77639"},
 "hardin": {"Lumberton": "77657", "Silsbee": "77656", "Kountze": "77625", "Sour Lake": "77659"},
 "chambers": {"Winnie": "77665", "Anahuac": "77514", "Mont Belvieu": "77580"},
 "liberty": {"Liberty": "77575", "Dayton": "77535", "Cleveland": "77327", "Hardin": "77561", "Daisetta": "77533"},
 "jasper": {"Jasper": "75951", "Buna": "77612", "Kirbyville": "75956", "Evadale": "77615"},
 "newton": {"Newton": "75966", "Deweyville": "77614", "Burkeville": "75932"},
 "calcasieu": {"Lake Charles": "70601 70605 70607 70615", "Moss Bluff / Lake Charles": "70611", "Sulphur": "70663", "Sulphur / Carlyss": "70665",
               "Westlake": "70669", "Iowa": "70647", "Vinton": "70668", "DeQuincy": "70633", "Starks": "70661", "Bell City": "70630"},
 "cameron": {"Cameron": "70631", "Hackberry": "70645", "Grand Lake": "70607"},
 "beauregard": {"DeRidder": "70634", "Longville": "70652", "Ragley": "70657", "Merryville": "70653", "Singer": "70660"},
 "jeffdavis": {"Jennings": "70546", "Welsh": "70591", "Lake Arthur": "70549", "Elton": "70532", "Roanoke": "70581"},
 "allen": {"Kinder": "70648", "Oberlin": "70655", "Oakdale": "71463"},
 "vernon": {"Leesville": "71446", "New Llano": "71461"},
 "montgomery": {"Tomball / Magnolia": "77355", "Magnolia": "77354", "Conroe": "77301 77302 77303 77304 77306", "The Woodlands": "77380 77381 77382 77384 77385 77386 77387 77389", "Montgomery": "77316 77356", "Willis": "77378"},
 "harris": {"Tomball": "77375 77377", "Cypress": "77429 77433", "Spring": "77373 77379 77388 77386", "Humble": "77338 77339 77346 77396", "Katy": "77449 77450 77493 77494", "Baytown": "77520 77521 77523"},
 "waller": {"Waller": "77484", "Hempstead": "77445", "Brookshire": "77423"},
 "fortbend": {"Sugar Land": "77478 77479 77498", "Richmond": "77406 77407 77469", "Fulshear": "77441", "Missouri City": "77459 77489"},
 "galveston": {"League City": "77573", "Galveston": "77550 77551 77554", "Friendswood": "77546", "Dickinson": "77539", "Texas City": "77590 77591"},
 "brazoria": {"Pearland": "77581 77584", "Alvin": "77511", "Angleton": "77515", "Lake Jackson": "77566"},
}
PREFIX = {"770": "Houston area", "772": "Houston area", "773": "North Houston area", "774": "West Houston area",
          "775": "Houston–Galveston area", "776": "Southeast Texas (Golden Triangle area)", "777": "Beaumont area",
          "706": "Southwest Louisiana (Lake Charles area)"}

def zip_data():
    zips = {}
    for area, places in ZIPS.items():
        for place, zs in places.items():
            for z in zs.split(): zips.setdefault(z, [place, area])
    areas = {k: {"label": v[0], "fips": v[1], "tier": v[2]} for k, v in AREAS.items()}
    return json.dumps({"zips": zips, "areas": areas, "prefixes": PREFIX}, separators=(",", ":"))
