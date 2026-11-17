"""Relation model v2 (docs/relation-taxonomy.md): label derivation, rules, migration, topics."""

from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

import jsonschema

from cekb import relations as R
from cekb import schema, verify
from cekb.kb import load

FIX = Path(__file__).parent / "fixtures" / "relations_v1.json"


def dims(comp="same_question", ov="none", cp="compatible", cm="not_supported", js="different"):
    gated = comp in ("same_question", "related_question")
    v = {"comparability": comp, "normative_overlap": ov if gated else "not_applicable",
         "compatibility": cp if gated else "not_applicable", "complementarity": cm if gated else "not_applicable",
         "justification_relation": js if gated else "not_applicable"}
    return {k: {"value": x, "basis_zh": "test"} for k, x in v.items()}


def rel_with(d, label=None, status="settled", candidates=(), shared=(), differences=(), interp=False):
    cur = {"shared_question_zh": "Q" if d["comparability"]["value"] in ("same_question", "related_question") else None,
           "dimensions": d, "dependence": {"interpretation_dependent": interp, "context_dependent": False},
           "summary": {"label": label if label is not None or status == "contested" else R.derive_label(d),
                       "status": status, "candidates": list(candidates)},
           "reading": {"side_questions": {"a_zh": "a", "b_zh": "b"}, "shared_content": list(shared),
                       "surface_similarities": [], "differences": list(differences),
                       "interpretive_variation": [], "cannot_claim": []},
           "rationale_zh": "r", "evidence": [], "confidence": "low", "assessed_by": "agent:test", "date": "2026-11-17"}
    return {"id": "rel.t", "a": "x", "b": "y", "question_zh": "q", "schema_version": 2, "status": "assessed",
            "current": cur, "independent_check": None, "history": []}


def errors(rel):
    return [m for lvl, m in R.check_v2(rel) if lvl == "error"]


class TestDeriveLabel(unittest.TestCase):
    def test_table(self):
        cases = [
            (None, "not_assessed"),
            (dims("undetermined"), "insufficient_evidence"),
            (dims("unrelated"), "not_comparable"),
            (dims("thematic_only"), "thematic_only"),
            (dims(cp="contradiction"), "contradiction"),
            (dims(ov="partial", cp="tension"), "tension"),
            (dims(ov="same"), "equivalent"),
            (dims(ov="partial"), "partial_overlap"),
            (dims(comp="related_question", ov="none", cm="supported"), "complementary"),
        ]
        for d, want in cases:
            self.assertEqual(R.derive_label(d), want, want)

    def test_no_conflict_is_not_complementary(self):
        """The core phase-2 correction: compatible + nothing shared + no positive evidence -> insufficient."""
        self.assertEqual(R.derive_label(dims(ov="none", cp="compatible", cm="not_supported")), "insufficient_evidence")
        self.assertEqual(R.derive_label(dims(ov="none", cp="compatible", cm="undetermined")), "insufficient_evidence")
        self.assertEqual(R.derive_label(dims(ov="undetermined", cp="undetermined")), "insufficient_evidence")

    def test_three_kinds_of_undetermined_are_distinct(self):
        labels = {R.derive_label(None), R.derive_label(dims("undetermined")), R.derive_label(dims("unrelated")),
                  R.derive_label(dims("thematic_only"))}
        self.assertEqual(labels, {"not_assessed", "insufficient_evidence", "not_comparable", "thematic_only"})


