/* Compare two traditions concept by concept (data/meta.js + claim shards). */
(function () {
  "use strict";
  var WMC = window.WMC, META = window.WMC_META, SHARDS = window.WMC_CLAIMS || {}, doc = document, h = WMC && WMC.h;
  var out = doc.getElementById("cmp-out");
  if (!WMC || !META || !out) return;
  var sa = doc.getElementById("cmp-a"), sb = doc.getElementById("cmp-b"), sd = doc.getElementById("cmp-d"), sm = doc.getElementById("cmp-m");
  META.systems.forEach(function (s) {
    [sa, sb].forEach(function (sel) { sel.appendChild(h("option", { value: s.id, text: s.name + "（" + s.n + "）" })); });
  });
  var byConcept = {};   // system -> concept -> [[row, stance]]
  Object.keys(SHARDS).forEach(function (sid) {
    var m = byConcept[sid] = {};
    SHARDS[sid].forEach(function (r) {
      var cons = r[4] ? r[4].split("|") : [], st = r[5] ? r[5].split("|") : [];
      cons.forEach(function (c, i) { (m[c] = m[c] || []).push([r, st[i] || ""]); });
    });
  });
  var order = Object.keys(META.concepts);
  function pol(s) { return (META.stances[s] || [s, "qualifier"])[1]; }
  function polset(list) { var o = {}; list.forEach(function (x) { var p = pol(x[1]); if (p !== "qualifier") o[p] = 1; }); return Object.keys(o).sort().join(","); }
  function cell(list, sysid, con) {
    if (!list || !list.length) return h("div.cmp-cell.muted.small", "（沒有主張談到這點）");
    var ul = h("ul");
    list.slice(0, 6).forEach(function (x) {
      var r = x[0], lab = (META.stances[x[1]] || [x[1]])[0];
      ul.appendChild(h("li", h("span.b.st.P-" + pol(x[1]), lab), h("a", { href: WMC.root + "claim/" + r[0] + ".html", text: r[2] })));
    });
    if (list.length > 6) ul.appendChild(h("li.small", h("a", { href: WMC.root + "concept/" + con + ".html", text: "另 " + (list.length - 6) + " 筆 →" })));
    return h("div.cmp-cell", ul);
  }
  function run() {
    var a = sa.value, b = sb.value, dom = sd.value, mode = sm.value;
    try { history.replaceState(null, "", "?a=" + a + "&b=" + b + (dom ? "&d=" + dom : "") + "&m=" + mode); } catch (e) {}
    WMC.clear(out);
    if (a === b) { out.appendChild(h("p.empty", "請選兩個不同的傳統。")); return; }
    var A = byConcept[a] || {}, B = byConcept[b] || {}, rows = [], nBoth = 0, nDiff = 0;
    order.forEach(function (con) {
      var meta = META.concepts[con]; if (dom && meta[1] !== dom) return;
      var la = A[con], lb = B[con];
      if (!la && !lb) return;
      var both = !!(la && lb), diff = both && polset(la) !== polset(lb) && polset(la) && polset(lb);
      if (both) nBoth++; if (diff) nDiff++;
      if (mode === "both" && !both) return;
      if (mode === "diff" && !diff) return;
      rows.push([con, la, lb, diff]);
    });
    var nameA = sa.options[sa.selectedIndex].text.replace(/（.*/, ""), nameB = sb.options[sb.selectedIndex].text.replace(/（.*/, "");
    out.appendChild(h("p.result-count", "兩邊都談到的概念 " + nBoth + " 個，其中立場方向不同的 " + nDiff + " 個。目前顯示 " + rows.length + " 個。"));
    if (!rows.length) { out.appendChild(h("p.empty", "沒有符合條件的概念。可以改成「任一邊有主張的概念」或換一個領域。")); return; }
    out.appendChild(h("div.cmp-head", h("div", "概念"), h("div", nameA), h("div", nameB)));
    rows.forEach(function (x) {
      var con = x[0], cm = META.comparisons[con], flags = [];
      if (x[3]) flags.push(h("span.b.R-tension.cmp-flag", "方向不同"));
      if (cm && cm.conflicts && cm.conflicts.length) flags.push(h("a.b.fill.cmp-flag", { href: WMC.root + "concept/" + con + ".html", text: "有衝突分析" }));
      out.appendChild(h("section.cmp-row",
        h("div", h("h3", h("a", { href: WMC.root + "concept/" + con + ".html", text: META.concepts[con][0] })),
          h("p.tiny.muted", META.domains[META.concepts[con][1]] || ""), flags,
          cm ? h("p.tiny", cm.summary.length > 140 ? cm.summary.slice(0, 139) + "…" : cm.summary) : null),
        cell(x[1], a, con), cell(x[2], b, con)));
    });
  }
  var p = {}; try { new URLSearchParams(location.search).forEach(function (v, k) { p[k] = v; }); } catch (e) {}
  sa.value = p.a && SHARDS[p.a] ? p.a : (META.systems[0] || {}).id;
  sb.value = p.b && SHARDS[p.b] ? p.b : (META.systems[1] || META.systems[0] || {}).id;
  if (p.d) sd.value = p.d; if (p.m) sm.value = p.m;
  [sa, sb, sd, sm].forEach(function (s) { s.addEventListener("change", run); });
  run();
})();
