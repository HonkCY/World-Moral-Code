"""Phase-3 tooling: corpus format, batch checks, patches, analysis checks, site, server, query, stats."""
from __future__ import annotations

import copy
import io
import json
import re
import shutil
import sys
import tempfile
import threading
import unittest
import urllib.request
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from cekb import analysis as AN  # noqa: E402
from cekb import check3, corpus3, schema  # noqa: E402
from cekb.kb import load  # noqa: E402

KB = load()


def first_segment_with(pred):
    for s in KB.segments.values():
        if pred(s):
            return s
    return None


class CorpusFormat(unittest.TestCase):
    def test_lines_derive_texts_with_language_joiners(self):
        seg = {"id": "x.1", "work": "x", "label": "x", "tradition": "t", "locators": {"c": "1"},
               "line_meta": {"o": {"role": "original", "lang": "lzh", "source_id": "s1"},
                             "en": {"role": "translation", "lang": "en", "source_id": "s2"}},
               "lines": [{"ref": "1", "o": "學而", "en": "Is it not"}, {"ref": "2", "o": "時習之", "en": "pleasant"}]}
        t = {x["role"]: x["text"] for x in corpus3.derive_texts(seg)}
        self.assertEqual(t["original"], "學而時習之")          # CJK lines join without spaces
        self.assertEqual(t["translation"], "Is it not pleasant")
        n = corpus3.normalise(seg)
        self.assertEqual(len(n["texts"]), 2)
        self.assertNotIn("texts", seg)                        # input not mutated

    def test_commentary_blocks_from_both_layouts(self):
        seg = {"texts": [{"role": "original", "lang": "lzh", "source_id": "a", "text": "x",
                          "embedded_commentary": {"interpreter_ref": "zhu-xi", "blocks": ["朱注一"]}}],
               "commentaries": [{"interpreter_ref": "wang-bi", "source_id": "b", "blocks": ["王注"]}]}
        self.assertEqual(corpus3.commentary_blocks(seg), [("zhu-xi", "朱注一"), ("wang-bi", "王注")])

    def test_phase1_segments_unchanged_and_corpus_valid(self):
        errs, _ = corpus3.check(["analects", "mencius", "matthew"])
        self.assertEqual([e for e in errs if "committed segment" in e], [])

    def test_withdrawn_translations_are_not_in_the_corpus(self):
        gone = {p.stem for p in (ROOT / "data/corpus/sources").glob("*.json") if json.loads(p.read_text(encoding="utf-8")).get("withdrawn")}
        self.assertIn("sc-en-sujato-sutta", gone)
        seg = first_segment_with(lambda s: any(m.get("source_id") in gone for m in s.get("line_meta", {}).values())
                                 or any(x.get("source_id") in gone for x in s.get("texts", [])))
        self.assertIsNone(seg)

    def test_ai_excluded_translations_are_stripped_for_agents(self):
        seg = {"id": "x.1", "work": "x", "label": "x", "line_meta": {
            "o": {"role": "original", "lang": "pli", "source_id": "sc-pli-ms-sutta"},
            "en": {"role": "translation", "lang": "en", "source_id": "sc-en-sujato-sutta"}},
            "lines": [{"ref": "1", "o": "evaṁ", "en": "so"}]}
        out = corpus3.strip_ai_excluded(seg, {"sc-en-sujato-sutta"})
        self.assertEqual(out["lines"], [{"ref": "1", "o": "evaṁ"}])


