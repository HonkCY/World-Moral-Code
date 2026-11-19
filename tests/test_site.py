"""Generated site: reproducibility, links, escaping, explore-mode content rules, search index."""

from __future__ import annotations

import copy
import json
import os
import re
import tempfile
import unittest
from pathlib import Path

from cekb import linkcheck, render
from cekb.kb import load_phase12 as load


def build(kb=None) -> Path:
    d = Path(tempfile.mkdtemp(prefix="cekb-site-"))
    render.build(d, kb=kb)
    return d


def text_of(html: str) -> str:
    html = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    return re.sub(r"<[^>]+>", " ", html)


class TestMarkdownRobustness(unittest.TestCase):
    def test_hash_lines_that_are_not_headings_do_not_hang(self):
        import subprocess
        import sys
        code = ("from cekb import mdlite; print(len(mdlite.render('#tag\\n#####x\\n#!/bin/sh\\ntext\\n# Real heading')))")
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=20,
                           cwd=str(Path(__file__).resolve().parents[1]))
        self.assertEqual(r.returncode, 0, r.stderr)
        from cekb import mdlite
        html = mdlite.render("#tag\n# Real heading")
        self.assertIn("<p>#tag</p>", html)
        self.assertIn("<h1", html)


class TestSite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["SOURCE_DATE_EPOCH"] = "1794873600"
        cls.kb = load()
        cls.site = build()

    @classmethod
    def tearDownClass(cls):
        os.environ.pop("SOURCE_DATE_EPOCH", None)

    def test_reproducible(self):
        again = build()
        a = {p.relative_to(self.site): p.read_bytes() for p in self.site.rglob("*") if p.is_file()}
        b = {p.relative_to(again): p.read_bytes() for p in again.rglob("*") if p.is_file()}
        self.assertEqual(a.keys(), b.keys())
        self.assertEqual([k for k in a if a[k] != b[k]], [])

    def test_links_and_anchors(self):
        self.assertEqual(linkcheck.check_site(self.site), [])

    def test_every_record_has_a_page_in_both_modes(self):
        for cid, c in self.kb.claims.items():
            self.assertTrue((self.site / f"claim-{cid}.html").exists(), cid)
            self.assertIn(f'id="{cid}"', (self.site / f"p-{c['segment_ids'][0]}.html").read_text(encoding="utf-8"))
        for rid in self.kb.relations:
            self.assertTrue((self.site / f"compare-{rid}.html").exists(), rid)
        for tid in self.kb.topics:
            self.assertTrue((self.site / f"{tid.replace('.', '-')}.html").exists(), tid)
        for sid in self.kb.segments:
            self.assertTrue((self.site / f"text-{sid}.html").exists(), sid)

    def test_explore_pages_hide_empty_fields(self):
        explore = [p for p in self.site.glob("*.html")
                   if p.name.startswith(("claim-", "compare-", "topic", "text", "index", "search", "guide"))]
        self.assertTrue(explore)
        for p in explore:
            html = p.read_text(encoding="utf-8")
            html = re.sub(r"(?s)<details class=\"box\"><summary>判斷的歷史.*?</details>", " ", html)  # quoted history
            t = text_of(html)
            self.assertNotRegex(t, r"\bnull\b|\bNone\b|undefined", p.name)

    def test_inference_never_shown_as_original(self):
        """A claim element at a non-primary layer must never carry an 'original text says' badge."""
        for cid, c in self.kb.claims.items():
            page = (self.site / f"claim-{cid}.html").read_text(encoding="utf-8")
            if c["principle"]["support"]["layer"] != "primary_text":
                head = page.split("<h2>關鍵文字</h2>")[0]
                self.assertNotIn("原文有直接依據", head, cid)

    def test_untrusted_text_is_escaped(self):
        kb = copy.deepcopy(self.kb)
        c = kb.claims["clm.an0207.a"]
        c["title_zh"] = '<script>alert("t")</script><img src=x onerror=1>'
        c["principle"]["statement_zh"] = "</script><b>bold</b>"
        out = build(kb)
        page = (out / "claim-clm.an0207.a.html").read_text(encoding="utf-8")
        self.assertNotIn('<script>alert("t")', page)
        self.assertNotIn("<img src=x", page)
        self.assertIn("&lt;script&gt;", page)
        idx = (out / "assets" / "search-index.js").read_text(encoding="utf-8")
        self.assertNotIn("</script>", idx)
        js = (out / "assets" / "app.js").read_text(encoding="utf-8")
        self.assertNotIn("innerHTML", js.replace("document.body.innerHTML", ""))

    def test_search_index_covers_everything_and_points_to_pages(self):
        raw = (self.site / "assets" / "search-index.js").read_text(encoding="utf-8")
        data = json.loads(raw[raw.index("=") + 1:].rstrip().rstrip(";").replace("<\\/", "</"))
        kinds = {}
        for d in data["docs"]:
            kinds.setdefault(d["type"], set()).add(d["id"])
            self.assertTrue((self.site / d["url"]).exists(), d["url"])
        self.assertEqual(kinds["claim"], set(self.kb.claims))
        self.assertEqual(kinds["compare"], set(self.kb.relations))
        self.assertEqual(kinds["topic"], set(self.kb.topics))
        self.assertEqual(kinds["text"], set(self.kb.segments))

    def test_modes_link_to_each_other(self):
        claim = (self.site / "claim-clm.an1436.a.html").read_text(encoding="utf-8")
        self.assertIn('href="p-analects.14.36.html#clm.an1436.a"', claim)
        audit = (self.site / "p-analects.14.36.html").read_text(encoding="utf-8")
        self.assertIn('href="claim-clm.an1436.a.html"', audit)
        self.assertIn('href="text-analects.14.36.html"', audit)

    def test_standalone_bundle_anchors_all_resolve(self):
        import html as _html
        from cekb import standalone
        doc = standalone.build(self.site)
        ids = {_html.unescape(i) for i in re.findall(r'\bid="([^"]*)"', doc)}
        links = [_html.unescape(h) for h in re.findall(r'href="#([^"]*)"', doc)]
        self.assertEqual([h for h in links if h not in ids], [])
        self.assertEqual(re.findall(r'(?:href|action)="(?!#|https?:)[^"]*"', doc), [])

    def test_validate_does_not_mutate_kb(self):
        from cekb.validate import collect_errors
        kb = copy.deepcopy(self.kb)
        kb.relations["rel.golden-rule"]["unexpected_field"] = 1
        errs = collect_errors(kb)
        self.assertTrue(any("rel.golden-rule" in e for e in errs))
        self.assertIn("rel.golden-rule", kb.relations)

    def test_contested_relation_has_no_single_label(self):
        page = (self.site / "compare-rel.golden-rule.html").read_text(encoding="utf-8")
        verdict = page.split('class="verdict"')[1].split("</div>")[0]
        self.assertIn("有爭議", verdict)


if __name__ == "__main__":
    unittest.main()
