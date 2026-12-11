/* World Moral Code (phase 3) — shared helpers: theme, safe DOM building, storage, server sync,
   text folding for search. No dependencies; data text is always inserted as text, never as HTML. */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  var WMC = window.WMC = window.WMC || {};
  WMC.root = (doc.body && doc.body.getAttribute("data-root")) || "";
  /* claim links: one HTML file per claim, or (static hosting with a size limit) claim.html?id= + gzip shards */
  WMC.claimShards = +((doc.body && doc.body.getAttribute("data-claim-shards")) || 0);
  WMC.claimHref = function (id) {
    return WMC.root + (WMC.claimShards ? "claim.html?id=" + encodeURIComponent(id) : "claim/" + id + ".html");
  };
  WMC.claimShard = function (id) {   /* FNV-1a over UTF-8, same as cekb/site3.py claim_shard() */
    var b = new TextEncoder().encode(id), h = 0x811c9dc5;
    for (var i = 0; i < b.length; i++) { h ^= b[i]; h = Math.imul(h, 0x01000193) >>> 0; }
    return h % WMC.claimShards;
  };

  /* ------------------------------------------------------------ storage */
  WMC.store = {
    get: function (k, dflt) { try { var v = localStorage.getItem(k); return v == null ? dflt : JSON.parse(v); } catch (e) { return dflt; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  };

  /* ------------------------------------------------------------ DOM helper: h("div.cls", {attr}, children...) */
  WMC.h = function (sel, attrs) {
    var m = sel.split("."), el = doc.createElement(m[0] || "div");
    if (m.length > 1) el.className = m.slice(1).join(" ");
    var kids = Array.prototype.slice.call(arguments, 2);
    if (attrs && (typeof attrs !== "object" || attrs.nodeType || Array.isArray(attrs))) { kids.unshift(attrs); attrs = null; }
    if (attrs) Object.keys(attrs).forEach(function (k) {
      var v = attrs[k];
      if (v == null || v === false) return;
      if (k.slice(0, 2) === "on" && typeof v === "function") el.addEventListener(k.slice(2), v);
      else if (k === "text") el.textContent = v;
      else if (k === "value") el.value = v;
      else if (k === "checked") el.checked = !!v;
      else el.setAttribute(k, v === true ? "" : v);
    });
    (function add(list) {
      list.forEach(function (c) {
        if (c == null || c === false) return;
        if (Array.isArray(c)) add(c);
        else el.appendChild(c.nodeType ? c : doc.createTextNode(String(c)));
      });
    })(kids);
    return el;
  };
  WMC.clear = function (el) { while (el.firstChild) el.removeChild(el.firstChild); return el; };

  /* ------------------------------------------------------------ server (python3 -m cekb serve) */
  WMC.server = (function () {
    if (!/^https?:$/.test(location.protocol)) return Promise.resolve(false);
    return fetch(WMC.root + "api/ping", { cache: "no-store" }).then(function (r) { return r.ok; }).catch(function () { return false; });
  })();
  WMC.api = function (method, path, body) {
    return fetch(WMC.root + "api/" + path, { method: method, cache: "no-store",
      headers: body ? { "Content-Type": "application/json" } : {}, body: body ? JSON.stringify(body) : undefined })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  };

  /* ------------------------------------------------------------ reviews (human) */
  WMC.reviews = {
    KEY: "wmc-reviews-v1",
    all: function () { return WMC.store.get(this.KEY, []); },
    latest: function (id) { var xs = this.all().filter(function (r) { return r.record_id === id; }); return xs[xs.length - 1] || null; },
    add: function (entry) {
      var xs = this.all(); xs.push(entry); WMC.store.set(this.KEY, xs);
      return WMC.server.then(function (on) { return on ? WMC.api("POST", "reviews", entry).then(function () { return "server"; }) : "local"; });
    }
  };

  /* ------------------------------------------------------------ portfolio storage */
  WMC.portfolio = {
    KEY: "wmc-portfolio-v1",
    empty: function () { return { version: 1, updated: null, entries: [], rules: [], history: [] }; },
    load: function () {
      var local = WMC.store.get(this.KEY, null) || this.empty();
      return WMC.server.then(function (on) {
        if (!on) return local;
        return WMC.api("GET", "portfolio").then(function (srv) {
          if (srv && srv.updated && (!local.updated || srv.updated > local.updated)) { WMC.store.set(WMC.portfolio.KEY, srv); return srv; }
          return local;
        }).catch(function () { return local; });
      });
    },
    save: function (pf) {
      pf.updated = new Date().toISOString();
      WMC.store.set(this.KEY, pf);
      return WMC.server.then(function (on) { return on ? WMC.api("PUT", "portfolio", pf).then(function () { return "server"; }) : "local"; });
    },
    log: function (pf, entry) { entry.at = new Date().toISOString(); pf.history.push(entry); },
    addClaim: function (payload) {
      var self = this;
      return this.load().then(function (pf) {
        var dup = pf.entries.filter(function (e) { return e.source && e.source.id === payload.id; })[0];
        if (dup) return { pf: pf, entry: dup, existed: true };
        var e = { id: "e" + Date.now().toString(36), source: payload, status: "considering", wording: payload.principle,
                  reasons: [], reasons_own: "", rejected_premises: [], rejected_consequences: [], rejected_note: "",
                  situations: "", exceptions: "", priority: null, notes: "",
                  concepts: payload.stances || [], created: new Date().toISOString(), updated: new Date().toISOString() };
        pf.entries.push(e);
        self.log(pf, { entry: e.id, action: "add", claim: payload.id, title: payload.title });
        return self.save(pf).then(function (where) { return { pf: pf, entry: e, existed: false, where: where }; });
      });
    }
  };

  /* ------------------------------------------------------------ text folding (search) */
  var VARIANTS = "为為爲為爱愛义義礼禮恶惡敌敵报報亲親圣聖经經说說时時对對于於与與无無应應当當这這样樣么麼们們诚誠实實爷爺长長门門问問学學习習头頭听聽见見观觀觉覺视視让讓认認讨討论論语語马馬传傳统統养養护護饮飲劳勞难難颜顏权權节節邻鄰祷禱赐賜赏賞罚罰财財贫貧穷窮贵貴荣榮耻恥丑醜乐樂伤傷杀殺后後儿兒妇婦欲慾谎謊骗騙杀殺盗盜淫淫戒戒酒酒肉肉贪貪嗔瞋痴癡慈慈悲悲业業轮輪回迴净淨乐樂";
  var VMAP = {};
  for (var i = 0; i + 1 < VARIANTS.length; i += 2) VMAP[VARIANTS[i]] = VARIANTS[i + 1];
  var MARKS = /[̀-ͯ᷀-᷿⃐-⃿֑-ׇً-ٰٟ]/g;
  WMC.fold = function (s) {
    var out = "";
    Array.from(String(s || "").normalize("NFC")).forEach(function (ch) {
      var c = VMAP[ch] || ch;
      c = c.normalize("NFD").replace(MARKS, "").toLowerCase();
      if (c === "ς") c = "σ";
      out += c;
    });
    return out;
  };
  WMC.terms = function (q) { return WMC.fold(q).split(/[\s,.;:!?·'"“”‘’「」『』（）()《》〈〉、，。；：！？…—\-\[\]]+/).filter(Boolean); };

  /* ------------------------------------------------------------ theme */
  var btns = Array.prototype.slice.call(doc.querySelectorAll("[data-theme-toggle]"));
  function dark() { var t = root.getAttribute("data-theme"); if (t) return t === "dark"; return !!(window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches); }
  function label() { btns.forEach(function (b) { var d = dark(); b.textContent = d ? "切換為淺色" : "切換為深色"; b.setAttribute("aria-pressed", d ? "true" : "false"); }); }
  btns.forEach(function (b) { b.addEventListener("click", function () { var n = dark() ? "light" : "dark"; root.setAttribute("data-theme", n); try { localStorage.setItem("cekb-theme", n); } catch (e) {} label(); }); });
  label();

  /* ------------------------------------------------------------ anchors open enclosing <details> */
  function revealHash() {
    var id; try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { id = location.hash.slice(1); }
    if (!id) return;
    var el = doc.getElementById(id); if (!el) return;
    for (var d = el.closest("details"); d; d = d.parentElement && d.parentElement.closest("details")) d.open = true;
    el.scrollIntoView(); el.classList.add("flash"); setTimeout(function () { el.classList.remove("flash"); }, 1600);
  }
  window.addEventListener("hashchange", revealHash);
  if (location.hash) window.addEventListener("load", revealHash);

  /* ------------------------------------------------------------ head search: carry query */
  var hq = doc.querySelector(".head-search input[name=q]");
  if (hq && /search\.html$/.test(location.pathname)) { try { hq.value = new URLSearchParams(location.search).get("q") || ""; } catch (e) {} }
})();
