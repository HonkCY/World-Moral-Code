/* Personal Ethics Portfolio (concept doc §7): choose principles, record accepted reasons, rejected
   premises / consequence claims, situations and exceptions, conflict rules, and a revision history.
   The tool never judges which choice is right. Text is inserted with textContent only. */
(function () {
  "use strict";
  var WMC = window.WMC, META = window.WMC_META || { concepts: {}, conflicts: {}, stances: {} }, doc = document, h = WMC && WMC.h;
  var app = doc.getElementById("pf-app");
  if (!WMC || !app) return;
  var STATUS = { considering: "考慮中", adopted: "採納", adopted_modified: "修改後採納", rejected: "不採納", withdrawn: "已撤回" };
  var ACTIVE = { considering: 1, adopted: 1, adopted_modified: 1 };
  var JK = { divine_command: "神的命令", karma: "業報", virtue_character: "成就品格", empirical_evidence: "實證研究", reciprocity: "互惠",
             appeal_to_consequence: "訴諸後果", appeal_to_human_nature: "訴諸人性", social_harmony: "社會和諧", relationship_role: "角色關係",
             emotion_sympathy: "同情", rational_principle: "理性", liberation: "解脫／救贖", cosmic_order: "天道／宇宙秩序", exemplar: "典範",
             imitation_of_god: "效法神", tradition_precedent: "傳統", utility: "整體效益", self_interest: "自身福祉", rights_dignity: "權利與尊嚴" };
  var pf = null, filter = "", saveTimer = null, statusLine = h("span.act-status");

  function concept(c) { return (META.concepts[c] || [c.replace(/^proposed:/, "")])[0]; }
  function pol(e) { var o = {}; (e.concepts || []).forEach(function (s) { if (s.polarity === "positive" || s.polarity === "negative") (o[s.concept] = o[s.concept] || {})[s.polarity] = s.stance; }); return o; }
  function title(e) { return (e.wording || "").split("\n")[0].slice(0, 40) || (e.source && e.source.title) || "（未命名）"; }
  function save(msg) {
    clearTimeout(saveTimer);
    saveTimer = setTimeout(function () {
      WMC.portfolio.save(pf).then(function (where) { statusLine.textContent = (msg || "已儲存") + (where === "server" ? "（portfolio/）" : "（瀏覽器）"); });
    }, 250);
  }
  function log(entry) { WMC.portfolio.log(pf, entry); }
  function pairKey(a, b) { return a < b ? a + "|" + b : b + "|" + a; }

  /* ------------------------------------------------------------ conflicts among active entries */
  function conflicts() {
    var act = pf.entries.filter(function (e) { return ACTIVE[e.status]; });
    var out = [], seen = {};
    for (var i = 0; i < act.length; i++) for (var j = i + 1; j < act.length; j++) {
      var a = act[i], b = act[j], pa = pol(a), pb = pol(b);
      Object.keys(pa).forEach(function (c) {
        if (!pb[c]) return;
        var opp = (pa[c].positive && pb[c].negative) || (pa[c].negative && pb[c].positive);
        if (!opp) return;
        var k = pairKey(a.id, b.id) + "|" + c;
        if (seen[k]) return; seen[k] = 1;
        out.push({ key: k, a: a, b: b, kind: "opposite", concept: c });
      });
      var ca = a.source && a.source.id, cb = b.source && b.source.id;
      if (ca && cb) Object.keys(META.conflicts || {}).forEach(function (cid) {
        var cf = META.conflicts[cid];
        if (cf[2].indexOf(ca) >= 0 && cf[2].indexOf(cb) >= 0) {
          var k2 = pairKey(a.id, b.id) + "|" + cid;
          if (!seen[k2]) { seen[k2] = 1; out.push({ key: k2, a: a, b: b, kind: "known", conflict: cid, ctype: cf[0], ctitle: cf[1] }); }
        }
      });
    }
    return out;
  }
  function ruleFor(key) { return pf.rules.filter(function (r) { return r.key === key; })[0]; }

  /* ------------------------------------------------------------ render */
  function render() {
    WMC.clear(app);
    var act = pf.entries.filter(function (e) { return ACTIVE[e.status]; });
    var cfs = conflicts(), open = cfs.filter(function (c) { return !ruleFor(c.key); });
    var noSit = act.filter(function (e) { return !e.situations.trim(); }).length;
    var noReason = act.filter(function (e) { return !e.reasons.length && !e.reasons_own.trim(); }).length;
    // toolbar
    var fsel = h("select", { "aria-label": "篩選" }, h("option", { value: "", text: "全部" }));
    Object.keys(STATUS).forEach(function (k) { fsel.appendChild(h("option", { value: k, text: STATUS[k] })); });
    fsel.value = filter; fsel.addEventListener("change", function () { filter = fsel.value; render(); });
    var file = h("input", { type: "file", accept: "application/json", style: "display:none" });
    file.addEventListener("change", function () { importJson(file.files[0]); });
    app.appendChild(h("div.pf-toolbar",
      h("button.btn", { type: "button", text: "新增自己的準則", onclick: addBlank }),
      h("button.btn.ghost", { type: "button", text: "匯出 Markdown", onclick: exportMd }),
      h("button.btn.ghost", { type: "button", text: "匯出 JSON", onclick: exportJson }),
      h("button.btn.ghost", { type: "button", text: "匯入 JSON", onclick: function () { file.click(); } }), file,
      h("label.small", "顯示 ", fsel), statusLine));
    app.appendChild(h("div.pf-summary",
      Object.keys(STATUS).map(function (k) { var n = pf.entries.filter(function (e) { return e.status === k; }).length; return n ? h("span.pill", h("b", n), " " + STATUS[k]) : null; }),
      open.length ? h("span.pill.warn", h("b", open.length), " 組可能的衝突還沒決定取捨") : null,
      noSit ? h("span.pill", h("b", noSit), " 條還沒寫適用情境") : null,
      noReason ? h("span.pill", h("b", noReason), " 條還沒選理由") : null));
    if (!pf.entries.length) {
      app.appendChild(h("div.empty", "還沒有任何準則。到任何一筆主張的頁面按「加入我的倫理準則」，或按上面的「新增自己的準則」。可以從",
        h("a", { href: WMC.root + "topics.html", text: "倫理問題" }), "或", h("a", { href: WMC.root + "domains.html", text: "生活領域" }), "開始找。"));
      return;
    }
    if (cfs.length) app.appendChild(conflictPanel(cfs));
    var list = pf.entries.slice().sort(function (a, b) {
      var sa = ACTIVE[a.status] ? 0 : 1, sb = ACTIVE[b.status] ? 0 : 1;
      return sa - sb || (a.priority || 999) - (b.priority || 999) || (a.created < b.created ? -1 : 1);
    });
    app.appendChild(h("h2", "我的準則"));
    list.forEach(function (e) { if (!filter || e.status === filter) app.appendChild(entryCard(e)); });
    if (location.hash) { var t = doc.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  }

  function conflictPanel(cfs) {
    var box = h("section", h("h2", "可能的衝突：事先決定取捨"),
      h("p.small.muted", "下面是系統依「同一概念上方向相反的立場」與已知衝突分析找到的組合。方向相反不一定是衝突（對象、條件可能不同）；請自己判斷，並寫下遇到時怎麼取捨。系統不替你決定。"));
    cfs.forEach(function (c) {
      var r = ruleFor(c.key);
      var head = c.kind === "opposite"
        ? ["在「", concept(c.concept), "」上，「", title(c.a), "」與「", title(c.b), "」的方向相反。"]
        : ["已知的衝突分析：", h("a", { href: WMC.root + "conflict/" + c.conflict + ".html", text: c.ctitle }), "（", (META.conflict_types || {})[c.ctype] || c.ctype, "）涉及「", title(c.a), "」與「", title(c.b), "」。"];
      var div = h("div.pf-conflict" + (r ? "" : ".pf-warn"), h("p", head));
      if (r) {
        div.appendChild(h("p.small.pf-ok", "你的取捨：" + ({ a: "優先「" + title(c.a) + "」", b: "優先「" + title(c.b) + "」", case: "依情況", none: "不構成衝突" }[r.prefer] || r.prefer) + (r.why ? "——" + r.why : "")));
        div.appendChild(h("button.btn.small.ghost", { type: "button", text: "修改", onclick: function () { pf.rules = pf.rules.filter(function (x) { return x !== r; }); log({ action: "rule_reopen", key: c.key }); save(); render(); } }));
      } else {
        var sel = h("select", [["a", "優先「" + title(c.a) + "」"], ["b", "優先「" + title(c.b) + "」"], ["case", "依情況（寫下條件）"], ["none", "我認為不構成衝突"]].map(function (x) { return h("option", { value: x[0], text: x[1] }); }));
        var why = h("textarea", { rows: 2, placeholder: "為什麼？在什麼情況下怎麼做？" });
        div.appendChild(h("div.row", sel, why));
        div.appendChild(h("button.btn.small", { type: "button", text: "記下取捨", onclick: function () {
          if (!why.value.trim()) { why.focus(); why.setAttribute("aria-invalid", "true"); return; }
          var rule = { key: c.key, a: c.a.id, b: c.b.id, prefer: sel.value, why: why.value.trim(), concept: c.concept || null, conflict: c.conflict || null, created: new Date().toISOString() };
          pf.rules.push(rule); log({ action: "rule", key: c.key, prefer: sel.value, why: rule.why }); save("已記下取捨"); render();
        } }));
      }
      box.appendChild(div);
    });
    return box;
  }

  function field(label, el, hint) { return h("div", h("label.lab", label), el, hint ? h("p.tiny.muted", hint) : null); }
  function bindText(e, key, el) {
    var before = e[key];
    el.addEventListener("input", function () { e[key] = el.value; e.updated = new Date().toISOString(); save(); });
    el.addEventListener("change", function () { if (before !== e[key]) { log({ entry: e.id, action: "edit", field: key }); before = e[key]; save(); } });
  }
  function entryCard(e) {
    var src = e.source || {};
    var st = h("select", { "aria-label": "狀態" });
    Object.keys(STATUS).forEach(function (k) { st.appendChild(h("option", { value: k, text: STATUS[k] })); });
    st.value = e.status;
    st.addEventListener("change", function () {
      var reason = window.prompt("為什麼改成「" + STATUS[st.value] + "」？（會記在修訂歷史裡）", "");
      if (reason === null) { st.value = e.status; return; }
      log({ entry: e.id, action: "status", from: e.status, to: st.value, reason: reason });
      e.status = st.value; e.updated = new Date().toISOString(); save("狀態已更新"); render();
    });
    var prio = h("input", { type: "number", min: 1, max: 99, value: e.priority || "", "aria-label": "優先順序", style: "width:5em" });
    prio.addEventListener("change", function () { e.priority = prio.value ? Number(prio.value) : null; log({ entry: e.id, action: "edit", field: "priority" }); save(); });
    var wording = h("textarea", { rows: 3, value: e.wording }); bindText(e, "wording", wording);
    var reasons = h("div.pf-checks");
    (src.justifications || []).forEach(function (j, i) {
      var cb = h("input", { type: "checkbox", checked: e.reasons.indexOf(i) >= 0 });
      cb.addEventListener("change", function () {
        e.reasons = e.reasons.filter(function (x) { return x !== i; }); if (cb.checked) e.reasons.push(i);
        log({ entry: e.id, action: cb.checked ? "accept_reason" : "drop_reason", index: i }); save();
      });
      reasons.appendChild(h("label", cb, " ", j.text, " ", h("span.tiny.muted", "（" + (JK[j.kind] || j.kind) + "）")));
    });
    if (!(src.justifications || []).length && src.id) reasons.appendChild(h("p.tiny.muted", "原文在這裡沒有給理由。"));
    var ownReason = h("textarea", { rows: 2, value: e.reasons_own, placeholder: "我自己的理由" }); bindText(e, "reasons_own", ownReason);
    var rej = h("div.pf-checks");
    function rejList(items, key, label) {
      items.forEach(function (x, i) {
        var cb = h("input", { type: "checkbox", checked: e[key].indexOf(i) >= 0 });
        cb.addEventListener("change", function () {
          e[key] = e[key].filter(function (y) { return y !== i; }); if (cb.checked) e[key].push(i);
          log({ entry: e.id, action: cb.checked ? "reject_" + key : "unreject_" + key, index: i }); save();
        });
        rej.appendChild(h("label", cb, " ", h("span.tiny.muted", label + "："), x.text));
      });
    }
    rejList(src.assumptions || [], "rejected_premises", "前提");
    rejList(src.consequences || [], "rejected_consequences", "宣稱後果");
    if (!rej.childNodes.length && src.id) rej.appendChild(h("p.tiny.muted", "原文沒有列出前提或宣稱後果。"));
    var rejNote = h("textarea", { rows: 2, value: e.rejected_note, placeholder: "我不接受的其他部分" }); bindText(e, "rejected_note", rejNote);
    var sitHint = src.scope ? [src.scope.addressees ? "原文對象：" + src.scope.addressees : "", src.scope.conditions ? "原文條件：" + src.scope.conditions : ""].filter(Boolean).join("；") : "";
    var sit = h("textarea", { rows: 2, value: e.situations, placeholder: "我會在什麼情況、對誰這樣做" }); bindText(e, "situations", sit);
    var exc = h("textarea", { rows: 2, value: e.exceptions, placeholder: "什麼情況下不適用" }); bindText(e, "exceptions", exc);
    var notes = h("textarea", { rows: 2, value: e.notes, placeholder: "筆記" }); bindText(e, "notes", notes);
    var hist = pf.history.filter(function (x) { return x.entry === e.id; });
    var card = h("article.pf-entry." + e.status, { id: e.id },
      h("h3", title(e)),
      h("div.pf-toolbar", h("label.small", "狀態 ", st), h("label.small", "優先順序 ", prio),
        src.id ? h("a.small", { href: WMC.root + "claim/" + src.id + ".html", text: "出處：" + (src.system_zh || "") + "「" + src.title + "」" }) : h("span.small.muted", "自己寫的準則")),
      field("我的說法", wording, src.principle && src.principle !== e.wording ? "原文主張：" + src.principle : null),
      h("div.row.two-col", field("我認同的理由", h("div", reasons, ownReason)), field("我不接受的前提或後果", h("div", rej, rejNote))),
      h("div.row.two-col", field("適用情境", sit, sitHint || null), field("例外", exc, (src.exceptions || []).length ? "原文例外：" + src.exceptions.join("；") : null)),
      field("筆記", notes),
      e.concepts && e.concepts.length ? h("p.tiny.muted", "涉及概念（點進去看其他傳統怎麼說）：",
        e.concepts.map(function (s, i) {
          var lab = (META.stances[s.stance] || [s.stance])[0] + "・" + concept(s.concept);
          return [i ? "、" : "", /^proposed:/.test(s.concept) ? lab : h("a", { href: WMC.root + "concept/" + s.concept + ".html", text: lab })];
        })) : null,
      h("details.pf-hist", h("summary", "修訂歷史（" + hist.length + "）"),
        h("ul", hist.slice().reverse().map(function (x) {
          return h("li", x.at.replace("T", " ").slice(0, 16) + "　" + ({ add: "加入", status: "狀態：" + (STATUS[x.from] || x.from) + " → " + (STATUS[x.to] || x.to), edit: "修改「" + x.field + "」",
            accept_reason: "接受一個理由", drop_reason: "取消一個理由", reject_rejected_premises: "不接受一個前提", unreject_rejected_premises: "取消不接受前提",
            reject_rejected_consequences: "不接受一個後果宣稱", unreject_rejected_consequences: "取消不接受後果宣稱", create: "建立" }[x.action] || x.action) + (x.reason ? "——" + x.reason : ""));
        }))),
      h("button.btn.small.danger", { type: "button", text: "刪除這條", onclick: function () {
        var reason = window.prompt("刪除「" + title(e) + "」？請寫下原因（會留在修訂歷史）。若只是暫時不用，建議改成「已撤回」。", "");
        if (reason === null) return;
        pf.entries = pf.entries.filter(function (x) { return x !== e; });
        pf.rules = pf.rules.filter(function (r) { return r.a !== e.id && r.b !== e.id; });
        log({ entry: e.id, action: "delete", title: title(e), reason: reason }); save("已刪除"); render();
      } }));
    return card;
  }

  function addBlank() {
    var e = { id: "e" + Date.now().toString(36), source: null, status: "considering", wording: "", reasons: [], reasons_own: "",
              rejected_premises: [], rejected_consequences: [], rejected_note: "", situations: "", exceptions: "", priority: null,
              notes: "", concepts: [], created: new Date().toISOString(), updated: new Date().toISOString() };
    pf.entries.push(e); log({ entry: e.id, action: "create" }); save(); render();
    var el = doc.getElementById(e.id); if (el) { el.scrollIntoView(); var t = el.querySelector("textarea"); if (t) t.focus(); }
  }

  function download(name, text, type) {
    var a = h("a", { href: URL.createObjectURL(new Blob([text], { type: type })), download: name });
    doc.body.appendChild(a); a.click(); a.remove();
  }
  function exportJson() { download("my-ethics-portfolio.json", JSON.stringify(pf, null, 2), "application/json"); }
  function exportMd() {
    var d = new Date().toISOString().slice(0, 10), L = ["# 我的倫理準則", "", "匯出日期：" + d, ""];
    var groups = [["adopted", "採納"], ["adopted_modified", "修改後採納"], ["considering", "考慮中"], ["rejected", "不採納"], ["withdrawn", "已撤回"]];
    groups.forEach(function (g) {
      var xs = pf.entries.filter(function (e) { return e.status === g[0]; }).sort(function (a, b) { return (a.priority || 999) - (b.priority || 999); });
      if (!xs.length) return;
      L.push("## " + g[1], "");
      xs.forEach(function (e, i) {
        var s = e.source || {};
        L.push("### " + (i + 1) + ". " + title(e) + (e.priority ? "（優先 " + e.priority + "）" : ""), "", e.wording || "", "");
        if (s.id) L.push("- 出處：" + (s.system_zh || "") + "「" + s.title + "」（" + s.id + "）");
        var rs = e.reasons.map(function (k) { return (s.justifications || [])[k]; }).filter(Boolean).map(function (j) { return j.text; });
        if (rs.length || e.reasons_own) L.push("- 我認同的理由：" + rs.concat(e.reasons_own ? [e.reasons_own] : []).join("；"));
        var rj = e.rejected_premises.map(function (k) { return ((s.assumptions || [])[k] || {}).text; })
          .concat(e.rejected_consequences.map(function (k) { return ((s.consequences || [])[k] || {}).text; })).filter(Boolean);
        if (rj.length || e.rejected_note) L.push("- 我不接受：" + rj.concat(e.rejected_note ? [e.rejected_note] : []).join("；"));
        if (e.situations) L.push("- 適用情境：" + e.situations);
        if (e.exceptions) L.push("- 例外：" + e.exceptions);
        if (e.notes) L.push("- 筆記：" + e.notes);
        L.push("");
      });
    });
    if (pf.rules.length) {
      L.push("## 衝突時的取捨", "");
      pf.rules.forEach(function (r) {
        var a = pf.entries.filter(function (e) { return e.id === r.a; })[0], b = pf.entries.filter(function (e) { return e.id === r.b; })[0];
        if (!a || !b) return;
        L.push("- 「" + title(a) + "」與「" + title(b) + "」：" + ({ a: "優先前者", b: "優先後者", case: "依情況", none: "不構成衝突" }[r.prefer] || r.prefer) + "——" + r.why);
      });
      L.push("");
    }
    L.push("## 修訂紀錄", "", "共 " + pf.history.length + " 筆變更。", "");
    download("my-ethics-portfolio.md", L.join("\n"), "text/markdown");
  }
  function importJson(f) {
    if (!f) return;
    var rd = new FileReader();
    rd.onload = function () {
      try {
        var x = JSON.parse(rd.result);
        if (!x || !Array.isArray(x.entries) || !Array.isArray(x.history)) throw new Error("format");
        if (!window.confirm("用匯入的檔案取代目前的內容？（目前的內容會被覆蓋；建議先匯出備份）")) return;
        pf = x; pf.rules = pf.rules || []; log({ action: "import", entries: x.entries.length }); save("已匯入"); render();
      } catch (e) { window.alert("這不是有效的倫理準則檔案。"); }
    };
    rd.readAsText(f);
  }

  WMC.portfolio.load().then(function (x) { pf = x; pf.rules = pf.rules || []; pf.history = pf.history || []; render(); });
})();
