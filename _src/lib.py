"""Shared helpers: business details, layout pieces, schema."""
import json, html
from urllib.parse import quote as _q
from icons import icon

CFG = json.load(open(__file__.rsplit("/", 1)[0] + "/config.json"))
SITE = CFG["site_url"].rstrip("/")
NAME = CFG["business_name"]          # legal name
BRAND = CFG["short_name"]            # display brand
BC = CFG["businessContact"]            # single source for the business phone
TEL = BC["phone"]; TELD = BC["displayPhone"]; CALL = BC["callLink"]; TEXT = BC["textLink"]; EMAIL = CFG["email"]

def sms(body=None):
    """Text link with a prefilled message. '?&body=' works on both iPhone and Android."""
    body = CFG.get("sms_greeting", "") if body is None else body
    return TEXT + ("?&body=" + _q(body) if body else "")
ADDR = f'{CFG["street"]}, {CFG["suite"]}, {CFG["city"]}, {CFG["state"]} {CFG["zip"]}'

def esc(s): return html.escape(s, quote=True)

def btn(href, text, cls="", ic="arrow"):
    return f'<a class="btn {cls}" href="{href}">{esc(text)}{icon(ic) if ic else ""}</a>'

def tlink(href, text):
    return f'<a class="textlink" href="{href}">{esc(text)}{icon("arrow")}</a>'

def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def steps(items):
    return '<ol class="steps">' + "".join(f"<li><b>{a}</b>{b}</li>" for a, b in items) + "</ol>"

def tiles(items):
    """items: (href, icon, title, text)"""
    return '<ul class="tiles">' + "".join(
        f'<li><a href="{h}"><span class="ico">{icon(i)}</span><span><b>{esc(t)}</b><span>{esc(x)}</span></span></a></li>' for h, i, t, x in items) + "</ul>"

def features(items, dark=False):
    return '<div class="feature-row">' + "".join(
        f'<div class="feature" data-reveal style="--rd:{n*0.08:.2f}s">{icon(i)}<h3>{t}</h3><p>{x}</p></div>' for n, (i, t, x) in enumerate(items)) + "</div>"

def faq_html(faqs):
    return '<div class="faq">' + "".join(
        f'<details><summary>{esc(q)}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in faqs) + "</div>"

def callout(title, text):
    return f'<div class="callout"><b>{title}</b> {text}</div>'

def section(inner, cls="", id_=None, head=None):
    i = f' id="{id_}"' if id_ else ""
    h = ""
    if head:
        eb, h2, lead = (head + (None,))[:3] if len(head) == 2 else head
        h = f'<div class="sec-head" data-reveal><span class="eyebrow">{eb}</span><h2>{h2}</h2>' + (f'<p class="lead">{lead}</p>' if lead else "") + "</div>"
    return f'<section class="sec {cls}"{i}><div class="wrap">{h}{inner}</div></section>'

def aside_box(cta_href="/instant-quote/", cta_text="Request a quote", links=None):
    s = (f'<div class="box navy"><h3>Talk to us directly</h3><p class="small">Texting is fastest. Monday to Friday, 8 AM to 5 PM; text or leave a message after hours and we\'ll get back to you.</p>'
         f'<a class="phone" href="{CALL}">{TELD}</a><div class="btn-row tight">{btn(sms(), "Text for a quote", "", "chat")}{btn(cta_href, cta_text, "btn-ghost on-dark")}</div></div>')
    if links:
        s += '<div class="box"><h3>Related</h3><ul>' + "".join(f'<li><a href="{h}">{esc(t)}</a></li>' for h, t in links) + "</ul></div>"
    s += ('<div class="box"><h3>Led by a certified inspector</h3><p class="small">Owner Brennan Brooks is a Certified Playground Safety Inspector (CPSI) listed on the NRPA national registry.</p>'
          + tlink("/credentials/", "How to verify") + "</div>")
    return '<aside class="aside">' + s + "</aside>"

# ----- structured data -----
def org_schema():
    return {
        "@context": "https://schema.org", "@type": ["LocalBusiness", "HomeAndConstructionBusiness"], "@id": SITE + "/#business",
        "name": NAME, "alternateName": BRAND, "url": SITE + "/", "telephone": TEL, "email": EMAIL,
        "logo": SITE + "/assets/logo.png", "image": SITE + "/assets/og-image.png",
        "description": "Playground installation, CPSI playground safety inspections, ASTM F1292 surfacing impact testing, and professional assembly and installation of playsets, gazebos, sheds, basketball goals, trampolines and fitness equipment in Greater Houston, Southeast Texas and Southwest Louisiana.",
        "address": {"@type": "PostalAddress", "streetAddress": f'{CFG["street"]}, {CFG["suite"]}', "addressLocality": CFG["city"], "addressRegion": CFG["state"], "postalCode": CFG["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": 30.097, "longitude": -95.616},
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": CFG["hours_open"], "closes": CFG["hours_close"]}],
        "founder": {"@type": "Person", "@id": SITE + "/#owner", "name": CFG["owner_name"], "jobTitle": "Owner and Certified Playground Safety Inspector"},
        "foundingDate": CFG["founded"],
        "areaServed": [{"@type": "AdministrativeArea", "name": n} for n in (
            "Harris County, TX", "Montgomery County, TX", "Waller County, TX", "Fort Bend County, TX", "Brazoria County, TX", "Galveston County, TX",
            "Chambers County, TX", "Liberty County, TX", "Jefferson County, TX", "Orange County, TX", "Hardin County, TX", "Jasper County, TX", "Newton County, TX",
            "Calcasieu Parish, LA", "Cameron Parish, LA", "Beauregard Parish, LA", "Jefferson Davis Parish, LA", "Allen Parish, LA", "Vernon Parish, LA")],
        "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Certified Playground Safety Inspector (CPSI)", "credentialCategory": "certification",
                          "recognizedBy": {"@type": "Organization", "name": "National Recreation and Park Association", "url": "https://www.nrpa.org/"}},
        "sameAs": [u for u in (CFG.get("facebook_url"), CFG.get("google_profile_url"), CFG.get("linkedin_url"), CFG.get("bbb_profile_url")) if u],
        "knowsAbout": ["Playground installation", "Playground safety inspection", "ASTM F1487", "ASTM F1292", "ASTM F3313", "CPSC Public Playground Safety Handbook", "Playset assembly", "Gazebo assembly", "Basketball goal installation"],
    }

def breadcrumb_schema(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + h} for i, (h, n) in enumerate(crumbs)]}

def service_schema(name, desc, path, area=None):
    s = {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc, "url": SITE + path,
         "provider": {"@id": SITE + "/#business"}, "serviceType": name}
    s["areaServed"] = area or [{"@type": "State", "name": "Texas"}, {"@type": "State", "name": "Louisiana"}]
    return s

def faq_schema(faqs):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}

def article_schema(title, desc, path, date):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "url": SITE + path,
            "datePublished": date, "dateModified": date, "author": {"@id": SITE + "/#owner", "@type": "Person", "name": CFG["owner_name"]},
            "publisher": {"@id": SITE + "/#business"}, "image": SITE + "/assets/og-image.png"}
