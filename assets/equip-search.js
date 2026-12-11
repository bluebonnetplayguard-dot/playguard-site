/* PlayGuard equipment search: basketball goals and trampolines.
   Hybrid retrieval with no server: exact model/SKU match first, then BM25 over field-weighted tokens,
   with unit normalization, domain synonyms (concept expansion), fuzzy spelling correction and
   plain-English filters (size, material, mount type, price, place, yard size, "similar to", "compare").
   Works in the browser (window.PGSearch) and in Node for tests (module.exports). */
(function (root) {
  "use strict";
  var STOP = "a an the and or of for to with my me i we our in on at by is are be find show which what that this these those can does do need want please any some under below less than over above more cost costs install installation installed assemble assembly price prices goal goals hoop hoops system systems basketball trampoline trampolines model models near get from instead similar like compare vs versus about yard backyard fit fits space room use uses using".split(" ");
  var STOPSET = {}; STOP.forEach(function (w) { STOPSET[w] = 1; });
  // concept groups: every phrase on the left maps to the concept token on the right
  var CONCEPTS = [
    [["in-ground", "in ground", "inground", "ingound", "permanent"], "c_inground"],
    [["direct burial", "direct-burial", "directburial", "set in concrete", "cemented"], "c_directburial"],
    [["anchor bolt", "anchor bolts", "anchor kit", "anchor system", "j-bolt", "j bolt", "ground sleeve", "sleeve"], "c_anchor"],
    [["bolt-down", "bolt down", "boltdown", "anchor plate", "base plate"], "c_boltdown"],
    [["portable", "rolling", "movable", "moveable", "wheeled"], "c_portable"],
    [["wall mount", "wall-mount", "wall mounted", "roof mount", "backboard and rim", "backboard & rim"], "c_wallmount"],
    [["poolside", "pool side", "pool"], "c_poolside"],
    [["tempered glass", "glass"], "c_glass"],
    [["acrylic"], "c_acrylic"],
    [["polycarbonate", "poly carbonate", "plastic"], "c_poly"],
    [["springless", "spring-free", "spring free", "no springs", "rod", "rods", "flexible rods"], "c_springless"],
    [["rectangular", "rectangle", "rect", "olympic"], "c_rect"],
    [["round", "circle", "circular"], "c_round"],
    [["oval"], "c_oval"], [["square"], "c_square"], [["mini", "toddler", "kids small"], "c_mini"],
    [["enclosure", "safety net", "net"], "c_enclosure"],
    [["in-ground trampoline", "inground trampoline", "sunken", "below ground", "pit"], "c_tramp_inground"]
  ];
  var CITIES = null; // filled from index.places

  function norm(q) {
    q = String(q || "").toLowerCase();
    q = q.replace(/[“”″]/g, '"').replace(/[‘’′]/g, "'").replace(/×/g, "x").replace(/™|®/g, "");
    q = q.replace(/(\d+(?:\.\d+)?)\s*(?:"|''|-?\s?inches|-?\s?inch|\s?in\.|-?in\b)/g, "$1in");
    q = q.replace(/(\d+(?:\.\d+)?)\s*(?:'|-?\s?feet|-?\s?foot|\s?ft\.|-?ft\b)/g, "$1ft");
    q = q.replace(/(\d+)\s*(?:ft)?\s*(?:x|by)\s*(\d+)\s*(ft)?/g, function (m, a, b) { return a + "x" + b + "ft"; });
    return q.replace(/\s+/g, " ").trim();
  }
  function conceptsOf(q) {
    var out = [], s = " " + q.replace(/[^a-z0-9& -]+/g, " ").replace(/\s+/g, " ") + " ";
    CONCEPTS.forEach(function (c) { c[0].forEach(function (p) { if (s.indexOf(" " + p + " ") >= 0 || s.indexOf(" " + p + "s ") >= 0) { if (out.indexOf(c[1]) < 0) out.push(c[1]); } }); });
    return out;
  }
  function tokens(q) { return q.replace(/[^a-z0-9.$x ]+/g, " ").split(" ").filter(function (t) { return t && !STOPSET[t]; }); }
  function lev(a, b, max) { // Damerau-Levenshtein (optimal string alignment) with early exit
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) d[0][j] = j;
    for (i = 1; i <= a.length; i++) {
      var best = 99;
      for (j = 1; j <= b.length; j++) {
        var c = a[i - 1] === b[j - 1] ? 0 : 1;
        d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
        if (d[i][j] < best) best = d[i][j];
      }
      if (best > max) return max + 1;
    }
    return d[a.length][b.length];
  }

  function Engine(index) {
    this.ix = index; this.docs = index.docs; this.N = this.docs.length;
    var df = {}, total = 0, self = this;
    this.docs.forEach(function (d) {
      d._tf = {}; var len = 0;
      Object.keys(d.f).forEach(function (field) {
        var w = index.weights[field] || 1;
        tokens(norm(d.f[field])).forEach(function (t) { d._tf[t] = (d._tf[t] || 0) + w; len += w; });
      });
      (d.concepts || []).forEach(function (c) { d._tf[c] = (d._tf[c] || 0) + 2; len += 2; });
      d._len = len; total += len;
      Object.keys(d._tf).forEach(function (t) { df[t] = (df[t] || 0) + 1; });
    });
    this.df = df; this.avg = total / Math.max(1, this.N);
    this.vocab = Object.keys(df);
    CITIES = index.places || [];
  }
  Engine.prototype.idf = function (t) { var n = this.df[t] || 0; return Math.log(1 + (this.N - n + 0.5) / (n + 0.5)); };
  Engine.prototype.bm25 = function (d, qt) {
    var k1 = 1.2, b = 0.75, s = 0;
    for (var i = 0; i < qt.length; i++) {
      var t = qt[i].t, tf = d._tf[t]; if (!tf) continue;
      s += qt[i].w * this.idf(t) * (tf * (k1 + 1)) / (tf + k1 * (1 - b + b * d._len / this.avg));
    }
    return s;
  };
  Engine.prototype.correct = function (t) {
    if (this.df[t] || t.length < 4 || /\d/.test(t)) return null;
    var max = t.length >= 7 ? 2 : 1, best = null, bd = 9;
    for (var i = 0; i < this.vocab.length; i++) {
      var v = this.vocab[i]; if (v.charAt(0) === "c" && v.charAt(1) === "_") continue;
      var dd = lev(t, v, max); if (dd <= max && (dd < bd || (dd === bd && (this.df[v] > this.df[best])))) { bd = dd; best = v; }
    }
    return best;
  };
  // plain-English filters
  Engine.prototype.parse = function (raw) {
    var q = norm(raw), f = { notes: [] }, m;
    if ((m = q.match(/(?:under|below|less than|max(?:imum)?|up to|<=?)\s*\$?\s*(\d[\d,]*)/))) { f.maxPrice = +m[1].replace(/,/g, ""); }
    if ((m = q.match(/\b(\d{2})in\b/))) f.backboard = +m[1];
    if ((m = q.match(/\b(\d{1,2})ft\b/)) && !/x\d/.test(m[0])) f.size = +m[1];
    if ((m = q.match(/(?:yard|backyard|space|area|lot)[^0-9]{0,30}(\d{1,3})x(\d{1,3})ft/)) || (m = q.match(/(\d{1,3})x(\d{1,3})ft[^a-z]{0,3}(?:yard|backyard|space|area)/))) { f.yard = [+m[1], +m[2]]; }
    else if ((m = q.match(/\b(\d{1,2})x(\d{1,2})ft\b/))) f.dims = [+m[1], +m[2]];
    if ((m = q.match(/\b(7\d{4})\b/))) f.zip = m[1];
    for (var i = 0; i < CITIES.length; i++) { if ((" " + q + " ").indexOf(" " + CITIES[i].name.toLowerCase() + " ") >= 0) { f.place = CITIES[i]; break; } }
    if (!f.place && f.zip) { for (i = 0; i < CITIES.length; i++) if ((CITIES[i].zips || []).indexOf(f.zip) >= 0) { f.place = CITIES[i]; break; } }
    if (/\bsimilar to\b|\blike (?:the|my)\b|\bequivalent\b/.test(q)) f.similar = q.replace(/.*(?:similar to|like the|like my|equivalent to)\s*/, "");
    if (/\bcompare\b|\bvs\.?\b|\bversus\b/.test(q)) f.compare = true;
    if (/basketball|hoop|goal|backboard|rim/.test(q)) f.cat = "basketball";
    if (/trampoline|tramp\b|bounce/.test(q)) f.cat = f.cat ? null : "trampoline";
    if (/\binstead of\b/.test(q)) { var parts = q.split(/\binstead of\b/); f.concepts = conceptsOf(parts[0]); f.notConcepts = conceptsOf(parts[1]); }
    else f.concepts = conceptsOf(q);
    f.q = q; return f;
  };
  Engine.prototype.fits = function (d, f) {
    if (f.cat && d.cat !== f.cat) return false;
    if (this.scopeBrand && d.brand !== this.scopeBrand) return false;
    if (f.backboard && d.bb && Math.abs(d.bb - f.backboard) > 0) return false;
    if (f.backboard && !d.bb && d.cat === "basketball") return false;
    if (f.size && d.size && d.size !== f.size) return false;
    if (f.size && !d.size && d.cat === "trampoline") return false;
    if (f.maxPrice && d.price != null && d.price > f.maxPrice) return false;
    var hard = ["c_inground", "c_directburial", "c_boltdown", "c_portable", "c_wallmount", "c_poolside", "c_glass", "c_springless", "c_rect", "c_round", "c_oval", "c_square"];
    for (var i = 0; i < (f.concepts || []).length; i++) { var c = f.concepts[i]; if (hard.indexOf(c) >= 0 && (d.concepts || []).indexOf(c) < 0) return false; }
    for (i = 0; i < (f.notConcepts || []).length; i++) { if ((d.concepts || []).indexOf(f.notConcepts[i]) >= 0) return false; }
    if (f.yard) { if (!d.space) return false; var y = f.yard.slice().sort(function (a, b) { return b - a; }), s = d.space.slice().sort(function (a, b) { return b - a; }); if (s[0] > y[0] || s[1] > y[1]) return false; }
    return true;
  };
  Engine.prototype.search = function (raw, opts) {
    opts = opts || {}; this.scopeBrand = opts.brand || null;
    var f = this.parse(raw), self = this, out = [], corrections = [];
    if (opts.cat) f.cat = opts.cat;
    // 1. exact model / SKU / alias match ranks first
    var qn = f.q.replace(/[^a-z0-9]/g, "");
    var exact = this.docs.filter(function (d) { return (d.keys || []).some(function (k) { return (k.length >= 4 && qn.indexOf(k) >= 0) || (qn.length >= 8 && k.indexOf(qn) === 0); }); });
    // 2. "similar to <model>"
    if (f.similar) {
      var sn = norm(f.similar).replace(/[^a-z0-9]/g, ""), anchor = null;
      this.docs.forEach(function (d) { if (!anchor && (d.keys || []).some(function (k) { return (k.length >= 4 && sn.indexOf(k) >= 0) || (sn.length >= 6 && k.indexOf(sn) >= 0); })) anchor = d; });
      if (!anchor) return { filters: f, results: [], note: "We couldn't match that model number to our records, so we won't guess. Send us a photo of the box label and we'll identify it.", corrections: [] };
      var kind = ["c_portable", "c_inground", "c_wallmount", "c_poolside", "c_springless", "c_rect", "c_round"].filter(function (c) { return (anchor.concepts || []).indexOf(c) >= 0; });
      var sim = this.docs.filter(function (d) { return d !== anchor && d.cat === anchor.cat && kind.every(function (c) { return (d.concepts || []).indexOf(c) >= 0; }); })
        .map(function (d) { var s = 1; if (anchor.bb && d.bb) s += 1 - Math.min(1, Math.abs(anchor.bb - d.bb) / 12); if (anchor.size && d.size) s += 1 - Math.min(1, Math.abs(anchor.size - d.size) / 4); if (d.brand !== anchor.brand) s += .1; return { d: d, s: s, why: "Same type as " + anchor.name }; })
        .sort(function (a, b) { return b.s - a.s; }).slice(0, opts.limit || 12);
      return { filters: f, anchor: anchor, results: sim, corrections: [] };
    }
    // 3. ranked retrieval: BM25 + concept expansion + spelling correction
    var qt = [];
    tokens(f.q).forEach(function (t) {
      if (/^\$?\d[\d,]*$/.test(t)) return;
      if (self.df[t]) qt.push({ t: t, w: 1 });
      else { var c = self.correct(t); if (c) { qt.push({ t: c, w: .8 }); corrections.push([t, c]); } }
    });
    (f.concepts || []).forEach(function (c) { qt.push({ t: c, w: 1.4 }); });
    if (f.backboard) qt.push({ t: f.backboard + "in", w: 1 });
    if (f.size) qt.push({ t: f.size + "ft", w: 1 });
    if (!f.backboard && !f.size) { // bare numbers: "goalrila 72" means a 72 in backboard, "springfree 14" a 14 ft trampoline (ranking boost, not a filter)
      (f.q.match(/\b\d{1,2}\b/g) || []).forEach(function (n) { n = +n; if (f.cat !== "trampoline" && n >= 32 && n <= 72) qt.push({ t: n + "in", w: 1.2 }); else if (f.cat !== "basketball" && n >= 6 && n <= 17) qt.push({ t: n + "ft", w: 1.2 }); });
    }
    var brandTerms = qt.filter(function (x) { return self.ix.brandTokens.indexOf(x.t) >= 0; }).map(function (x) { return x.t; });
    var compareBrands = f.compare && brandTerms.length > 1;
    this.docs.forEach(function (d) {
      if (!self.fits(d, f)) return;
      var s = self.bm25(d, qt), why = [];
      if (exact.indexOf(d) >= 0) { s += 100; why.push("Exact model match"); }
      if (compareBrands && brandTerms.some(function (b) { return d._tf[b]; })) s += 5;
      if (d.verified && s > 0) s += .3;
      if (s > 0 || (qt.length === 0 && (f.cat || self.scopeBrand || f.backboard || f.size || f.yard))) out.push({ d: d, s: s, why: why.join(", ") });
    });
    if (compareBrands) out = out.filter(function (r) { return brandTerms.some(function (b) { return r.d._tf[b]; }); });
    out.sort(function (a, b) { return b.s - a.s || (a.d.price || 9e9) - (b.d.price || 9e9); });
    var res = { filters: f, results: out.slice(0, opts.limit || 24), total: out.length, corrections: corrections };
    if (f.maxPrice) res.note = "Price limits apply to our installation price. Equipment prices vary by retailer, so we don't filter by them.";
    if (f.yard) res.note = "Yard fit uses manufacturer footprints plus the larger clearance the manufacturer gives. Only models with a published footprint can be checked.";
    if (compareBrands) res.compare = brandTerms;
    return res;
  };
  var api = { Engine: Engine, norm: norm, conceptsOf: conceptsOf, lev: lev };
  if (typeof module !== "undefined" && module.exports) module.exports = api; else root.PGSearch = api;

  // ---------------- browser UI ----------------
  if (typeof document === "undefined") return;
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function card(r, ix) {
    var d = r.d, price = d.price != null ? '<span class="eq-price">' + esc(ix.priceLabel) + " $" + d.price + "</span>" : '<span class="eq-price muted">Price after a model check</span>';
    var q = "/instant-quote/?service=" + (d.cat === "basketball" ? "hoop" : "trampoline") + "&brand=" + encodeURIComponent(d.brandName) + "&model=" + encodeURIComponent(d.name);
    return '<li class="eq-card"><div><span class="eq-brand">' + esc(d.brandName) + '</span><b>' + (d.url ? '<a href="' + esc(d.url) + '">' + esc(d.name) + "</a>" : esc(d.name)) + "</b>" +
      '<span class="eq-meta">' + esc(d.summary) + "</span>" + (r.why ? '<span class="eq-why">' + esc(r.why) + "</span>" : "") + "</div>" +
      '<div class="eq-act">' + price + '<a class="btn btn-sm" href="' + q + '">Quote this model</a></div></li>';
  }
  function mount(el) {
    var src = el.getAttribute("data-index"), brand = el.getAttribute("data-brand") || null, cat = el.getAttribute("data-cat") || null;
    var input = el.querySelector("input"), list = el.querySelector(".eq-results"), status = el.querySelector(".eq-status"), more = el.querySelector(".eq-more");
    var eng = null, shown = 8, last = null;
    function load(cb) { if (eng) return cb(); fetch(src).then(function (r) { return r.json(); }).then(function (ix) { eng = new Engine(ix); eng.ix = ix; cb(); }).catch(function () { status.textContent = "Search is unavailable right now. Call us or use the quote form."; }); }
    function run() {
      load(function () {
        var q = input.value.trim(); last = eng.search(q || (brand ? "" : ""), { brand: brand, cat: cat, limit: 60 });
        var r = last.results, html = "";
        if (last.anchor) html += '<li class="eq-note">Models similar to <b>' + esc(last.anchor.name) + "</b></li>";
        if (last.place) html += "";
        list.innerHTML = r.slice(0, shown).map(function (x) { return card(x, eng.ix); }).join("") || '<li class="eq-note">' + (last.note || "No match. Try a brand, a size like 54 in or 14 ft, or send us a photo of the box label.") + "</li>";
        var msg = [];
        if (last.corrections.length) msg.push("Showing results for " + last.corrections.map(function (c) { return "“" + c[1] + "”"; }).join(", "));
        msg.push((last.total != null ? last.total : r.length) + " match" + ((last.total || r.length) === 1 ? "" : "es"));
        if (last.filters.place) msg.push(last.filters.place.name + ": " + last.filters.place.coverage);
        else if (last.filters.zip) msg.push("ZIP " + last.filters.zip + ": check the service map");
        if (last.note && r.length) msg.push(last.note);
        status.textContent = msg.join(" · ");
        more.hidden = r.length <= shown;
        try { if (window.dataLayer) window.dataLayer.push({ event: "equipment_search", search_term: q, results: r.length, scope: brand || cat || "all" }); } catch (e) {}
        if (q && history.replaceState) history.replaceState(null, "", "#q=" + encodeURIComponent(q));
      });
    }
    var t; input.addEventListener("input", function () { clearTimeout(t); shown = 8; t = setTimeout(run, 180); });
    el.querySelector("form").addEventListener("submit", function (e) { e.preventDefault(); shown = 8; run(); });
    more.addEventListener("click", function () { shown += 8; run(); });
    el.querySelectorAll("[data-q]").forEach(function (b) { b.addEventListener("click", function () { input.value = b.getAttribute("data-q"); shown = 8; run(); input.focus(); }); });
    var h = decodeURIComponent((location.hash.match(/#q=([^&]*)/) || [])[1] || ""); if (h) { input.value = h; run(); }
  }
  function fit(el) {
    var f = el.querySelector("form"), out = el.querySelector(".fit-out"), data = JSON.parse(el.getAttribute("data-fit"));
    f.addEventListener("submit", function (e) {
      e.preventDefault(); var w = +f.w.value, l = +f.l.value, c = +f.c.value; if (!(w > 0 && l > 0)) { out.textContent = "Enter your open space in feet."; return; }
      var y = [w, l].sort(function (a, b) { return b - a; });
      var rows = data.map(function (s) { var need = [s.dims[0] + 2 * c, s.dims[1] + 2 * c].sort(function (a, b) { return b - a; }); return { s: s, need: need, ok: need[0] <= y[0] && need[1] <= y[1] }; });
      out.innerHTML = "<p><b>" + rows.filter(function (r) { return r.ok; }).length + " of " + rows.length + "</b> sizes fit " + y[1] + " x " + y[0] + " ft with " + c + " ft clear on every side (overhead: keep 24 ft clear).</p><ul class=\"fit-list\">" +
        rows.map(function (r) { return '<li class="' + (r.ok ? "ok" : "no") + '">' + esc(r.s.label) + ": needs " + r.need[1] + " x " + r.need[0] + " ft" + (r.ok ? " ✓ fits" : " ✗ too big") + "</li>"; }).join("") + "</ul>";
    });
  }
  function boot() { document.querySelectorAll("[data-eq-search]").forEach(mount); document.querySelectorAll("[data-fit]").forEach(fit); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(this);
