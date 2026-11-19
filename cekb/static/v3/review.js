/* Human review queue: pick claims to check, see what you have reviewed, export your decisions. */
(function () {
  "use strict";
  var WMC = window.WMC, META = window.WMC_META, SHARDS = window.WMC_CLAIMS || {}, doc = document, h = WMC && WMC.h;
  var app = doc.getElementById("rv-app");
  if (!WMC || !META || !app) return;
  var DEC = { accept: "忠實", needs_revision: "需要修改", reject: "不成立", comment: "意見" };
  var sysSel = h("select", h("option", { value: "", text: "全部傳統" }));
  META.systems.forEach(function (s) { sysSel.appendChild(h("option", { value: s.id, text: s.name + "（" + s.n + "）" })); });
  var workSel = h("select", h("option", { value: "", text: "全部典籍" }));
  var verSel = h("select", [["", "全部"], ["flagged", "驗證意見未解決"], ["not_checked", "尚未獨立驗證"], ["revised", "依意見修訂過"], ["ok", "驗證無問題"]]
    .map(function (x) { return h("option", { value: x[0], text: x[1] }); }));
  var doneSel = h("select", [["todo", "我還沒審的"], ["done", "我審過的"], ["", "全部"]].map(function (x) { return h("option", { value: x[0], text: x[1] }); }));
  var modeSel = h("select", [["list", "依順序"], ["sample", "隨機抽樣 30 筆"]].map(function (x) { return h("option", { value: x[0], text: x[1] }); }));
  var stats = h("p.result-count"), list = h("div");
  var exportBtn = h("button.btn.ghost", { type: "button", text: "匯出我的審閱（JSONL）" });
  var serverNote = h("p.small.muted");
  app.appendChild(h("div.rv-bar", lab("傳統", sysSel), lab("典籍", workSel), lab("AI 驗證結果", verSel), lab("我的審閱", doneSel), lab("方式", modeSel)));
  app.appendChild(h("div.pf-toolbar", exportBtn, serverNote));
  app.appendChild(stats); app.appendChild(list);
  function lab(t, el) { return h("div", h("label.lab", t), el); }
  WMC.server.then(function (on) { serverNote.textContent = on ? "已連上本機伺服器：審閱會直接寫入 data/reviews.jsonl。" : "審閱存在這個瀏覽器；匯出後可用 python3 -m cekb import-reviews 檔案 匯入。"; });

  function rows() {
    var out = [];
    Object.keys(SHARDS).forEach(function (sid) { if (!sysSel.value || sid === sysSel.value) SHARDS[sid].forEach(function (r) { out.push([sid, r]); }); });
    return out;
  }
  function fillWorks() {
    var seen = {}, cur = workSel.value;
    WMC.clear(workSel).appendChild(h("option", { value: "", text: "全部典籍" }));
    rows().forEach(function (x) { var w = x[1][1]; if (!seen[w]) { seen[w] = 1; workSel.appendChild(h("option", { value: w, text: (META.works[w] || [w])[0] })); } });
    if (seen[cur]) workSel.value = cur;
  }
  function rng(seed) { return function () { seed = (seed * 1103515245 + 12345) & 0x7fffffff; return seed / 0x7fffffff; }; }
  function run() {
    var mine = {}; WMC.reviews.all().forEach(function (r) { mine[r.record_id] = r; });
    var xs = rows().filter(function (x) {
      var r = x[1];
      if (workSel.value && r[1] !== workSel.value) return false;
      if (verSel.value && r[8] !== verSel.value) return false;
      if (doneSel.value === "todo" && mine[r[0]]) return false;
      if (doneSel.value === "done" && !mine[r[0]]) return false;
      return true;
    });
    var total = xs.length;
    if (modeSel.value === "sample") {
      var rand = rng(Math.floor(Date.now() / 86400000));   // same sample all day
      xs = xs.map(function (x) { return [rand(), x]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, 30).map(function (y) { return y[1]; });
    }
    var counts = {}; Object.keys(mine).forEach(function (k) { var d = mine[k].decision; counts[d] = (counts[d] || 0) + 1; });
    stats.textContent = "符合條件 " + total.toLocaleString() + " 筆。你已審閱 " + Object.keys(mine).length + " 筆：" +
      Object.keys(DEC).map(function (k) { return DEC[k] + " " + (counts[k] || 0); }).join("、") + "。";
    WMC.clear(list);
    xs.slice(0, 200).forEach(function (x) {
      var r = x[1], mr = mine[r[0]];
      list.appendChild(h("article.rv-item" + (mr ? ".rv-done" : ""),
        h("h3", h("a", { href: WMC.root + "claim/" + r[0] + ".html", text: r[2] })),
        h("p.tiny.muted", (META.works[r[1]] || [r[1]])[0] + " · " + r[9] + " · " + (META.verdicts[r[8]] || r[8])),
        h("p.small", r[3]),
        mr ? h("p.small.pf-ok", "你的判斷：" + (DEC[mr.decision] || mr.decision) + (mr.note ? "——" + mr.note : "")) : null));
    });
    if (xs.length > 200) list.appendChild(h("p.small.muted", "只列前 200 筆；請縮小範圍。"));
  }
  exportBtn.addEventListener("click", function () {
    var lines = WMC.reviews.all().map(function (r) { return JSON.stringify(r); }).join("\n") + "\n";
    var a = h("a", { href: URL.createObjectURL(new Blob([lines], { type: "application/x-ndjson" })), download: "wmc-reviews.jsonl" });
    doc.body.appendChild(a); a.click(); a.remove();
  });
  sysSel.addEventListener("change", function () { fillWorks(); run(); });
  [workSel, verSel, doneSel, modeSel].forEach(function (s) { s.addEventListener("change", run); });
  fillWorks(); run();
})();
