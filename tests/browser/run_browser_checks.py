"""Real-browser checks for the generated site (Firefox via geckodriver, WebDriver over HTTP; stdlib only).

    python -m cekb render
    python tests/browser/run_browser_checks.py [--geckodriver URL] [--shots DIR]

Starts a local HTTP server for review/, opens Firefox (headless) through an
existing geckodriver (default http://127.0.0.1:4446) or one it starts itself,
and checks search, filters, navigation, mode switching, mobile layout, dark
mode, the no-JavaScript fallback and output escaping. Writes a JSON report and
screenshots. Not part of `unittest discover` because it needs a browser.
"""

from __future__ import annotations

import argparse
import base64
import functools
import http.server
import json
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = ROOT / "review"


# ------------------------------------------------------------------ WebDriver client
class WD:
    def __init__(self, base: str):
        self.base = base.rstrip("/")
        self.sid = None

    def _req(self, method, path, body=None, timeout=60):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read() or b"{}").get("value")
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{method} {path}: {e.read()[:300]!r}") from None

    def start(self, prefs=None, width=1280, height=900):
        caps = {"capabilities": {"alwaysMatch": {"browserName": "firefox", "moz:firefoxOptions": {
            "args": ["-headless", f"--width={width}", f"--height={height}"], "prefs": prefs or {}}}}}
        self.sid = self._req("POST", "/session", caps, timeout=120)["sessionId"]
        self._req("POST", f"/session/{self.sid}/window/rect", {"width": width, "height": height})
        return self

    def quit(self):
        if self.sid:
            try:
                self._req("DELETE", f"/session/{self.sid}")
            finally:
                self.sid = None

    def go(self, url):
        self._req("POST", f"/session/{self.sid}/url", {"url": url})

    def js(self, script, *args):
        return self._req("POST", f"/session/{self.sid}/execute/sync", {"script": script, "args": list(args)})

    def wait(self, script, timeout=8.0, *args):
        end = time.time() + timeout
        while time.time() < end:
            v = self.js(script, *args)
            if v:
                return v
            time.sleep(0.15)
        return self.js(script, *args)

    def element_shot(self, element, path: Path):
        eid = next(iter(element.values()))
        png = self._req("GET", f"/session/{self.sid}/element/{eid}/screenshot")
        path.write_bytes(base64.b64decode(png))

    def phone(self, url: str, width: int = 375, height: int = 760):
        """Load url inside a same-origin iframe of phone width (Firefox windows cannot be narrower than ~500px).
        Returns (scrollWidth, clientWidth) measured inside the frame."""
        self.js("""document.body.innerHTML=''; document.body.style.margin='0';
                  var f=document.createElement('iframe'); f.id='phone'; f.style.border='0';
                  f.style.width=arguments[1]+'px'; f.style.height=arguments[2]+'px'; f.src=arguments[0];
                  document.body.appendChild(f);""", url, width, height)
        self.wait("var f=document.getElementById('phone'); return f && f.contentDocument && f.contentDocument.readyState==='complete' && f.contentDocument.querySelector('main')")
        time.sleep(0.25)
        return self.js("var d=document.getElementById('phone').contentDocument; return [d.documentElement.scrollWidth, d.documentElement.clientWidth]")

    def phone_shot(self, path: Path, max_height: int = 3200):
        """Full-page screenshot of the host page after growing the phone frame to its content height
        (an element screenshot would be clipped to the window)."""
        self.js("var f=document.getElementById('phone'); f.contentWindow.scrollTo(0,0);"
                "f.style.height=Math.min(f.contentDocument.documentElement.scrollHeight, arguments[0])+'px';"
                "document.body.style.width=f.style.width; document.body.style.background='#888';", max_height)
        time.sleep(0.3)
        self.shot(path, full=True)

    def shot(self, path: Path, full=False):
        ep = "/moz/screenshot/full" if full else "/screenshot"
        png = self._req("GET", f"/session/{self.sid}{ep}")
        path.write_bytes(base64.b64decode(png))


# ------------------------------------------------------------------ helpers
def free_port() -> int:
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args, **kwargs):  # noqa: D401 - silence per-request logging
        pass


def serve(root: Path) -> tuple[str, http.server.ThreadingHTTPServer]:
    port = free_port()
    handler = functools.partial(_QuietHandler, directory=str(root))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{port}/", srv


