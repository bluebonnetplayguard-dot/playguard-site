#!/usr/bin/env python3
"""Checks for the basketball goal and trampoline pages. Run from _src:  python3 tests/test_equipment.py
Builds the site twice into temp folders (flag off and flag on) and checks:
 - flag off: no equipment pages, assets or sitemap entries (live site unchanged)
 - every page: parses, one h1, canonical = own URL, JSON-LD parses, internal links resolve
 - structured data: no Offer on third-party Product nodes; Offer only when pricing is approved and the price is visible on the page;
   brand @ids map to one name; ItemList URLs exist
 - draft pricing: pages are noindex and left out of sitemap.xml and llms.txt
 - data: every model brand exists, every source id resolves, ids are unique
"""
import json, os, re, shutil, subprocess, sys, tempfile
from html.parser import HTMLParser

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAIL = []
def check(cond, msg):
    if not cond: FAIL.append(msg)

class P(HTMLParser):
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "path", "circle", "rect", "line", "polyline", "polygon", "ellipse", "use", "stop"}
    def __init__(s):
        super().__init__(); s.stack = []; s.h1 = 0; s.links = []; s.ld = []; s._ld = False; s.canon = None; s.robots = None; s.errors = []; s.ids = set(); s.text = []
        s.labels_for = set(); s.inputs = []
    def handle_starttag(s, t, a):
        a = dict(a)
        if a.get("id"): s.ids.add(a["id"])
        if t == "h1": s.h1 += 1
        if t == "a" and a.get("href"): s.links.append(a["href"])
        if t == "link" and a.get("rel") == "canonical": s.canon = a.get("href")
        if t == "meta" and a.get("name") == "robots": s.robots = a.get("content")
        if t == "script" and a.get("type") == "application/ld+json": s._ld = True; s.ld.append("")
        if t == "label" and a.get("for"): s.labels_for.add(a["for"])
        if t == "input" and a.get("type") not in ("hidden", "radio", "checkbox", "submit") and a.get("name") != "_gotcha": s.inputs.append(a)
        if t not in s.VOID: s.stack.append(t)
    def handle_endtag(s, t):
        if t in s.VOID: return
        if t == "script": s._ld = False
        if s.stack and s.stack[-1] == t: s.stack.pop()
        elif t in s.stack:
            while s.stack and s.stack[-1] != t: s.errors.append(f"unclosed <{s.stack.pop()}>")
            s.stack.pop()
        else: s.errors.append(f"stray </{t}>")
    def handle_data(s, d):
        if s._ld: s.ld[-1] += d
        else: s.text.append(d)

def build(flag, pricing):
    out = tempfile.mkdtemp(prefix=f"pg-{flag}-{pricing}-")
    work = tempfile.mkdtemp(prefix="pg-src-")
    shutil.copytree(SRC, os.path.join(work, "_src"), ignore=shutil.ignore_patterns("__pycache__", "tests"))
    cfgp = os.path.join(work, "_src", "config.json"); cfg = json.load(open(cfgp))
    cfg["equipment_verticals"] = flag; cfg["equipment_pricing"] = pricing; json.dump(cfg, open(cfgp, "w"))
    subprocess.run([sys.executable, "build.py", out], cwd=os.path.join(work, "_src"), check=True, capture_output=True)
    return out

def pages(root):
    for d, _, fs in os.walk(root):
        for f in fs:
            if f == "index.html" or f == "404.html": yield os.path.join(d, f)

def walk_ld(node, fn):
    if isinstance(node, dict):
        fn(node); [walk_ld(v, fn) for v in node.values()]
    elif isinstance(node, list): [walk_ld(v, fn) for v in node]

