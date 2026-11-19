/* Claim page: add to the Personal Ethics Portfolio; record a human review. */
(function () {
  "use strict";
  var WMC = window.WMC, doc = document;
  var dataEl = doc.getElementById("claim-data");
  if (!WMC || !dataEl) return;
  var payload; try { payload = JSON.parse(dataEl.textContent); } catch (e) { return; }
  var status = doc.querySelector(".act-status");
  function say(t) { if (status) status.textContent = t; }

  var addBtn = doc.querySelector("[data-add-portfolio]");
  if (addBtn) addBtn.addEventListener("click", function () {
    addBtn.disabled = true;
    WMC.portfolio.addClaim(payload).then(function (r) {
      say(r.existed ? "已經在你的倫理準則裡。" : (r.where === "server" ? "已加入，並存到 portfolio/。" : "已加入（存在這個瀏覽器）。"));
      var a = WMC.h("a", { href: WMC.root + "portfolio.html#" + r.entry.id, text: "前往我的倫理準則 →" });
      status.appendChild(doc.createTextNode(" ")); status.appendChild(a);
    }).catch(function () { say("無法儲存（瀏覽器不允許 localStorage？）"); addBtn.disabled = false; });
  });

  var dlg = doc.getElementById("review-dialog");
  var openBtn = doc.querySelector("[data-open-review]");
  function showLatest() {
    var r = WMC.reviews.latest(payload.id);
    if (r) say("你上次的審閱：" + ({ accept: "忠實", needs_revision: "需要修改", reject: "不成立", comment: "意見" }[r.decision] || r.decision) + "（" + r.at.slice(0, 10) + "）");
  }
  showLatest();
  if (openBtn && dlg && dlg.showModal) {
    openBtn.addEventListener("click", function () {
      var form = dlg.querySelector("form");
      var who = WMC.store.get("wmc-reviewer", "");
      if (who) form.reviewer.value = who;
      dlg.showModal();
    });
    dlg.addEventListener("close", function () {
      if (dlg.returnValue !== "save") return;
      var form = dlg.querySelector("form");
      var dec = form.querySelector("input[name=decision]:checked");
      if (!dec) return;
      var who = (form.reviewer.value || "").trim() || "anonymous";
      WMC.store.set("wmc-reviewer", who);
      var entry = { record_id: payload.id, decision: dec.value, reviewer: "human:" + who, note: form.note.value || "", at: new Date().toISOString() };
      WMC.reviews.add(entry).then(function (where) {
        say(where === "server" ? "審閱已寫入 data/reviews.jsonl。" : "審閱已存在這個瀏覽器；可在「審閱」頁匯出。");
      });
      form.reset();
    });
  } else if (openBtn) { openBtn.style.display = "none"; }
})();
