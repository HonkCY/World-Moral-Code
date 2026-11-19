/* Offline search over all claims (data/claims-<system>.js shards). Text is inserted with textContent only. */
(function () {
  "use strict";
  var WMC = window.WMC, META = window.WMC_META, SHARDS = window.WMC_CLAIMS || {}, doc = document, h = WMC && WMC.h;
  var out = doc.getElementById("results"), count = doc.getElementById("count");
  if (!WMC || !META || !out) return;
  var q = doc.getElementById("q"), form = doc.getElementById("search-form");
  var f = { sys: doc.getElementById("f-sys"), dom: doc.getElementById("f-dom"), type: doc.getElementById("f-type"), stance: doc.getElementById("f-stance") };
  var sysName = {}; META.systems.forEach(function (s) { sysName[s.id] = s.name; });

  var index = null;
  function build() {
    index = [];
    Object.keys(SHARDS).forEach(function (sid) {
      SHARDS[sid].forEach(function (r) {
        var cons = r[4] ? r[4].split("|") : [];
        var conLabels = cons.map(function (c) { return (META.concepts[c] || [c])[0]; }).join(" ");
        var work = (META.works[r[1]] || [r[1]])[0];
        index.push({ r: r, sys: sid, cons: cons, doms: cons.map(function (c) { return (META.concepts[c] || [null, null])[1]; }),
          st: r[5] ? r[5].split("|") : [],
          t: WMC.fold(r[2]), p: WMC.fold(r[3]), o: WMC.fold(r[9] + " " + work + " " + conLabels + " " + r[10] + " " + r[0]) });
      });
    });
  }
  function params() { var p = {}; try { new URLSearchParams(location.search).forEach(function (v, k) { p[k] = v; }); } catch (e) {} return p; }
  function setUrl() {
    var p = new URLSearchParams();
    if (q.value) p.set("q", q.value);
    Object.keys(f).forEach(function (k) { if (f[k] && f[k].value) p.set(k, f[k].value); });
    try { history.replaceState(null, "", "?" + p.toString()); } catch (e) {}
  }
  var LIMIT = 100, shown = LIMIT;
  function run() {
    if (!index) build();
    var ts = WMC.terms(q.value), res = [];
    index.forEach(function (d) {
      if (f.sys.value && d.sys !== f.sys.value) return;
      if (f.dom.value && d.doms.indexOf(f.dom.value) < 0) return;
      if (f.type.value && d.r[6] !== f.type.value) return;
      if (f.stance.value && d.st.indexOf(f.stance.value) < 0) return;
      var score = 0;
      for (var i = 0; i < ts.length; i++) {
        var t = ts[i], s = 0;
        if (d.t.indexOf(t) >= 0) s += 6;
        if (d.p.indexOf(t) >= 0) s += 3;
        if (d.o.indexOf(t) >= 0) s += 1;
        if (!s) return;
        score += s;
      }
      res.push([score, d]);
    });
    if (!ts.length && !f.sys.value && !f.dom.value && !f.type.value && !f.stance.value) {
      WMC.clear(out); count.textContent = "輸入字詞，或選一個篩選條件。共 " + index.length.toLocaleString() + " 筆主張可搜尋。"; return;
    }
    res.sort(function (a, b) { return b[0] - a[0] || (a[1].r[0] < b[1].r[0] ? -1 : 1); });
    count.textContent = "找到 " + res.length.toLocaleString() + " 筆" + (res.length > shown ? "（顯示前 " + shown + " 筆）" : "");
    WMC.clear(out);
    if (!res.length) {
      out.appendChild(h("div.empty", "沒有符合的主張。可以試試：換用同義詞、拿掉篩選條件、用原文字詞（例如 metta、仁、agape），或從",
        h("a", { href: WMC.root + "domains.html", text: "生活領域" }), "瀏覽。"));
      return;
    }
    res.slice(0, shown).forEach(function (x) {
      var r = x[1].r;
      out.appendChild(h("article.card.result",
        h("h3", h("a", { href: WMC.root + "claim/" + r[0] + ".html", text: r[2] })),
        h("p.tiny.muted", h("span.b.sysb", sysName[x[1].sys] || x[1].sys), " ", r[9]),
        h("p.snip", r[3])));
    });
    if (res.length > shown) out.appendChild(h("button.btn.ghost", { type: "button", text: "顯示更多", onclick: function () { shown += LIMIT; run(); } }));
  }
  var p = params();
  q.value = p.q || "";
  Object.keys(f).forEach(function (k) { if (f[k] && p[k]) f[k].value = p[k]; });
  var timer;
  function later() { clearTimeout(timer); timer = setTimeout(function () { shown = LIMIT; setUrl(); run(); }, 180); }
  q.addEventListener("input", later);
  Object.keys(f).forEach(function (k) { if (f[k]) f[k].addEventListener("change", later); });
  if (form) form.addEventListener("submit", function (e) { e.preventDefault(); later(); });
  run();
})();
