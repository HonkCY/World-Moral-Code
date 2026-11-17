/* World Moral Code — theme toggle and offline full-text search.
   No dependencies. All text from the data is inserted with textContent, never as HTML. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;

  /* ---------------------------------------------------------------- theme */
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  var btns = Array.prototype.slice.call(doc.querySelectorAll("[data-theme-toggle]"));
  function effectiveDark() {
    var t = root.getAttribute("data-theme");
    if (t) return t === "dark";
    return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches);
  }
  function label() { btns.forEach(function (b) { var dark = effectiveDark(); b.textContent = dark ? "切換為淺色" : "切換為深色"; b.setAttribute("aria-pressed", dark ? "true" : "false"); }); }
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      var next = effectiveDark() ? "light" : "dark";
      root.setAttribute("data-theme", next); store("cekb-theme", next); label();
    });
  });
  label();

  /* ---------------------------------------------------------------- anchors: open enclosing <details> */
  function revealHash() {
    var id; try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { id = location.hash.slice(1); }
    if (!id) return;
    var el = doc.getElementById(id); if (!el) return;
    for (var d = el.closest("details"); d; d = d.parentElement && d.parentElement.closest("details")) d.open = true;
    el.scrollIntoView(); el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 1600);
  }
  window.addEventListener("hashchange", revealHash);
  if (location.hash) window.addEventListener("load", revealHash);

  /* ---------------------------------------------------------------- search */
  var DATA = window.CEKB_SEARCH;
  var box = doc.getElementById("search-app");
  if (!box || !DATA) return;

  // Common simplified -> traditional characters, and graphic variants, so a query still matches.
  var VARIANTS = "为為爲為爱愛义義礼禮恶惡敌敵报報亲親孝孝仁仁圣聖经經说說时時对對于於与與无無应應当當这這样樣么麼们們诚誠实實恕恕忠忠爷爺长長门門问問学學习習头頭听聽见見观觀觉覺视視让讓认認讨討论論语語孟孟马馬太太福福音音传傳统統敬敬养養护護兄兄弟弟饮飲食食劳勞难難颜顏色色权權娶娶嫂嫂溺溺礼禮节節义義仇仇怨怨德德直直报報爱愛邻鄰祷禱逼逼迫迫义義恩恩赐賜赏賞罚罰财財贫貧穷窮富富贵貴荣榮辱辱耻恥羞羞丑醜乐樂苦苦乐樂伤傷害害杀殺生生死死后後先先儿兒女女妇婦夫夫妻妻";
  var VMAP = {};
  for (var i = 0; i + 1 < VARIANTS.length; i += 2) VMAP[VARIANTS[i]] = VARIANTS[i + 1];
  var MARKS = /[̀-ͯ᷀-᷿⃐-⃿]/g;
  function foldChar(ch) {
    var c = VMAP[ch] || ch;
    c = c.normalize("NFD").replace(MARKS, "").toLowerCase();
    if (c === "ς") c = "σ";
    return c;
  }
  // folded string + map from folded index to original index (for highlighting)
  function foldMap(s) {
    var out = "", map = [];
    var chars = Array.from(s.normalize("NFC"));
    var pos = 0;
    for (var k = 0; k < chars.length; k++) {
      var f = foldChar(chars[k]);
      for (var j = 0; j < f.length; j++) { out += f[j]; map.push(pos); }
      pos += chars[k].length;
    }
    map.push(pos);
    return { s: out, map: map, orig: s.normalize("NFC") };
  }
  function fold(s) { return foldMap(s).s; }
  var PUNCT = /[\s,.;:!?·'"“”‘’「」『』（）()《》〈〉、，。；：！？…—\-\[\]]+/g;
  function terms(q) { return fold(q).split(PUNCT).filter(function (t) { return t.length > 0; }); }

  var FIELDS = [["title", 6], ["statement", 4], ["keywords", 3], ["original", 2], ["readings", 1], ["text", 1]];
  var docs = DATA.docs.map(function (d) {
    var f = {};
    FIELDS.forEach(function (fw) { var v = d[fw[0]]; if (v) f[fw[0]] = foldMap(Array.isArray(v) ? v.join("　") : v); });
    return { d: d, f: f };
  });

  var q = doc.getElementById("q");
  var sel = {
    type: doc.getElementById("f-type"), trad: doc.getElementById("f-trad"), work: doc.getElementById("f-work"),
    topic: doc.getElementById("f-topic"), ctype: doc.getElementById("f-ctype"), basis: doc.getElementById("f-basis")
  };
  var out = doc.getElementById("results"), count = doc.getElementById("result-count");
  var form = doc.getElementById("search-form"), reset = doc.getElementById("search-reset");

  function passes(d) {
    if (sel.type.value && d.type !== sel.type.value) return false;
    if (sel.trad.value && (d.traditions || []).indexOf(sel.trad.value) < 0) return false;
    if (sel.work.value && (d.works || []).indexOf(sel.work.value) < 0) return false;
    if (sel.topic.value && (d.topics || []).indexOf(sel.topic.value) < 0) return false;
    if (sel.ctype.value && d.claim_type !== sel.ctype.value) return false;
    if (sel.basis.value && d.basis !== sel.basis.value) return false;
    return true;
  }
  function score(entry, ts) {
    var total = 0;
    for (var t = 0; t < ts.length; t++) {
      var best = 0;
      for (var k = 0; k < FIELDS.length; k++) {
        var fv = entry.f[FIELDS[k][0]];
        if (fv && fv.s.indexOf(ts[t]) >= 0) best = Math.max(best, FIELDS[k][1]);
      }
      if (!best) return 0;
      total += best;
    }
    return total;
  }
  function el(tag, cls, text) { var e = doc.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function snippet(entry, ts) {
    var order = ["statement", "original", "readings", "text", "keywords", "title"];
    for (var k = 0; k < order.length; k++) {
      var fv = entry.f[order[k]]; if (!fv) continue;
      var hits = [];
      ts.forEach(function (t) { var p = fv.s.indexOf(t); while (p >= 0 && hits.length < 20) { hits.push([p, p + t.length]); p = fv.s.indexOf(t, p + t.length); } });
      if (!hits.length) continue;
      hits.sort(function (a, b) { return a[0] - b[0]; });
      var o0 = fv.map[hits[0][0]], start = Math.max(0, o0 - 40), end = Math.min(fv.orig.length, o0 + 110);
      var frag = doc.createDocumentFragment();
      if (start > 0) frag.appendChild(doc.createTextNode("…"));
      var cur = start;
      hits.forEach(function (h) {
        var a = fv.map[h[0]], b = fv.map[h[1]];
        if (a < cur || a >= end) return;
        frag.appendChild(doc.createTextNode(fv.orig.slice(cur, a)));
        frag.appendChild(el("mark", null, fv.orig.slice(a, Math.min(b, end))));
        cur = Math.min(b, end);
      });
      frag.appendChild(doc.createTextNode(fv.orig.slice(cur, end)));
      if (end < fv.orig.length) frag.appendChild(doc.createTextNode("…"));
      return frag;
    }
    return entry.d.statement ? doc.createTextNode(entry.d.statement.slice(0, 120)) : null;
  }
  var TYPE_ZH = { claim: "主張", topic: "主題", compare: "比較", text: "原文段落" };

  function syncUrl(raw) {
    if (!window.history || !history.replaceState || root.classList.contains("sa")) return;  // single-file bundle: keep #route
    var p = [];
    if (raw) p.push("q=" + encodeURIComponent(raw));
    Object.keys(sel).forEach(function (k) { if (sel[k].value) p.push(k + "=" + encodeURIComponent(sel[k].value)); });
    try { history.replaceState(null, "", location.pathname + (p.length ? "?" + p.join("&") : "")); } catch (e) { /* file:// in some browsers */ }
  }

  function run() {
    var raw = q.value.trim(), ts = terms(raw);
    var anyFilter = Object.keys(sel).some(function (k) { return sel[k].value; });
    syncUrl(raw);
    while (out.firstChild) out.removeChild(out.firstChild);
    if (!ts.length && !anyFilter) {
      count.textContent = "輸入關鍵字，或用下面的條件篩選。可以用中文、希臘文或英文搜尋；常見簡體字也可以。";
      box.setAttribute("data-state", "idle");
      return;
    }
    var hits = [];
    docs.forEach(function (e) {
      if (!passes(e.d)) return;
      var s = ts.length ? score(e, ts) : 1;
      if (s > 0) hits.push([s, e]);
    });
    hits.sort(function (a, b) { return b[0] - a[0] || (a[1].d.order - b[1].d.order); });
    box.setAttribute("data-state", hits.length ? "results" : "empty");
    count.textContent = hits.length ? ("找到 " + hits.length + " 筆" + (raw ? "符合「" + raw + "」的內容" : "")) : "";
    if (!hits.length) {
      var em = el("div", "empty");
      em.appendChild(el("p", null, raw ? "找不到符合「" + raw + "」" + (anyFilter ? "且符合篩選條件" : "") + "的內容。" : "沒有符合這些篩選條件的內容。"));
      var ul = el("ul", "small");
      ["試著用較少或較短的字詞，例如「孝」「仇敵」「義」。", "原文用字可能不同：例如「爲」與「為」都可以搜尋到。", "希臘文不必輸入重音符號。"].forEach(function (s) { ul.appendChild(el("li", null, s)); });
      em.appendChild(ul);
      if (anyFilter) {
        var b = el("button", "theme-btn", "清除篩選條件");
        b.type = "button";
        b.addEventListener("click", function () { Object.keys(sel).forEach(function (k) { sel[k].value = ""; }); run(); });
        em.appendChild(b);
      }
      out.appendChild(em);
      return;
    }
    hits.slice(0, 200).forEach(function (h) {
      var d = h[1].d, card = el("article", "card result");
      var head = el("div", "tiny muted");
      head.appendChild(el("span", "b fill", TYPE_ZH[d.type] || d.type));
      if (d.context) head.appendChild(doc.createTextNode(" " + d.context));
      card.appendChild(head);
      var h3 = el("h3"); var a = el("a", null, d.title); a.href = root.classList.contains("sa") ? "#" + d.url : d.url; h3.appendChild(a); card.appendChild(h3);
      if (d.badge) card.appendChild(el("div", "tiny muted", d.badge));
      var sn = ts.length ? snippet(h[1], ts) : (d.statement ? doc.createTextNode(d.statement.slice(0, 140)) : null);
      if (sn) { var p = el("p", "snip"); p.appendChild(sn); card.appendChild(p); }
      out.appendChild(card);
    });
    if (hits.length > 200) out.appendChild(el("p", "small muted", "只顯示前 200 筆。"));
  }

  // initial state from URL
  var params = {};
  location.search.slice(1).split("&").forEach(function (kv) {
    if (!kv) return; var i = kv.indexOf("="); var k = i < 0 ? kv : kv.slice(0, i);
    var v = i < 0 ? "" : kv.slice(i + 1);
    try { params[decodeURIComponent(k)] = decodeURIComponent(v.replace(/\+/g, " ")); } catch (e) { /* ignore malformed */ }
  });
  if (params.q) q.value = params.q;
  Object.keys(sel).forEach(function (k) {
    if (params[k] && Array.prototype.some.call(sel[k].options, function (o) { return o.value === params[k]; })) sel[k].value = params[k];
  });
  var timer = null;
  q.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 120); });
  Object.keys(sel).forEach(function (k) { sel[k].addEventListener("change", run); });
  form.addEventListener("submit", function (ev) { ev.preventDefault(); run(); });
  if (reset) reset.addEventListener("click", function () { q.value = ""; Object.keys(sel).forEach(function (k) { sel[k].value = ""; }); run(); q.focus(); });
  run();
})();
