/* Shard mode: show one claim from data/claim-shards/<n>.json.gz (built by cekb/site3.py), then run claim.js. */
(function () {
  "use strict";
  var WMC = window.WMC, doc = document;
  var main = doc.getElementById("main"), status = doc.querySelector("[data-claim-status]");
  function say(t) { if (status) status.textContent = t; }
  var id = new URLSearchParams(location.search).get("id");
  if (!WMC || !WMC.claimShards || !id) { say("沒有指定主張。"); return; }
  var url = WMC.root + "data/claim-shards/" + WMC.claimShard(id) + ".json.gz";
  fetch(url).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.arrayBuffer();
  }).then(function (buf) {
    var u8 = new Uint8Array(buf);
    if (u8[0] === 0x1f && u8[1] === 0x8b) {           /* gzip bytes (normal case) */
      if (!("DecompressionStream" in window)) throw new Error("這個瀏覽器不支援解壓縮，請改用較新的瀏覽器。");
      return new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream("gzip"))).text();
    }
    return new TextDecoder().decode(u8);              /* server already decoded it */
  }).then(function (text) {
    var entry = JSON.parse(text)[id];
    if (!entry) { say("找不到這筆主張：" + id); return; }
    doc.title = entry[0] + " · World Moral Code";
    main.innerHTML = entry[1];                         /* built from our own data, escaped at build time */
    var s = doc.createElement("script"); s.src = WMC.root + "assets/claim.js"; doc.body.appendChild(s);
    if (location.hash) { var t = doc.getElementById(decodeURIComponent(location.hash.slice(1))); if (t) t.scrollIntoView(); }
  }).catch(function (e) { say("載入失敗：" + (e && e.message || e)); });
})();