class TestRules(unittest.TestCase):
    def test_stored_label_must_match_derivation(self):
        r = rel_with(dims(ov="partial"), label="complementary",
                     shared=[{"statement_zh": "s", "evidence": [{"quote": "x", "side": "a"}, {"quote": "y", "side": "b"}]}])
        self.assertTrue(any("!= derived" in e for e in errors(r)))

    def test_complementary_needs_compatibility_and_evidenced_differences(self):
        d = dims(comp="related_question", ov="none", cp="undetermined", cm="supported")
        errs = errors(rel_with(d, label="insufficient_evidence"))
        self.assertTrue(any("requires compatibility" in e for e in errs))
        self.assertTrue(any("evidenced differences" in e for e in errs))

    def test_overlap_needs_shared_content_from_both_sides(self):
        self.assertTrue(any("requires stated shared_content" in e for e in errors(rel_with(dims(ov="partial")))))
        one_side = [{"statement_zh": "s", "evidence": [{"quote": "x", "side": "a"}]}]
        self.assertTrue(any("both sides" in e for e in errors(rel_with(dims(ov="partial"), shared=one_side))))

    def test_dimensions_gated_by_comparability(self):
        d = dims("thematic_only")
        d["compatibility"]["value"] = "compatible"
        self.assertTrue(any("must be not_applicable" in e for e in errors(rel_with(d, label="thematic_only"))))

    def test_contested_keeps_candidates_and_no_label(self):
        d = dims("thematic_only")
        d["comparability"].update(status="contested", alternatives=[{"value": "related_question", "basis_zh": "b", "source": "s"}])
        ok = rel_with(d, label=None, status="contested", candidates=[
            {"label": "thematic_only", "basis_zh": "b", "source": "s"},
            {"label": "complementary", "basis_zh": "b", "source": "s",
             "dimensions": {"comparability": "related_question", "normative_overlap": "none", "compatibility": "compatible",
                            "complementarity": "supported", "justification_relation": "different"}}])
        self.assertEqual(errors(ok), [])
        self.assertIsNone(R.label(ok))
        self.assertEqual(R.legacy_type(ok), "undetermined")             # never shown as a confident v1 type
        bad = copy.deepcopy(ok)
        bad["current"]["summary"]["candidates"] = bad["current"]["summary"]["candidates"][1:]
        self.assertTrue(errors(bad))
        wrong = copy.deepcopy(ok)
        wrong["current"]["summary"]["candidates"][1]["label"] = "equivalent"   # does not follow from its dims
        self.assertTrue(any("does not follow" in e for e in errors(wrong)))

    def test_candidate_without_dimensions_must_match_derivation(self):
        r = rel_with(dims("thematic_only"), status="provisional",
                     candidates=[{"label": "complementary", "basis_zh": "b", "source": "s"}])
        self.assertTrue(any("gives no dimension values" in e for e in errors(r)))

    def test_contested_needs_distinct_live_labels_and_historical_does_not_count(self):
        d = dims("thematic_only")
        d["comparability"].update(status="contested", alternatives=[{"value": "related_question", "basis_zh": "b", "source": "s"}])
        hist = {"label": "complementary", "basis_zh": "old", "source": "v1", "historical": True,
                "dimensions": {"comparability": "related_question", "normative_overlap": "none", "compatibility": "compatible",
                               "complementarity": "supported", "justification_relation": "different"}}
        r = rel_with(d, label=None, status="contested", candidates=[
            {"label": "thematic_only", "basis_zh": "b", "source": "s"}, hist])
        self.assertTrue(any("distinct live" in e for e in errors(r)))
        self.assertEqual(R.candidate_labels(r), ["thematic_only"])

    def test_contested_candidate_must_use_a_listed_alternative(self):
        d = dims("thematic_only")
        d["comparability"].update(status="contested", alternatives=[{"value": "undetermined", "basis_zh": "b", "source": "s"}])
        r = rel_with(d, label=None, status="contested", candidates=[
            {"label": "thematic_only", "basis_zh": "b", "source": "s"},
            {"label": "complementary", "basis_zh": "b", "source": "s",
             "dimensions": {"comparability": "related_question", "normative_overlap": "none", "compatibility": "compatible",
                            "complementarity": "supported", "justification_relation": "different"}}])
        self.assertTrue(any("listed alternatives" in e for e in errors(r)))

    def test_migration_flag_cannot_be_used_to_skip_checks(self):
        r = rel_with(dims(ov="partial"))
        r["current"]["migrated_from_v1"] = True
        self.assertTrue(any("not an untouched mechanical migration" in e for e in errors(r)))
        self.assertTrue(any("requires stated shared_content" in e for e in errors(r)))

    def test_complementarity_needs_differences_from_both_sides(self):
        one = [{"aspect": "form", "a_zh": "x", "b_zh": "y", "evidence": [{"quote": "q", "side": "a"}]}]
        r = rel_with(dims(comp="related_question", ov="none", cm="supported"), differences=one)
        self.assertTrue(any("quoting both sides" in e for e in errors(r)))

    def test_interpretation_dependence_must_be_explained(self):
        self.assertTrue(any("interpretive_variation" in e for e in errors(rel_with(dims("thematic_only"), interp=True))))

    def test_not_assessed_has_no_assessment(self):
        r = {"id": "rel.t", "a": "x", "b": "y", "question_zh": "q", "schema_version": 2, "status": "not_assessed",
             "current": None, "independent_check": None, "history": []}
        self.assertEqual(errors(r), [])
        self.assertEqual(R.label(r), "not_assessed")
        self.assertEqual(verify.relation_display_type(r), "undetermined")


