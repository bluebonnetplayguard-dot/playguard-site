// Search engine checks. Run: node tests/test_search.js <path to built assets/equipment-index.json>
const S = require("../static/equip-search.js");
const ix = require(require("path").resolve(process.argv[2]));
const e = new S.Engine(ix);
let fails = 0;
function t(q, opts, fn, label) {
  const r = e.search(q, opts || {}); let ok = false;
  try { ok = fn(r); } catch (x) { ok = false; }
  console.log((ok ? "PASS " : "FAIL ") + label + "  [" + q + "] -> " + r.results.slice(0, 3).map(x => x.d.name).join(" | ") + (r.note ? "  (note: " + r.note.slice(0, 60) + ")" : "") + (r.corrections.length ? " (corrected " + JSON.stringify(r.corrections) + ")" : ""));
  if (!ok) fails++; return r;
}
// unit normalization
const n = S.norm;
[["54 inch", "54in"], ['54"', "54in"], ["54-inch", "54in"], ["54in", "54in"], ["14 ft", "14ft"], ["14-foot", "14ft"], ["10x17", "10x17ft"], ["10 × 17", "10x17ft"], ["54”", "54in"]].forEach(([a, b]) => { const ok = n(a) === b; if (!ok) fails++; console.log((ok ? "PASS " : "FAIL ") + "norm " + JSON.stringify(a) + " -> " + n(a)); });
t("Goaliath 60in Ignite", {}, r => /Ignite/.test(r.results[0].d.name) && r.results[0].why.includes("Exact"), "exact model first");
t("goliath", {}, r => r.results.length && r.results[0].d.brand === "goaliath", "brand alias goliath -> Goaliath");
t("goalrila 72", {}, r => r.results.length && r.results[0].d.brand === "goalrilla" && r.results[0].d.bb === 72, "typo correction goalrila + bare 72 ranks 72 in first");
t("springfre trampoline", {}, r => r.results.length && r.results[0].d.brand === "springfree", "typo springfre");
t("Find me a 54-inch glass basketball goal under $800 with installation in Tomball", {}, r => r.results.every(x => x.d.bb === 54 && x.d.cat === "basketball") && r.filters.place && r.filters.place.name === "Tomball", "54 glass under 800 Tomball");
t("Which basketball goals use direct-burial installation instead of anchor bolts?", {}, r => r.results.length > 0 && r.results.every(x => x.d.concepts.includes("c_directburial") && !x.d.concepts.includes("c_anchor")), "direct burial not anchor");
t("Find a 14-foot trampoline that costs less than $400 to assemble", {}, r => r.results.every(x => x.d.cat === "trampoline" && (x.d.size === 14) && (x.d.price == null || x.d.price < 400)) && !!r.note, "14 ft under 400 (filters hold; note shown)");
t("Compare Goalrilla, Goaliath and Silverback basketball goals", {}, r => r.compare && r.results.every(x => ["goalrilla", "goaliath", "silverback"].includes(x.d.brand)) && new Set(r.results.map(x => x.d.brand)).size >= 2, "compare three brands");
t("Which rectangular trampoline models fit my backyard 30x25 ft", {}, r => r.results.every(x => x.d.concepts.includes("c_rect") && x.d.space), "yard fit rectangular");
t("similar to Goalsetter Contender", {}, r => r.anchor && r.results.length && r.results.every(x => x.d.cat === "basketball"), "similar to a model");
t("similar to XJ-99999", {}, r => r.results.length === 0 && /won't guess/.test(r.note), "unknown model is not guessed");
t("portable hoop", {}, r => r.results.length && r.results.every(x => x.d.concepts.includes("c_portable")), "portable filter");
t("springless", {}, r => r.results.length && r.results.every(x => x.d.brand === "springfree"), "springless concept");
t("", { brand: "lifetime" }, r => r.results.length && r.results.every(x => x.d.brand === "lifetime"), "brand-scoped empty query lists brand");
t("glass", { brand: "first-team" }, r => r.results.every(x => x.d.brand === "first-team"), "brand scope holds");
t("ACON 16 HD", {}, r => r.results[0].d.id === "tr-acon-16-hd", "ACON 16 HD exact");
console.log(fails ? fails + " FAILED" : "all search checks passed"); process.exit(fails ? 1 : 0);