def audit(root, pricing):
    sm = open(os.path.join(root, "sitemap.xml")).read(); llms = open(os.path.join(root, "llms.txt")).read()
    brand_names = {}
    n = 0
    for fp in pages(root):
        rel = "/" + os.path.relpath(fp, root).replace("index.html", "").replace(os.sep, "/")
        html = open(fp, encoding="utf-8").read(); p = P(); p.feed(html)
        is_redirect = 'http-equiv="refresh"' in html
        equip = rel.startswith("/basketball-goals/") or rel.startswith("/trampolines/")
        if is_redirect: continue
        n += 1
        check(not p.errors, f"{rel}: HTML nesting {p.errors[:3]}")
        if rel != "/404.html": check(p.h1 == 1, f"{rel}: {p.h1} h1 elements")
        if rel != "/404.html": check(p.canon == "https://playguardpros.com" + rel, f"{rel}: canonical {p.canon}")
        for i in p.inputs:
            if i.get("id"): check(i["id"] in p.labels_for or i.get("aria-label"), f"{rel}: input #{i['id']} has no label")
        for h in p.links:
            if h.startswith("/") and not h.startswith("//"):
                path = h.split("#")[0].split("?")[0]
                target = os.path.join(root, path.lstrip("/"))
                ok = os.path.exists(target if not path.endswith("/") else os.path.join(target, "index.html")) or os.path.exists(target)
                check(ok, f"{rel}: broken link {h}")
        for raw in p.ld:
            try: data = json.loads(raw)
            except Exception as e: check(False, f"{rel}: JSON-LD parse error {e}"); continue
            def fn(node):
                t = node.get("@type")
                if t == "Product": check("offers" not in node, f"{rel}: Product has offers (third-party equipment must not be offered)")
                if t == "Offer":
                    check(pricing == "approved", f"{rel}: Offer present while pricing is {pricing}")
                    check(f'${node.get("price")}' in html, f"{rel}: Offer price {node.get('price')} not visible on page")
                if t == "Brand" and node.get("@id"):
                    prev = brand_names.setdefault(node["@id"], node.get("name")); check(prev == node.get("name"), f"brand id {node['@id']} has two names")
                if t == "ListItem" and node.get("url", "").startswith("https://playguardpros.com/"):
                    u = node["url"].replace("https://playguardpros.com", ""); check(os.path.exists(os.path.join(root, u.lstrip("/"), "index.html")), f"{rel}: ItemList url missing {u}")
            walk_ld(data, fn)
        if equip:
            if pricing == "draft":
                check(p.robots == "noindex", f"{rel}: draft page should be noindex")
                check("https://playguardpros.com" + rel not in sm, f"{rel}: draft page in sitemap")
                check("https://playguardpros.com" + rel not in llms, f"{rel}: draft page in llms.txt")
            else:
                check("https://playguardpros.com" + rel in sm, f"{rel}: missing from sitemap")
            if pricing == "hidden": check("Draft" not in html and not re.search(r"\$\d{3} installed", html), f"{rel}: price shown while hidden")
    return n

def data_checks():
    reg = json.load(open(os.path.join(SRC, "data", "equipment.json")))
    brands = {b["id"] for b in reg["brands"]}; ids = set()
    for m in reg["models"]:
        check(m["brand"] in brands, f"model {m['id']} unknown brand"); check(m["id"] not in ids, f"duplicate id {m['id']}"); ids.add(m["id"])
        for s in m.get("sources", []): check(s in reg["sources"], f"{m['id']} unknown source {s}")
        if m.get("foundation"): check(m["foundation"] in {f["id"] for f in reg["foundations"]}, f"{m['id']} unknown foundation")
    for f in reg["foundations"] + reg["clearance"]:
        for s in f["sources"]: check(s in reg["sources"], f"{f['id']} unknown source {s}")
    for b in reg["brands"]:
        for s in b["sources"]: check(s in reg["sources"], f"brand {b['id']} unknown source {s}")
    return len(reg["models"])

if __name__ == "__main__":
    nm = data_checks()
    off = build(False, "hidden")
    check(not os.path.exists(os.path.join(off, "basketball-goals")) and not os.path.exists(os.path.join(off, "trampolines")), "flag off still built equipment pages")
    check(not os.path.exists(os.path.join(off, "assets", "equipment-index.json")), "flag off still wrote search index")
    check("basketball-goals/" not in open(os.path.join(off, "sitemap.xml")).read(), "flag off sitemap lists equipment pages")
    counts = {}
    for pricing in ("hidden", "draft", "approved"):
        root = build(True, pricing); counts[pricing] = audit(root, pricing)
        ix = json.load(open(os.path.join(root, "assets", "equipment-index.json")))
        check(all(d["price"] is None for d in ix["docs"]) == (pricing == "hidden"), f"index prices wrong for {pricing}")
        cat = open(os.path.join(root, "data", "equipment-catalog.json")).read()
        check(("installation_price_usd" in cat) == (pricing == "approved"), f"catalog prices wrong for {pricing}")
        for bad in ("margin", "wholesale", "internal", "cost_per", "supplier"):
            check(bad not in cat.lower() and bad not in json.dumps(ix).lower(), f"public data contains '{bad}' ({pricing})")
    counts["off"] = audit(off, "hidden")
    print(f"models {nm}; pages checked: off {counts['off']}, hidden {counts['hidden']}, draft {counts['draft']}, approved {counts['approved']}")
    if FAIL:
        print(f"{len(FAIL)} FAILURES"); [print(" -", f) for f in FAIL[:60]]; sys.exit(1)
    print("all checks passed")
