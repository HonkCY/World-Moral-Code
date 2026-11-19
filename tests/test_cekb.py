"""Tests for the CEKB vertical slice.  Run: python -m unittest discover -s tests -v"""

from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from cekb import cn, corpus, extract, verify
from cekb.kb import load
from cekb.util import SEGMENTS, contains_verbatim, load_json
from cekb.validate import collect_errors


def _claim(**over):
    sup = {"status": "explicit", "layer": "primary_text",
           "evidence": [{"segment_id": "analects.02.07", "role": "original", "quote": "不敬，何以別乎"}]}
    c = {
        "id": "clm.test", "segment_ids": ["analects.02.07"], "tradition": "confucianism",
        "claim_type": "virtue_or_character",
        "reading": {"basis": "primary_text", "interpretation_ids": [], "community": None},
        "principle": {"statement_zh": "孝須有敬", "support": copy.deepcopy(sup)},
        "justifications": [], "claimed_consequences": [],
        "scope": {"addressees_zh": None, "conditions_zh": None,
                  "support": {"status": "undetermined", "layer": "curator", "evidence": []}},
        "exceptions": [], "assumptions": [], "interpretation_status": "direct_textual_claim",
        "provenance": {"extraction": None, "curation": {"by": "agent:test", "date": "2026-11-17", "notes_zh": ""}},
    }
    c.update(over)
    return c


class TestText(unittest.TestCase):
    def test_verbatim_is_strict(self):
        self.assertTrue(contains_verbatim("子曰：「今之孝者，是謂能養。」", "今之孝者"))
        self.assertTrue(contains_verbatim("a  b\nc", "a b c"))          # whitespace only
        self.assertFalse(contains_verbatim("不敬，何以別乎", "不敬何以別乎"))  # punctuation matters
        self.assertFalse(contains_verbatim("無以别", "無以別"))          # variant graphs are NOT folded
        self.assertFalse(contains_verbatim("anything", "  "))


class TestCorpus(unittest.TestCase):
    def test_segments_reproducible_from_snapshots(self):
        """Phase-1 segments rebuilt from the committed snapshots (into a temp dir — never into data/)
        are identical to the records in the segment files."""
        import tempfile
        with tempfile.TemporaryDirectory() as td:
            built = corpus.build_segments(load_json(corpus.SPEC), out_dir=Path(td))
            for work, segs in built.items():
                current = {s["id"]: s for s in load_json(SEGMENTS / f"{work}.json")["segments"]}
                for s in segs:
                    self.assertEqual(current.get(s["id"]), json.loads(json.dumps(s)), s["id"])

    def test_commentary_kept_out_of_primary_text(self):
        segs = corpus.load_segments()
        orig = next(t for t in segs["analects.02.07"]["texts"] if t["role"] == "original")
        self.assertNotIn("犬馬待人而食", orig["text"])                # Zhu Xi's words
        self.assertIn("犬馬待人而食", "".join(orig["embedded_commentary"]["blocks"]))

    def test_every_segment_has_original_and_manifest_source(self):
        """Phase-1 segments: original text + a manifest source. Phase-3 segments: every text has a
        source record (data/corpus/sources); translation-only works are allowed (flagged by corpus-check)."""
        from cekb.corpus3 import load_sources
        from cekb.kb import load_phase12
        kb = load_phase12()
        ids = {s["id"] for s in kb.manifest["sources"]}
        for s in kb.segments.values():
            self.assertTrue(any(t["role"] == "original" and t["text"] for t in s["texts"]), s["id"])
            for t in s["texts"]:
                self.assertIn(t["source_id"], ids)
        known = set(load_sources())
        for s in load().segments.values():
            for t in s["texts"]:
                self.assertIn(t["source_id"], known, s["id"])


class TestRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = load()

    def errs(self, claim):
        return [i for i in verify.check_claim(self.kb, claim) if i["level"] == "error"]

    def test_good_claim_passes(self):
        self.assertEqual(self.errs(_claim()), [])

    def test_fabricated_quote_fails(self):
        c = _claim()
        c["principle"]["support"]["evidence"][0]["quote"] = "孝者，德之本也"
        self.assertTrue(any("not verbatim" in e["message"] for e in self.errs(c)))

    def test_explicit_reserved_for_primary_text(self):
        c = _claim()
        c["principle"]["support"]["layer"] = "model_inference"
        self.assertTrue(self.errs(c))

    def test_commentary_layer_needs_interpretation_record(self):
        c = _claim()
        c["principle"]["support"] = {"status": "interpretive", "layer": "tradition_commentary",
                                     "evidence": [{"segment_id": "analects.02.07", "quote": "不敬"}]}
        self.assertTrue(any("interpretation record" in e["message"] for e in self.errs(c)))

    def test_one_claim_cannot_mix_communities(self):
        c = _claim(reading={"basis": "interpretation",
                            "interpretation_ids": ["int.an0207.zhuxi", "int.an0207.baoxian"],
                            "community": "ic-zhuxi-jizhu"})
        self.assertTrue(any("mixes interpretive communities" in e["message"] for e in self.errs(c)))

    def test_transmission_cannot_stand_in_for_community(self):
        """e.g. 漢譯阿含 (a textual transmission) is not 漢傳大乘 (a branch/community)."""
        kb = copy.copy(self.kb)
        kb.registry = dict(self.kb.registry)
        kb.registry["tx-chinese-agamas"] = {"id": "tx-chinese-agamas", "kind": "textual_transmission"}
        kb.registry["east-asian-mahayana"] = {"id": "east-asian-mahayana", "kind": "branch"}
        for bad in ("tx-chinese-agamas", "east-asian-mahayana", "confucianism"):
            c = _claim(reading={"basis": "primary_text", "interpretation_ids": [], "community": bad})
            errs = [i for i in verify.check_claim(kb, c) if i["level"] == "error"]
            self.assertTrue(any("interpretive_community" in e["message"] for e in errs), bad)

    def test_primary_layer_needs_original_language(self):
        """A verbatim translation quote must not pass as primary-text evidence (WEB 5:44 has extra phrases)."""
        c = _claim(segment_ids=["matthew.05.43-48"], tradition="christianity")
        c["principle"]["support"]["evidence"] = [
            {"segment_id": "matthew.05.43-48", "role": "translation", "quote": "bless those who curse you"}]
        self.assertTrue(any("cites only a translation" in e["message"] for e in self.errs(c)))
        c["principle"]["support"]["layer"] = "translation"
        c["principle"]["support"]["status"] = "interpretive"
        self.assertEqual(self.errs(c), [])

    def test_blind_check_disagreement_is_flagged(self):
        v1 = json.loads((Path(__file__).parent / "fixtures" / "relations_v1.json").read_text(encoding="utf-8"))
        rel = copy.deepcopy(v1["relations"][0])               # phase-1 (v1) records keep working
        rel["independent_check"] = {"verdict_type": "tension"}
        rel["assessment"]["type"] = "partial_overlap"
        issues = verify.check_relation(self.kb, rel)
        self.assertTrue(any(i["level"] == "warning" and "independent check" in i["message"] for i in issues))

    def test_unassessed_relation_is_undetermined(self):
        rel = {"id": "rel.t", "a": "x", "b": "y", "question_zh": "", "assessment": None, "independent_check": None}
        self.assertEqual(verify.relation_display_type(rel), "undetermined")

    def test_typed_relation_requires_evidence(self):
        cid = next(iter(self.kb.claims), None)
        if cid is None:
            self.skipTest("no claims yet")
        rel = {"id": "rel.t", "a": cid, "b": cid, "question_zh": "", "independent_check": None,
               "assessment": {"type": "partial_overlap", "rationale_zh": "x", "evidence": [],
                              "interpretation_dependent": False, "context_dependent": False,
                              "confidence": "low", "assessed_by": "agent:test", "date": "2026-11-17"}}
        issues = verify.check_relation(self.kb, rel)
        self.assertTrue(any("without evidence" in i["message"] for i in issues))


class TestConditionalNorm(unittest.TestCase):
    def test_virtue_not_forced_into_cn(self):
        d = cn.derive(_claim())
        self.assertFalse(d["applicable"])
        self.assertIn("德性", d["reason_zh"])

    def test_obligation_with_exception_derives_rules(self):
        c = _claim(claim_type="action_prohibition")
        c["exceptions"] = [{"statement_zh": "嫂溺", "support": c["principle"]["support"]}]
        d = cn.derive(c)
        self.assertTrue(d["applicable"])
        self.assertEqual(d["rules"][1]["overrides"], "r1")


class TestExtractionPrompts(unittest.TestCase):
    def test_prompt_is_deterministic_and_has_no_curator_summaries(self):
        kb = load()
        seg = kb.segments["analects.02.07"]
        p1, refs = extract.render_prompt(kb, seg)
        p2, _ = extract.render_prompt(kb, seg)
        self.assertEqual(p1, p2)
        for it in kb.interpretations.values():
            self.assertNotIn(it["summary_zh"], p1)
        self.assertIn("analects.02.07/original", refs)


class TestReviewSite(unittest.TestCase):
    def test_render_shows_layers_status_and_review_state(self):
        import tempfile
        from cekb import render
        out = Path(tempfile.mkdtemp(prefix="cekb-review-"))   # never write the committed review/ from tests
        render.build(out)
        REVIEW_OUT = out
        page = (REVIEW_OUT / "p-analects.02.07.html").read_text(encoding="utf-8")
        self.assertIn("子游問孝", page)                      # primary text shown
        self.assertIn("尚無人工審閱", page)                  # AI review never passed off as human
        self.assertIn("衍生的 Conditional Norm 檢視（非原文）", page)
        comp = (REVIEW_OUT / "comparisons.html").read_text(encoding="utf-8")
        for label in ("部分重疊", "張力", "互補", "無法判定"):
            self.assertIn(label, comp)


class TestDocsRendering(unittest.TestCase):
    def test_markdown_renderer_handles_doc_constructs(self):
        from cekb import mdlite
        html = mdlite.render("# T\n\n| a | b |\n|---|---|\n| <x> | **y** |\n\n1. one\n   - sub\n2. two\n")
        self.assertIn("<h1", html)
        self.assertIn("<td>&lt;x&gt;</td>", html)          # escaped
        self.assertIn("<strong>y</strong>", html)
        self.assertEqual(html.count("<li>"), html.count("</li>"))
        self.assertIn("<ol><li>one<ul><li>sub</li></ul></li><li>two</li></ol>", html)


class TestWholeKnowledgeBase(unittest.TestCase):
    def test_validate_has_no_errors(self):
        errs = collect_errors(load())
        self.assertEqual(errs, [], "\n".join(errs))

    def test_every_claim_quote_mechanically_verified(self):
        kb = load()
        for c in kb.claims.values():
            for i in verify.check_claim(kb, c):
                self.assertNotEqual(i["level"], "error", f"{c['id']}: {i}")


if __name__ == "__main__":
    unittest.main()