class TestMigration(unittest.TestCase):
    def setUp(self):
        self.v1 = json.loads(FIX.read_text(encoding="utf-8"))

    def test_history_keeps_v1_verbatim_and_is_idempotent(self):
        from cekb.migrate import migrate_file
        v2 = migrate_file(self.v1, "2026-11-17")
        for old, new in zip(self.v1["relations"], v2["relations"]):
            self.assertEqual(new["history"][0]["assessment"], old["assessment"])
            self.assertEqual(new["independent_check"], old["independent_check"])
            jsonschema.validate(new, schema.RELATION_V2)
            self.assertTrue(new["current"]["migrated_from_v1"])
            self.assertEqual(new["current"]["summary"]["status"], "provisional")
        again = migrate_file(v2, "2030-01-01")
        self.assertEqual(again["relations"], v2["relations"])

    def test_v1_types_map_onto_labels(self):
        from cekb.migrate import migrate_file
        v2 = migrate_file(self.v1, "2026-11-17")
        for old, new in zip(self.v1["relations"], v2["relations"]):
            want = {"undetermined": "insufficient_evidence"}.get(old["assessment"]["type"], old["assessment"]["type"])
            self.assertEqual(new["current"]["summary"]["label"], want)
            self.assertEqual(verify.relation_display_type(new), old["assessment"]["type"])


class TestCurrentData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kb = load()

    def test_all_relations_v2_and_clean(self):
        for r in self.kb.relations.values():
            self.assertEqual(r.get("schema_version"), 2, r["id"])
            jsonschema.validate({k: v for k, v in r.items() if not k.startswith("_")}, schema.RELATION_V2)
            errs = [i for i in verify.check_relation(self.kb, r) if i["level"] == "error"]
            self.assertEqual(errs, [], r["id"])
            self.assertTrue(r["history"], f"{r['id']}: phase-1 assessment must be kept in history")

    def test_phase2_reassessment_outcomes(self):
        """Pins the re-assessment so a silent change to data or derivation is caught."""
        got = {rid: (R.label(r) or "contested:" + "/".join(sorted(R.candidate_labels(r))))
               for rid, r in self.kb.relations.items()}
        self.assertEqual(got["rel.zhi-inward"], "contested:insufficient_evidence/thematic_only")
        self.assertEqual(got["rel.inner-over-outward"], "thematic_only")
        self.assertEqual(got["rel.righteousness-over-life"], "thematic_only")
        self.assertEqual(got["rel.golden-rule"], "contested:complementary/insufficient_evidence/partial_overlap")
        self.assertEqual(got["rel.injury-kindness"], "tension")
        self.assertNotIn("complementary", [R.label(r) for r in self.kb.relations.values()],
                         "no relation currently has positive evidence of complementarity")

    def test_side_attribution_checked_for_interpretation_evidence(self):
        r = copy.deepcopy(self.kb.relations["rel.no-blind-obedience"])
        # an interpretation of Analects 2.5 claimed as evidence from side b (Mencius 4A26) must be rejected
        r["current"]["evidence"].append({"interpretation_id": "int.an0205.zhuxi.wuwei", "quote": "無違", "side": "b"})
        msgs = [i["message"] for i in verify.check_relation(self.kb, r) if i["level"] == "error"]
        self.assertTrue(any("does not come from that claim's passage" in m for m in msgs), msgs)

    def test_topics_are_grounded(self):
        self.assertTrue(self.kb.topics)
        for t in self.kb.topics.values():
            self.assertEqual(verify.check_topic(self.kb, t), [], t["id"])
        bad = copy.deepcopy(next(iter(self.kb.topics.values())))
        bad["members"][0]["quote"] = "不在任何引文裡的句子"
        self.assertTrue(verify.check_topic(self.kb, bad))


if __name__ == "__main__":
    unittest.main()