def ensure_driver(url: str) -> tuple[str, subprocess.Popen | None]:
    try:
        urllib.request.urlopen(url.rstrip("/") + "/status", timeout=3)
        return url, None
    except Exception:  # noqa: BLE001
        pass
    exe = shutil.which("geckodriver") or "/snap/bin/geckodriver"
    port = free_port()
    proc = subprocess.Popen([exe, "--port", str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)
    return f"http://127.0.0.1:{port}", proc


class Report:
    def __init__(self):
        self.items = []

    def check(self, name, ok, detail=""):
        self.items.append({"check": name, "ok": bool(ok), "detail": detail})
        print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
        return ok


RESULTS = "return document.querySelectorAll('#results article').length"


def run_standalone(driver_url: str, bundle: Path, shots: Path, rep: "Report") -> None:
    """Open the single-file bundle from file:// (offline: no server) and check routing and search."""
    import os
    snapdir = Path(os.path.expanduser("~/snap/firefox/common"))
    tmpdir = (snapdir if snapdir.exists() else Path("/tmp")) / "cekb-standalone-check"
    tmpdir.mkdir(parents=True, exist_ok=True)
    copy = tmpdir / bundle.name
    shutil.copyfile(bundle, copy)
    url = copy.as_uri()
    wd = WD(driver_url).start({"ui.systemUsesDarkTheme": 0}, 1200, 900)
    try:
        wd.go(url)
        vis = "return Array.from(document.querySelectorAll('section.page')).filter(s=>!s.hidden).map(s=>s.id)"
        rep.check("standalone file://: only home section visible", wd.js(vis) == ["index.html"], str(wd.js(vis)))
        wd.go(url + "#compare-rel.golden-rule.html")
        rep.check("standalone: hash route to comparison", wd.js(vis) == ["compare-rel.golden-rule.html"])
        wd.go(url + "#clm.an0207.a")
        rep.check("standalone: element anchor opens its page", wd.js(vis) == ["p-analects.02.07.html"])
        wd.go(url)
        wd.js("var f=document.querySelector('[id=\"index.html\"] form[data-search-form]'); f.querySelector('input[name=q]').value='孝'; f.requestSubmit();")
        n = wd.wait("return document.getElementById('search.html').hidden===false && document.querySelectorAll('#results article').length")
        rep.check("standalone: header search routes to search section with results", n and n > 5, f"{n} results")
        rep.check("standalone: route kept after search", wd.js("return location.hash") == "#search.html")
        rep.check("standalone: search box focused after routing", wd.js("return document.activeElement && document.activeElement.id") == "q")
        href = wd.js("var a=document.querySelector('#results article h3 a'); return a && a.getAttribute('href')")
        rep.check("standalone: search result links are in-page routes", bool(href) and href.startswith("#claim-"), str(href))
        wd.js("document.querySelector('#results article h3 a').click()")
        rep.check("standalone: clicking a search result opens that page", (wd.js(vis) or [""])[0] == (href or "#")[1:])
        wd.go(url + "#topic-filial.html")
        wd.js("document.querySelector('[id=\"topic-filial.html\"] .claim-mini h3 a').click()")
        rep.check("standalone: click claim link from topic", (wd.js(vis) or [""])[0].startswith("claim-"))
        rep.check("standalone: embedded data parses",
                  wd.js("return JSON.parse(document.getElementById('cekb-data').textContent).claims.length") >= 33)
        wd.go(url + "#compare-rel.injury-kindness.html")
        wd.shot(shots / "standalone-offline-compare.png")
    finally:
        wd.quit()
        shutil.rmtree(tmpdir, ignore_errors=True)


def run(driver_url: str, shots: Path) -> dict:
    shots.mkdir(parents=True, exist_ok=True)
    base, srv = serve(SITE)
    rep = Report()
    driver_url, proc = ensure_driver(driver_url)
    try:
        # ------------------------------------------------ desktop, light
        wd = WD(driver_url).start({"ui.systemUsesDarkTheme": 0}, 1280, 900)
        try:
            wd.go(base + "index.html")
            rep.check("home: js class set", wd.js("return document.documentElement.classList.contains('js')"))
            n_topics = wd.js("return document.querySelectorAll('main .grid a.card[href^=\"topic-\"]').length")
            rep.check("home: topic cards", n_topics == 7, f"{n_topics} topic cards")
            rep.check("home: no 'null' text", "null" not in wd.js("return document.querySelector('main').innerText"))
            wd.shot(shots / "home-desktop-light.png", full=True)

            # search
            wd.go(base + "search.html?q=" + urllib.request.quote("孝"))
            n = wd.wait(RESULTS)
            rep.check("search 孝: results", n and n > 5, f"{n} results")
            rep.check("search 孝: highlights", wd.js("return document.querySelectorAll('#results mark').length") > 0)
            wd.shot(shots / "search-desktop.png", full=True)
            wd.go(base + "search.html?q=" + urllib.request.quote("爱仇敌"))
            hit = wd.wait("return Array.from(document.querySelectorAll('#results a')).some(a => a.getAttribute('href') === 'claim-clm.mt0543.a.html')")
            rep.check("search simplified 爱仇敌 finds 愛仇敵 claim", hit)
            wd.go(base + "search.html?q=" + urllib.request.quote("αγαπατε"))
            n = wd.wait(RESULTS)
            rep.check("search Greek without accents", n and n > 0, f"{n} results")
            wd.go(base + "search.html?q=" + urllib.request.quote("以直報怨"))
            first = wd.wait("var a=document.querySelector('#results article h3 a');return a&&a.getAttribute('href')")
            rep.check("search exact phrase ranks claim first", first and first.startswith(("claim-clm.an1436", "compare-rel.injury")), str(first))

            # filters
            wd.go(base + "search.html?q=" + urllib.request.quote("愛") + "&trad=christianity")
            wd.wait(RESULTS)
            ctx = wd.js("return Array.from(document.querySelectorAll('#results article')).map(a => [a.querySelector('.b.fill').textContent, a.querySelector('.tiny').textContent])")
            claims = [c for k, c in (ctx or []) if k == "主張"]
            rep.check("filter tradition=christianity", claims and all("基督" in c for c in claims),
                      f"{len(ctx or [])} results, {len(claims)} claims, all Christian")
            sel = wd.js("return document.getElementById('f-trad').value")
            rep.check("filter restored from URL", sel == "christianity")
            wd.js("var s=document.getElementById('f-type'); s.value='compare'; s.dispatchEvent(new Event('change'));")
            kinds = wd.wait("var k=Array.from(document.querySelectorAll('#results article .b.fill')).map(e=>e.textContent);return k.length?k:null")
            rep.check("filter type=compare", kinds and set(kinds) == {"比較"}, str(kinds))
            rep.check("URL updated by filters", "type=compare" in wd.js("return location.search"))
            wd.go(base + "search.html?topic=topic.filial&type=claim")
            n = wd.wait(RESULTS)
            rep.check("filter-only browse (topic, no query)", n == 12, f"{n} results")

            # empty / hostile input
            wd.go(base + "search.html?q=zzqqxx")
            rep.check("no results message", wd.wait("return !!document.querySelector('#results .empty')"))
            wd.go(base + "search.html?q=zzqqxx&trad=confucianism")
            rep.check("no results offers clearing filters", wd.wait("return !!document.querySelector('#results .empty button')"))
            wd.shot(shots / "search-empty.png")
            evil = "<img src=x onerror=window.__pwned=1>"
            wd.go(base + "search.html?q=" + urllib.request.quote(evil))
            time.sleep(0.6)
            rep.check("search input is not interpreted as HTML",
                      wd.js("return !window.__pwned && !document.querySelector('#results img')"))

            # navigation: topic -> claim -> text -> audit; compare -> claims
            wd.go(base + "topic-filial.html")
            href = wd.js("return document.querySelector('.claim-mini h3 a').getAttribute('href')")
            wd.go(base + href)
            title = wd.js("return document.querySelector('h1').textContent")
            rep.check("topic -> claim page", href.startswith("claim-") and bool(title), f"{href}: {title}")
            audit = wd.js("return document.querySelector('.modes a').getAttribute('href')")
            wd.go(base + audit)
            frag = audit.split("#", 1)[1]
            rep.check("explore claim -> audit card (mode switch)", wd.js("return !!document.getElementById(arguments[0])", frag), audit)
            back = wd.js("return document.querySelector('.modes a').getAttribute('href')")
            rep.check("audit page -> explore counterpart", back.startswith("text-"), back)
            for rid in ("rel.golden-rule", "rel.injury-kindness", "rel.righteousness-over-life"):
                wd.go(base + f"compare-{rid}.html")
                heads = wd.js("return Array.from(document.querySelectorAll('h2')).map(h => h.textContent)")
                need = ["兩邊各自在回答什麼", "判斷", "共享的規範內容", "差在哪裡：形式、理由、前提與世界觀", "目前不能這樣說", "候選分類與複核"]
                missing = [h for h in need if h not in heads]
                rep.check(f"compare reading structure: {rid}", not missing, f"missing {missing}" if missing else "")
                links = wd.js("return Array.from(document.querySelectorAll('.side-a h3 a, .side-b h3 a')).map(a=>a.getAttribute('href'))")
                rep.check(f"compare -> both claims: {rid}", len(links) == 2 and all(l.startswith("claim-") for l in links))
                wd.shot(shots / f"compare-{rid}-desktop.png", full=True)
            wd.go(base + "compare-rel.golden-rule.html")
            rep.check("contested comparison shows candidates, no single label",
                      "有爭議" in wd.js("return document.querySelector('.verdict').innerText"))
            wd.go(base + "claim-clm.an0207.a.html")
            wd.shot(shots / "claim-desktop.png", full=True)
            wd.go(base + "p-analects.02.07.html")
            wd.shot(shots / "audit-passage-desktop.png")
            wd.go(base + "comparisons.html#rel.zhi-inward")
            rep.check("audit comparisons anchor", wd.js("return !!document.getElementById('rel.zhi-inward')"))
            # theme toggle
            wd.go(base + "index.html")
            wd.js("document.querySelector('[data-theme-toggle]').click()")
            rep.check("theme toggle switches to dark", wd.js("return document.documentElement.getAttribute('data-theme')") == "dark")
            rep.check("theme button label states the action and pressed state",
                      wd.js("var b=document.querySelector('[data-theme-toggle]'); return b.textContent + '|' + b.getAttribute('aria-pressed')") == "切換為淺色|true")
            wd.js("document.querySelector('[data-theme-toggle]').click()")
            rep.check("theme toggle switches back", wd.js("return document.documentElement.getAttribute('data-theme')") == "light")
        finally:
            wd.quit()

        # ------------------------------------------------ phone width (375 CSS px), dark (system)
        wd = WD(driver_url).start({"ui.systemUsesDarkTheme": 1}, 500, 900)
        try:
            pages = ["index.html", "topics.html", "topic-responding-to-wrong.html", "topic-filial.html",
                     "claim-clm.mt0538.a.html", "claim-clm.an0207.a.html", "compare.html",
                     "compare-rel.golden-rule.html", "compare-rel.injury-kindness.html",
                     "compare-rel.righteousness-over-life.html", "compare-rel.zhi-inward.html", "texts.html",
                     "text-matthew.05.38-42.html", "search.html?q=%E5%AD%9D", "guide.html",
                     "audit-index.html", "p-matthew.05.38-42.html", "comparisons.html", "failures.html", "taxonomy.html"]
            wd.go(base + "index.html")
            for p in pages:
                sw, cw = wd.phone(base + p)
                rep.check(f"phone 375px no horizontal scroll: {p}", sw <= cw + 1, f"scrollWidth {sw} vs {cw}")
                wd.go(base + "index.html")
            bg = wd.js("return getComputedStyle(document.body).backgroundColor")
            rep.check("dark mode follows system preference", bg in ("rgb(24, 23, 21)",), bg)
            for p, name in [("index.html", "home-phone-dark.png"), ("compare-rel.injury-kindness.html", "compare-phone-dark.png"),
                            ("claim-clm.mt0538.a.html", "claim-phone-dark.png"), ("search.html?q=%E4%BB%87%E6%95%B5", "search-phone-dark.png")]:
                wd.phone(base + p)
                wd.phone_shot(shots / name)
                wd.go(base + "index.html")
            wd.shot(shots / "home-desktop-dark.png", full=True)
        finally:
            wd.quit()

        # ------------------------------------------------ JavaScript disabled
        wd = WD(driver_url).start({"javascript.enabled": False}, 1100, 900)
        try:
            wd.go(base + "search.html?q=" + urllib.request.quote("孝"))
            vis = wd.js("return 1")  # scripts still allowed for WebDriver itself
            fallback = wd.js("var e=document.querySelector('.no-js-only'); return e && getComputedStyle(e).display !== 'none'")
            rep.check("no-JS: search page shows full claim list", fallback)
            n = wd.js("return document.querySelectorAll('.no-js-only li a').length")
            rep.check("no-JS: list contains every claim", n >= 33, f"{n} links")
            hidden = wd.js("var e=document.querySelector('.filters'); return getComputedStyle(e).display === 'none'")
            rep.check("no-JS: inert filter controls hidden", hidden)
            wd.shot(shots / "search-nojs.png")
            wd.go(base + "compare-rel.golden-rule.html")
            rep.check("no-JS: comparison page readable", "共享的規範內容" in wd.js("return document.body.innerText"))
            _ = vis
        finally:
            wd.quit()
        # build the bundle fresh from the current review/ (never test a stale dist/ file)
        import tempfile
        sys.path.insert(0, str(ROOT))
        from cekb import standalone
        bundle = Path(tempfile.mkdtemp(prefix="cekb-bundle-")) / "review-standalone.html"
        bundle.write_text(standalone.build(SITE), encoding="utf-8")
        run_standalone(driver_url, bundle, shots, rep)
    finally:
        srv.shutdown()
        if proc:
            proc.terminate()
    out = {"browser": "Firefox (headless) via geckodriver", "checks": rep.items,
           "passed": sum(i["ok"] for i in rep.items), "failed": sum(not i["ok"] for i in rep.items),
           "screenshots": sorted(p.name for p in shots.glob("*.png"))}
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--geckodriver", default="http://127.0.0.1:4446")
    ap.add_argument("--shots", default=str(ROOT / "docs" / "screenshots" / "phase2"))
    ap.add_argument("--report", default=str(ROOT / "docs" / "screenshots" / "phase2" / "browser-checks.json"))
    a = ap.parse_args()
    res = run(a.geckodriver, Path(a.shots))
    Path(a.report).write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{res['passed']} passed, {res['failed']} failed")
    return 1 if res["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
