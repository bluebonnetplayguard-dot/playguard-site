"""Checks for the equipment order pages. Run from _src: python3 tests/test_sales.py"""
import json, os, re, subprocess, sys, tempfile, shutil
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = json.load(open(os.path.join(HERE, "data", "equipment.json")))
fails = []
def check(ok, msg):
    if not ok: fails.append(msg)
for u in REG["sellable"]:
    avg = sum(o["price"] for o in u["retail_obs"]) / len(u["retail_obs"])
    check(abs(avg - u["retail_avg"]) < 0.01, f'{u["sku"]}: average wrong')
    check(all(o.get("source") in REG["sources"] for o in u["retail_obs"]), f'{u["sku"]}: price without a source')
def build(mode_p, mode_s, links=None):
    tmp = tempfile.mkdtemp(); src = os.path.join(tmp, "_src"); shutil.copytree(HERE, src, ignore=shutil.ignore_patterns("__pycache__"))
    cfg = json.load(open(os.path.join(src, "config.json"))); cfg.update(equipment_verticals=True, equipment_pricing=mode_p, equipment_sales=mode_s)
    json.dump(cfg, open(os.path.join(src, "config.json"), "w"))
    if links is not None: json.dump(links, open(os.path.join(src, "data", "square_links.json"), "w"))
    subprocess.run([sys.executable, "build.py"], cwd=src, check=True, capture_output=True)
    return tmp
def read(root, p): 
    f = os.path.join(root, p.strip("/"), "index.html"); return open(f).read() if os.path.exists(f) else None
def public_text(root):
    out = []
    for d, _, fs in os.walk(root):
        if "/_src" in d: continue
        for f in fs:
            if f.endswith((".html", ".json", ".txt", ".xml", ".csv")): out.append(open(os.path.join(d, f), errors="ignore").read())
    return "\n".join(out)
r = build("hidden", "draft"); check(read(r, "/basketball-goals/buy/") is None, "hidden pricing still built order page"); shutil.rmtree(r)
r = build("draft", "off"); check(read(r, "/trampolines/buy/") is None, "sales off still built order page"); shutil.rmtree(r)
r = build("draft", "draft", {"silverback-nxt54": {"unit": "https://square.link/u/TEST"}})
h = read(r, "/basketball-goals/buy/"); check(h and 'content="noindex"' in h, "draft order page not noindex")
check("square.link" not in public_text(r), "draft mode exposed a payment link")
check("/buy/" not in open(os.path.join(r, "sitemap.xml")).read(), "draft order page in sitemap")
pub = public_text(r)
for bad in ("idempotency_key", "LKDXPHK5GMS94", "wholesale", "cost_per", "owner_take"):
    check(bad not in pub, f"public files contain {bad}")
cat = open(os.path.join(r, "data", "equipment-catalog.json")).read(); check("margin" not in cat, "catalog contains margin")
m = re.search(r"Silverback NXT 54 In-Ground</b>.*?</tr>", h, re.S); check(m and "$683.96" in m.group(0) and "$1,527.96" in m.group(0), "NXT 54 price math not shown")
shutil.rmtree(r)
r = build("approved", "live", {"silverback-nxt54": {"unit": "https://square.link/u/TEST", "installed": "https://square.link/u/TEST2"}})
h = read(r, "/basketball-goals/buy/"); check('content="noindex"' not in h, "live order page noindex")
check(h.count("square.link/u/TEST") == 2, "live mode did not show the two links")
check("Request unit" in h, "units without links lost the request button")
check(read(r, "/order-received/") and 'content="noindex"' in read(r, "/order-received/"), "order-received page missing or indexed")
shutil.rmtree(r)
print("\n".join(" - " + f for f in fails) if fails else f'sellable {len(REG["sellable"])}; all sales checks passed')
sys.exit(1 if fails else 0)