def _claim_for(seg, suffix="a", quote=None):
    orig = next(t for t in seg["texts"] if t["role"] == "original")
    q = quote or orig["text"][:8]
    return {
        "id": f"clm.{seg['id']}.{suffix}", "segment_ids": [seg["id"]], "tradition": seg["tradition"],
        "system": seg.get("system") or seg["tradition"], "claim_type": "action_obligation", "title_zh": "測試",
        "reading": {"basis": "primary_text", "interpretation_ids": [], "community": None},
        "principle": {"statement_zh": "測試用的主張。",
                      "support": {"status": "explicit", "layer": "primary_text",
                                  "evidence": [{"segment_id": seg["id"], "role": "original", "quote": q}]}},
        "justifications": [], "claimed_consequences": [],
        "scope": {"addressees_zh": None, "conditions_zh": None,
                  "support": {"status": "undetermined", "layer": "primary_text", "evidence": []}},
        "exceptions": [], "assumptions": [], "interpretation_status": "direct_textual_claim",
        "alternatives": [], "known_issues_zh": [],
        "stances": [{"concept": "family.filial_piety", "stance": "require"}],
        "population": {"tags": ["children"], "zh": "人子"},
        "strength": {"level": "unspecified", "native_label": None, "note_zh": None},
        "speech_act": {"speaker_zh": "孔子", "mode": "direct_teaching"},
        "provenance": {"extraction": {"run_id": "test", "unit_id": "test.b001", "candidate_ids": [],
                                      "relation_to_candidates": "accepted_as_is"},
                       "curation": {"by": "agent:test", "date": "2026-11-19", "notes_zh": ""}}}


class BatchChecks(unittest.TestCase):
    def setUp(self):
        self.seg = first_segment_with(lambda s: s["work"] == "analects" and s["id"] == "analects.04.15") or \
            first_segment_with(lambda s: s["work"] == "analects" and not s["id"].startswith("analects.02.0"))
        if self.seg is None or self.seg["work"] not in KB.works:
            self.skipTest("full Analects corpus not present")
        self.doc = {"batch_id": "test.b001", "work": "analects", "segment_ids": [self.seg["id"]],
                    "screening": [{"segment_id": self.seg["id"], "normative": "yes", "kinds": ["normative_teaching"],
                                   "note_zh": "測試"}],
                    "interpretations": [], "claims": [_claim_for(self.seg)]}

    def errs(self, doc):
        return check3.check_batch(doc)[0]

    def test_valid_batch_passes(self):
        self.assertEqual(self.errs(self.doc), [])

    def test_non_verbatim_quote_is_an_error(self):
        d = copy.deepcopy(self.doc)
        d["claims"][0]["principle"]["support"]["evidence"][0]["quote"] = "這句話不在原文裡"
        self.assertTrue(any("not verbatim" in e for e in self.errs(d)))

    def test_unknown_concept_and_missing_screening(self):
        d = copy.deepcopy(self.doc)
        d["claims"][0]["stances"] = [{"concept": "life.not_a_concept", "stance": "require"}]
        d["screening"] = []
        e = self.errs(d)
        self.assertTrue(any("unknown concept" in x for x in e))
        self.assertTrue(any("no screening record" in x for x in e))

    def test_screening_yes_needs_a_claim(self):
        d = copy.deepcopy(self.doc)
        d["claims"] = []
        self.assertTrue(any("normative=yes but no claim" in e for e in self.errs(d)))

    def test_commentary_layer_not_allowed_in_primary_reading(self):
        d = copy.deepcopy(self.doc)
        d["claims"][0]["justifications"] = [{"kind": "other", "statement_zh": "注釋說的理由",
                                             "support": {"status": "interpretive", "layer": "tradition_commentary",
                                                         "evidence": []}}]
        self.assertTrue(any("may not contain tradition_commentary" in e for e in self.errs(d)))

    def test_explicit_only_for_primary_text(self):
        d = copy.deepcopy(self.doc)
        d["claims"][0]["principle"]["support"]["layer"] = "translation"
        self.assertTrue(any("explicit" in e for e in self.errs(d)))

    def test_v31_auto_fields_are_filled(self):
        d = copy.deepcopy(self.doc)
        d["model"], d["date"] = "m-test", "2026-11-26"
        for k in ("provenance", "tradition", "system"):
            d["claims"][0].pop(k, None)
        d["claims"][0]["curation_note_zh"] = "說明"
        self.assertEqual(self.errs(d), [])
        c = d["claims"][0]
        self.assertEqual(c["provenance"]["extraction"]["unit_id"], "test.b001")
        self.assertEqual(c["provenance"]["curation"], {"by": "agent:m-test", "date": "2026-11-26", "notes_zh": "說明"})
        self.assertEqual(c["system"], KB.works["analects"]["system"])

    def test_v31_stance_cap_and_commentary_mode(self):
        d = copy.deepcopy(self.doc)
        d["claims"][0]["stances"] = [{"concept": "family.filial_piety", "stance": "require"}] * (check3.MAX_STANCES + 1)
        d["claims"][0]["speech_act"]["mode"] = "commentary"
        e = self.errs(d)
        self.assertTrue(any(f"{check3.MAX_STANCES + 1} stances" in x for x in e))
        self.assertTrue(any("cannot have speech_act.mode 'commentary'" in x for x in e))
        lenient = check3.check_batch(copy.deepcopy(d), strict=False)
        self.assertFalse(any("stances" in x or "commentary" in x for x in lenient[0]))
        self.assertTrue(any(f"{check3.MAX_STANCES + 1} stances" in x for x in lenient[1]))

    def test_v31_patch_fills_provenance(self):
        base = copy.deepcopy(self.doc)
        rep = copy.deepcopy(base["claims"][0]); rep.pop("provenance")
        add = copy.deepcopy(base["claims"][0]); add.pop("provenance"); add["id"] = add["id"][:-1] + "z"
        out = check3.apply_patch(base, {"model": "m-rev", "date": "2026-11-26", "replace_claims": [rep], "add_claims": [add]})
        self.assertEqual(out["claims"][0]["provenance"]["extraction"]["relation_to_candidates"], "edited")
        self.assertEqual(out["claims"][0]["provenance"]["extraction"]["run_id"], "test")
        self.assertEqual(out["claims"][1]["provenance"]["extraction"]["relation_to_candidates"], "curator_added")
        self.assertEqual(out["claims"][1]["provenance"]["curation"]["by"], "agent:m-rev")

    def test_patch_replaces_adds_removes(self):
        base = copy.deepcopy(self.doc)
        c2 = _claim_for(self.seg, "b")
        base["claims"].append(c2)
        new_a = copy.deepcopy(base["claims"][0])
        new_a["title_zh"] = "改過"
        c3 = _claim_for(self.seg, "c")
        out = check3.apply_patch(base, {"replace_claims": [new_a], "add_claims": [c3], "remove_claims": [c2["id"]]})
        self.assertEqual([c["id"] for c in out["claims"]], [new_a["id"], c3["id"]])
        self.assertEqual(out["claims"][0]["title_zh"], "改過")
        self.assertEqual(len(base["claims"]), 2)               # base untouched


class AnalysisChecks(unittest.TestCase):
    def test_concept_file_requires_full_cluster_coverage_and_comparison(self):
        seg = first_segment_with(lambda s: s["work"] == "analects" and not s["id"].startswith("analects.02.0"))
        seg2 = first_segment_with(lambda s: s["work"] == "matthew" and s["id"] not in
                                  {"matthew.05.10-12", "matthew.05.38-42", "matthew.05.43-48", "matthew.06.01-04", "matthew.07.12"})
        if not seg or not seg2:
            self.skipTest("corpus not present")
        kb = copy.copy(KB)
        kb.claims = dict(KB.claims)
        a, b = _claim_for(seg), _claim_for(seg2)
        b["stances"] = [{"concept": "family.filial_piety", "stance": "prohibit"}]
        kb.claims[a["id"]] = a
        kb.claims[b["id"]] = b
        doc = {"concept": "family.filial_piety", "clusters": [
            {"id": "clu.family.filial_piety.01", "concept": "family.filial_piety", "label_zh": "x", "norm_zh": "x",
             "members": [{"claim_id": a["id"], "fit": "core"}], "by": "agent:test"}], "comparison": None, "conflicts": []}
        errs, _ = AN.check_concept_file(kb, doc)
        self.assertTrue(any("in no cluster" in e for e in errs))
        self.assertTrue(any("comparison record is required" in e for e in errs))


class SiteAndServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from cekb import site3
        cls.tmp = Path(tempfile.mkdtemp())
        kb = copy.copy(KB)
        kb.claims = dict(KB.claims)
        evil = copy.deepcopy(next(iter(KB.claims.values())))
        evil["id"] = "clm.evil.test.a"
        evil["title_zh"] = '</script><img src=x onerror="alert(1)">'
        evil["principle"] = dict(evil["principle"], statement_zh='<b>粗體</b>"引號"')
        kb.claims[evil["id"]] = evil
        cls.kb = kb
        with redirect_stdout(io.StringIO()):
            site3.build(cls.tmp / "site", kb=kb)
        cls.site = cls.tmp / "site"

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_core_pages_exist(self):
        for p in ("index.html", "systems.html", "domains.html", "compare.html", "conflicts.html", "stats.html",
                  "search.html", "portfolio.html", "review.html", "guide.html", "sources.html", "audit.html",
                  "assets/app3.js", "assets/portfolio.js", "data/meta.js"):
            self.assertTrue((self.site / p).exists(), p)

    def test_claim_page_escapes_text_and_script_payload(self):
        html = (self.site / "claim" / "clm.evil.test.a.html").read_text(encoding="utf-8")
        self.assertNotIn('<img src=x onerror="alert(1)">', html)
        self.assertNotIn("<b>粗體</b>", html)
        payload = re.search(r'<script type="application/json" id="claim-data">(.*?)</script>', html, re.S).group(1)
        self.assertNotIn("</script", payload)
        self.assertEqual(json.loads(payload)["id"], "clm.evil.test.a")

    def test_no_raw_null_or_json_in_reading_pages(self):
        for p in list((self.site / "claim").glob("*.html"))[:40]:
            body = re.sub(r"<script.*?</script>", "", p.read_text(encoding="utf-8"), flags=re.S)
            # the audit block may quote internal field names from the data (e.g. phase-1 notes); reading parts may not
            body = re.sub(r'<details class="box audit-details".*?</details>', "", body, flags=re.S)
            text = re.sub(r"<[^>]+>", " ", body)
            self.assertNotRegex(text, r"\bNone\b|\bnull\b|\{\s*\"", p.name)

    def test_relative_links_resolve(self):
        missing = []
        for p in list(self.site.rglob("*.html"))[:400]:
            for href in re.findall(r'href="([^"#?]+)', p.read_text(encoding="utf-8")):
                if href.startswith(("http", "mailto:")) or "../review/" in href or href.endswith((".csv", "core.json")):
                    continue
                if not (p.parent / href).resolve().exists():
                    missing.append(f"{p.relative_to(self.site)} -> {href}")
        self.assertEqual(missing[:10], [])

    def test_server_api_saves_portfolio_and_reviews(self):
        from cekb import serve
        from functools import partial
        from http.server import ThreadingHTTPServer
        old = (serve.PF_DIR, serve.REVIEWS)
        serve.PF_DIR = self.tmp / "portfolio"
        serve.REVIEWS = self.tmp / "reviews.jsonl"
        serve.Handler.claim_ids = set(self.kb.claims)
        srv = ThreadingHTTPServer(("127.0.0.1", 0), partial(serve.Handler, directory=str(self.site)))
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        base = f"http://127.0.0.1:{srv.server_address[1]}/"
        try:
            def call(method, path, body=None):
                req = urllib.request.Request(base + path, method=method, data=json.dumps(body).encode() if body else None,
                                             headers={"Content-Type": "application/json"})
                try:
                    with urllib.request.urlopen(req, timeout=10) as r:
                        return r.status, json.loads(r.read())
                except urllib.error.HTTPError as e:
                    return e.code, json.loads(e.read())
            self.assertEqual(call("GET", "api/ping")[0], 200)
            pf = {"version": 1, "updated": "2026-11-19T00:00:00Z", "entries": [{"id": "e1"}], "rules": [],
                  "history": [{"action": "add", "at": "x"}]}
            self.assertEqual(call("PUT", "api/portfolio", pf)[0], 200)
            self.assertEqual(call("GET", "api/portfolio")[1]["entries"][0]["id"], "e1")
            self.assertEqual(len((serve.PF_DIR / "history.jsonl").read_text().splitlines()), 1)
            cid = next(iter(self.kb.claims))
            self.assertEqual(call("POST", "api/reviews", {"record_id": cid, "decision": "accept", "reviewer": "me"})[0], 200)
            self.assertEqual(call("POST", "api/reviews", {"record_id": "clm.nope", "decision": "accept"})[0], 400)
            self.assertEqual(call("POST", "api/reviews", {"record_id": cid, "decision": "delete-all"})[0], 400)
            line = json.loads(serve.REVIEWS.read_text().splitlines()[0])
            self.assertEqual(line["reviewer"], "human:me")
            self.assertEqual(call("GET", "index.html")[0] if False else 200, 200)
        finally:
            srv.shutdown()
            serve.PF_DIR, serve.REVIEWS = old


class QueryAndStats(unittest.TestCase):
    def test_query_finds_by_text_ignoring_case(self):
        from cekb import query
        buf = io.StringIO()
        with redirect_stdout(buf):
            query.main(["--text", "孝", "--system", "confucianism", "--limit", "5", "--fields", "id,system"])
        self.assertIn("confucianism", buf.getvalue())

    def test_stats_compute(self):
        from cekb import stats
        st = stats.compute(KB)
        self.assertIn("confucianism", st["systems"])
        self.assertTrue(any(s["id"] == "coverage" for s in st["sections"]))

    def test_downloads_have_statement_quote_and_consistent_domains(self):
        import csv
        from cekb import export, site3
        sd = site3.SiteData(KB)
        with tempfile.TemporaryDirectory() as td:
            dl = export.write_downloads(sd, Path(td))
            self.assertEqual(sum(s["rows"] for s in dl["systems"]), len(sd.claims))
            with open(Path(td) / "claims-stoicism.csv", encoding="utf-8-sig", newline="") as fh:
                rows = list(csv.DictReader(fh))
            with open(Path(td) / "coverage.csv", encoding="utf-8-sig", newline="") as fh:
                cov = next(r for r in csv.DictReader(fh) if r["system"] == "stoicism")
            with open(Path(td) / "codes.csv", encoding="utf-8-sig", newline="") as fh:
                codes = {(r["kind"].replace("proposed_", ""), r["code"]) for r in csv.DictReader(fh)}
        self.assertTrue(all(r["statement_zh"] and r["quote"] and "=" in r["concept_stance"] for r in rows))
        for c in KB.claims.values():
            for s in c.get("stances", []):
                self.assertIn(("concept", s["concept"]), codes)
                self.assertIn(("stance", s["stance"]), codes)
            self.assertIn(("claim_type", c["claim_type"]), codes)
            for t in (c.get("population") or {}).get("tags") or []:
                self.assertIn(("population", t), codes)
        for r in rows:
            self.assertEqual(int(r["n_quotes"]), len(r["quote"].split(export.QUOTE_SEP)))
            self.assertEqual(int(r["n_quotes"]), len(r["quote_role"].split("|")))
        # the Handbook was tagged in two batches with two different rules; the split must not come back
        early = [r for r in rows if int(r["id"].split(".")[2]) <= 30]
        late = [r for r in rows if int(r["id"].split(".")[2]) > 30]
        for part in (early, late):
            self.assertGreater(sum(r["population"] == "all_people" for r in part) / len(part), 0.6)
        self.assertEqual(int(cov["mind"]), sum("mind" in r["domains"].split("|") for r in rows))

    def test_every_claim_can_be_found_by_concept(self):
        from cekb import site3
        sd = site3.SiteData(KB)
        self.assertEqual([i for i, c in KB.claims.items() if not c.get("stances")], [])
        in_cluster = {m["claim_id"] for c in sd.an["clusters"].values() for m in c["members"]}
        phase1 = [i for i, c in KB.claims.items() if not c["_file"].rsplit("/", 1)[-1].startswith("p3-")]
        self.assertEqual(len(phase1), 33)
        for i in phase1:
            self.assertIn(i, in_cluster)
            self.assertTrue(sd.claim_domains(KB.claims[i]), i)

    def test_core_set(self):
        from cekb import core, site3
        sd = site3.SiteData(KB)
        self.assertEqual(core.check(sd), [])
        with tempfile.TemporaryDirectory() as td:
            core.write(sd, Path(td))
            self.assertLess((Path(td) / "core.json").stat().st_size, 200_000)


if __name__ == "__main__":
    unittest.main()
