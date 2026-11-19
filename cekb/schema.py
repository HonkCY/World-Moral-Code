"""JSON Schemas for every record type (validated with `jsonschema`).

Design notes
------------
* The claim record keeps the eight fields of the original concept (2026-11-08):
  principle, justifications, claimed_consequences, scope, exceptions,
  assumptions, provenance, interpretation_status.
* Every element carries a `support` object: WHICH LAYER it comes from and
  HOW WELL that layer supports it. This is how primary text, tradition
  commentary, scholarship, model inference and curator analysis are kept apart.
* Absent justifications / consequences / assumptions are empty lists — the
  model or curator must not invent them.
* A Conditional Norm view is derived (cekb.cn) and never stored as source of truth.
"""

LAYERS = ["primary_text", "tradition_commentary", "scholarly", "translation",
          "model_inference", "curator"]
SUPPORT_STATUS = ["explicit", "interpretive", "contested", "unsupported", "undetermined"]
CLAIM_TYPES = ["action_obligation", "action_prohibition", "virtue_or_character",
               "ideal_or_exhortation", "voluntary_commitment", "constitutive_rule",
               "value_ranking", "recommendation", "permission", "other"]
INTERPRETATION_STATUS = ["direct_textual_claim", "reasonable_interpretation",
                         "contested", "undeterminable"]
RELATION_TYPES = ["equivalent", "partial_overlap", "complementary", "tension",
                  "contradiction", "undetermined"]
ENTITY_KINDS = ["tradition", "branch", "school", "textual_transmission",
                "interpretive_community", "interpreter"]

EVIDENCE = {
    "type": "object",
    "additionalProperties": False,
    "required": ["quote"],
    "properties": {
        "segment_id": {"type": "string"},
        "interpretation_id": {"type": "string"},
        "role": {"enum": ["original", "translation", "commentary"]},
        "quote": {"type": "string", "minLength": 1},
    },
}

SUPPORT = {
    "type": "object",
    "additionalProperties": False,
    "required": ["status", "layer", "evidence"],
    "properties": {
        "status": {"enum": SUPPORT_STATUS},
        "layer": {"enum": LAYERS},
        "evidence": {"type": "array", "items": EVIDENCE},
        "note_zh": {"type": "string"},
    },
}


def _element(extra_props: dict | None = None, required_extra: list | None = None) -> dict:
    props = {"statement_zh": {"type": "string", "minLength": 1}, "support": SUPPORT}
    props.update(extra_props or {})
    return {"type": "object", "additionalProperties": False,
            "required": ["statement_zh", "support"] + (required_extra or []), "properties": props}


def _vocab(key: str, fallback: list[str]) -> list[str]:
    """Controlled vocabularies live in data/ontology/vocab.json (built by
    curation/phase3/build_ontology.py); the phase-1 values are always included."""
    import json as _json
    from pathlib import Path as _Path
    p = _Path(__file__).resolve().parent.parent / "data" / "ontology" / "vocab.json"
    vals = list(fallback)
    if p.exists():
        for item in _json.loads(p.read_text(encoding="utf-8")).get(key, []):
            if item["id"] not in vals:
                vals.append(item["id"])
    return vals


JUSTIFICATION_KINDS = _vocab("justification_kinds", [
    "analogy", "thought_experiment", "conceptual_definition", "reciprocity",
    "appeal_to_authority", "divine_command", "imitation_of_god",
    "appeal_to_consequence", "appeal_to_human_nature", "rhetorical_question",
    "exemplar", "other"])
OUTCOME_TYPES = _vocab("outcome_types", ["character", "relational", "social_political", "supernatural_reward",
                                         "supernatural_status", "moral_evaluation", "other"])
STANCES = _vocab("stances", [])
POPULATIONS = _vocab("populations", [])
STRENGTH_LEVELS = _vocab("strength_levels", [])
SPEECH_MODES = ["direct_teaching", "dialogue_answer", "rule_formulation", "verse_maxim",
                "narrative_example", "narrative_character_speech", "commentary", "catechism_answer",
                "argument", "recommendation_statement", "prayer_hymn", "other"]
ASSUMPTION_KINDS = ["anthropological", "theological", "metaphysical", "social_order", "other"]

CLAIM = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "segment_ids", "tradition", "claim_type", "reading", "principle",
                 "justifications", "claimed_consequences", "scope", "exceptions",
                 "assumptions", "interpretation_status", "provenance"],
    "properties": {
        "id": {"type": "string", "pattern": r"^clm\.[A-Za-z0-9._-]+$"},
        "segment_ids": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "tradition": {"type": "string"},
        "claim_type": {"enum": CLAIM_TYPES},
        "title_zh": {"type": "string"},
        "reading": {
            "type": "object", "additionalProperties": False,
            "required": ["basis", "interpretation_ids", "community"],
            "properties": {
                "basis": {"enum": ["primary_text", "interpretation", "commentary_work"]},
                "interpretation_ids": {"type": "array", "items": {"type": "string"}},
                "community": {"type": ["string", "null"]},
                "label_zh": {"type": "string"},
            },
        },
        "principle": _element(),
        "justifications": {"type": "array", "items": _element({"kind": {"enum": JUSTIFICATION_KINDS}}, ["kind"])},
        "claimed_consequences": {"type": "array", "items": _element({
            "outcome_type": {"enum": OUTCOME_TYPES},
            "direction": {"enum": ["if_followed", "if_violated", "unspecified"]}}, ["outcome_type", "direction"])},
        "scope": {
            "type": "object", "additionalProperties": False,
            "required": ["addressees_zh", "conditions_zh", "support"],
            "properties": {
                "addressees_zh": {"type": ["string", "null"]},
                "conditions_zh": {"type": ["string", "null"]},
                "support": SUPPORT,
            },
        },
        "exceptions": {"type": "array", "items": _element()},
        "assumptions": {"type": "array", "items": _element({"kind": {"enum": ASSUMPTION_KINDS}}, ["kind"])},
        "interpretation_status": {"enum": INTERPRETATION_STATUS},
        "alternatives": {"type": "array", "items": {"type": "string"}},
        "known_issues_zh": {"type": "array", "items": {"type": "string"}},
        # ---- phase 3 (optional for phase-1 records, required by check3 for new ones)
        "system": {"type": "string"},
        "stances": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["concept", "stance"],
            "properties": {"concept": {"type": "string", "pattern": r"^([a-z_]+\.[a-z0-9_]+|proposed:.+)$"},
                           "stance": {"enum": STANCES or ["require"]},
                           "note_zh": {"type": "string"}}}},
        "population": {"type": "object", "additionalProperties": False, "required": ["tags"],
                       "properties": {"tags": {"type": "array", "items": {"enum": POPULATIONS or ["all_people"]}},
                                      "zh": {"type": ["string", "null"]}}},
        "strength": {"type": "object", "additionalProperties": False, "required": ["level"],
                     "properties": {"level": {"enum": STRENGTH_LEVELS or ["unspecified"]},
                                    "native_label": {"type": ["string", "null"]},
                                    "note_zh": {"type": ["string", "null"]}}},
        "authority": {"type": "object", "additionalProperties": False,
                      "properties": {"evidence_certainty": {"enum": ["high", "moderate", "low", "very_low",
                                                                     "not_graded", None]},
                                     "recommendation_strength": {"type": ["string", "null"]},
                                     "note_zh": {"type": ["string", "null"]}}},
        "speech_act": {"type": "object", "additionalProperties": False, "required": ["mode"],
                       "properties": {"speaker_zh": {"type": ["string", "null"]},
                                      "mode": {"enum": SPEECH_MODES}}},
        "concept_proposals": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["label_zh", "domain", "why_zh"],
            "properties": {"label_zh": {"type": "string"}, "label_en": {"type": "string"},
                           "domain": {"type": "string"}, "definition_zh": {"type": "string"},
                           "why_zh": {"type": "string"}}}},
        "repeats": {"type": "array", "items": {"type": "string"}},
        "provenance": {
            "type": "object", "additionalProperties": False,
            "required": ["extraction", "curation"],
            "properties": {
                "extraction": {
                    "type": ["object", "null"], "additionalProperties": False,
                    "properties": {
                        "run_id": {"type": "string"},
                        "unit_id": {"type": "string"},
                        "candidate_ids": {"type": "array", "items": {"type": "string"}},
                        "relation_to_candidates": {"enum": ["accepted_as_is", "edited", "merged",
                                                            "split", "curator_added"]},
                    },
                    "required": ["run_id", "unit_id", "candidate_ids", "relation_to_candidates"],
                },
                "curation": {
                    "type": "object", "additionalProperties": False,
                    "required": ["by", "date", "notes_zh"],
                    "properties": {
                        "by": {"type": "string", "pattern": r"^(agent|human):"},
                        "date": {"type": "string"},
                        "notes_zh": {"type": "string"},
                    },
                },
                "verification": {   # phase 3: independent AI check of this claim (not a human review)
                    "type": "object", "additionalProperties": False,
                    "required": ["by", "date", "verdict"],
                    "properties": {
                        "by": {"type": "string", "pattern": r"^(agent|human):"},
                        "date": {"type": "string"},
                        "verdict": {"enum": ["ok", "revised", "flagged", "not_checked"]},
                        "issues": {"type": "integer"},
                        "note_zh": {"type": "string"},
                    },
                },
            },
        },
    },
}

CLAIM_V3 = {**CLAIM, "required": CLAIM["required"] + ["system", "stances", "population", "strength", "speech_act"],
            "properties": {**CLAIM["properties"],
                           "stances": {**CLAIM["properties"]["stances"], "minItems": 1}}}

SCREENING = {
    "type": "object", "additionalProperties": False,
    "required": ["segment_id", "normative", "kinds", "note_zh"],
    "properties": {
        "segment_id": {"type": "string"},
        "normative": {"enum": ["yes", "partial", "no"]},
        "kinds": {"type": "array", "minItems": 1, "items": {"enum": [
            "normative_teaching", "rule", "virtue_description", "exemplar_narrative", "narrative",
            "doctrine", "ritual_instruction", "praise_or_prayer", "dialogue", "argument", "title_or_list",
            "procedural", "consequence_story", "other"]}},
        "note_zh": {"type": "string"},
        "claims": {"type": "integer"},
    },
}

INTERPRETATION = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "segment_ids", "interpreter", "layer", "location", "quote",
                 "reading_label_zh", "summary_zh"],
    "properties": {
        "id": {"type": "string", "pattern": r"^int\.[A-Za-z0-9._-]+$"},
        "segment_ids": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "interpreter": {"type": "string"},
        "layer": {"enum": ["tradition_commentary", "scholarly", "translation"]},
        "location": {
            "type": "object",
            "required": ["kind"],
            "properties": {
                "kind": {"enum": ["segment_commentary", "segment_text", "snapshot", "url"]},
                "segment_id": {"type": "string"},
                "role": {"enum": ["original", "translation"]},
                "source_id": {"type": "string"},
                "url": {"type": "string", "pattern": r"^https?://"},
                "locator": {"type": "string"},
            },
        },
        "quote": {"type": "string", "minLength": 1},
        "reading_label_zh": {"type": "string"},
        "summary_zh": {"type": "string"},
    },
}

ASSESSMENT = {
    "type": "object",
    "additionalProperties": False,
    "required": ["type", "rationale_zh", "evidence", "interpretation_dependent",
                 "context_dependent", "confidence", "assessed_by", "date"],
    "properties": {
        "type": {"enum": RELATION_TYPES},
        "rationale_zh": {"type": "string", "minLength": 1},
        "evidence": {"type": "array", "items": EVIDENCE},
        "dimensions": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["dimension_zh", "verdict_zh"],
            "properties": {"dimension_zh": {"type": "string"}, "verdict_zh": {"type": "string"}}}},
        "interpretation_dependent": {"type": "boolean"},
        "context_dependent": {"type": "boolean"},
        "confidence": {"enum": ["low", "medium", "high"]},
        "assessed_by": {"type": "string", "pattern": r"^(agent|human):"},
        "date": {"type": "string"},
        "revision_note_zh": {"type": "string"},   # why an earlier judgement was changed
    },
}

RELATION = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "a", "b", "question_zh", "assessment", "independent_check"],
    "properties": {
        "id": {"type": "string", "pattern": r"^rel\.[A-Za-z0-9._-]+$"},
        "a": {"type": "string"},
        "b": {"type": "string"},
        "question_zh": {"type": "string"},
        "assessment": {"anyOf": [{"type": "null"}, ASSESSMENT]},
        "independent_check": {"type": ["object", "null"]},
    },
}

# ------------------------------------------------------------- relation v2
from .relations import (COMPARABILITY, OVERLAP, COMPATIBILITY, COMPLEMENTARITY, JUSTIFICATION,  # noqa: E402
                        LABELS, SUMMARY_STATUS, DIFF_ASPECTS)

SIDED_EVIDENCE = {**EVIDENCE, "properties": {**EVIDENCE["properties"], "side": {"enum": ["a", "b", None]}}}


def _dim(values):
    return {"type": "object", "additionalProperties": False, "required": ["value", "basis_zh"],
            "properties": {"value": {"enum": values}, "basis_zh": {"type": "string", "minLength": 1},
                           "status": {"enum": ["settled", "contested"]},
                           "alternatives": {"type": "array", "items": {
                               "type": "object", "additionalProperties": False, "required": ["value", "basis_zh", "source"],
                               "properties": {"value": {"enum": values}, "basis_zh": {"type": "string"},
                                              "source": {"type": "string"}}}},
                           "evidence": {"type": "array", "items": SIDED_EVIDENCE}}}


_TEXT_ITEM = {"type": "object", "additionalProperties": False, "required": ["statement_zh"],
              "properties": {"statement_zh": {"type": "string", "minLength": 1},
                             "why_zh": {"type": "string"},
                             "evidence": {"type": "array", "items": SIDED_EVIDENCE}}}

ASSESSMENT_V2 = {
    "type": "object", "additionalProperties": False,
    "required": ["shared_question_zh", "dimensions", "dependence", "summary", "reading", "rationale_zh",
                 "evidence", "confidence", "assessed_by", "date"],
    "properties": {
        "shared_question_zh": {"type": ["string", "null"]},
        "dimensions": {"type": "object", "additionalProperties": False,
                       "required": ["comparability", "normative_overlap", "compatibility", "complementarity",
                                    "justification_relation"],
                       "properties": {"comparability": _dim(COMPARABILITY), "normative_overlap": _dim(OVERLAP),
                                      "compatibility": _dim(COMPATIBILITY), "complementarity": _dim(COMPLEMENTARITY),
                                      "justification_relation": _dim(JUSTIFICATION)}},
        "dependence": {"type": "object", "additionalProperties": False,
                       "required": ["interpretation_dependent", "context_dependent"],
                       "properties": {"interpretation_dependent": {"type": "boolean"},
                                      "context_dependent": {"type": "boolean"},
                                      "notes_zh": {"type": ["string", "null"]}}},
        "summary": {"type": "object", "additionalProperties": False, "required": ["label", "status", "candidates"],
                    "properties": {
                        "label": {"enum": LABELS + [None]},
                        "status": {"enum": SUMMARY_STATUS},
                        "candidates": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False, "required": ["label", "basis_zh", "source"],
                            "properties": {"label": {"enum": LABELS}, "basis_zh": {"type": "string"},
                                           "source": {"type": "string"},
                                           "historical": {"type": "boolean"},
                                           "dimensions": {"type": "object", "additionalProperties": False,
                                                          "properties": {"comparability": {"enum": COMPARABILITY},
                                                                         "normative_overlap": {"enum": OVERLAP},
                                                                         "compatibility": {"enum": COMPATIBILITY},
                                                                         "complementarity": {"enum": COMPLEMENTARITY},
                                                                         "justification_relation": {"enum": JUSTIFICATION}}}}}}}},
        "reading": {"type": "object", "additionalProperties": False,
                    "required": ["shared_content", "surface_similarities", "differences", "interpretive_variation",
                                 "cannot_claim"],
                    "properties": {
                        "side_questions": {"type": "object", "additionalProperties": False, "required": ["a_zh", "b_zh"],
                                           "properties": {"a_zh": {"type": "string"}, "b_zh": {"type": "string"}}},
                        "shared_content": {"type": "array", "items": _TEXT_ITEM},
                        "surface_similarities": {"type": "array", "items": _TEXT_ITEM},
                        "differences": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False, "required": ["aspect", "a_zh", "b_zh"],
                            "properties": {"aspect": {"enum": DIFF_ASPECTS}, "a_zh": {"type": "string"},
                                           "b_zh": {"type": "string"}, "note_zh": {"type": "string"},
                                           "evidence": {"type": "array", "items": SIDED_EVIDENCE}}}},
                        "interpretive_variation": {"type": "array", "items": {
                            "type": "object", "additionalProperties": False, "required": ["side", "reading_zh", "effect_zh"],
                            "properties": {"side": {"enum": ["a", "b", None]}, "reading_zh": {"type": "string"},
                                           "claim_id": {"type": "string"}, "effect_zh": {"type": "string"}}}},
                        "cannot_claim": {"type": "array", "items": _TEXT_ITEM}}},
        "rationale_zh": {"type": "string", "minLength": 1},
        "evidence": {"type": "array", "items": SIDED_EVIDENCE},
        "confidence": {"enum": ["low", "medium", "high"]},
        "assessed_by": {"type": "string", "pattern": r"^(agent|human):"},
        "date": {"type": "string"},
        "migrated_from_v1": {"type": "boolean"},
    },
}

RELATION_V2 = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "a", "b", "question_zh", "schema_version", "status", "current", "independent_check", "history"],
    "properties": {
        "id": {"type": "string", "pattern": r"^rel\.[A-Za-z0-9._-]+$"},
        "a": {"type": "string"}, "b": {"type": "string"},
        "question_zh": {"type": "string"},
        "schema_version": {"const": 2},
        "status": {"enum": ["assessed", "not_assessed"]},
        "current": {"anyOf": [{"type": "null"}, ASSESSMENT_V2]},
        "independent_check": {"type": ["object", "null"]},
        "independent_checks_v2": {"type": "array", "items": {"type": "object"}},
        "history": {"type": "array", "items": {
            "type": "object", "required": ["version", "superseded_on", "reason_zh", "assessment"],
            "properties": {"version": {"type": "integer"}, "superseded_on": {"type": "string"},
                           "reason_zh": {"type": "string"}, "assessment": {"type": "object"}}}},
    },
}

TOPIC = {
    "type": "object", "additionalProperties": False,
    "required": ["id", "title_zh", "short_zh", "question_zh", "description_zh", "concept_category_zh", "members"],
    "properties": {
        "id": {"type": "string", "pattern": r"^topic\.[A-Za-z0-9._-]+$"},
        "title_zh": {"type": "string", "minLength": 1}, "short_zh": {"type": "string", "minLength": 1},
        "question_zh": {"type": "string", "minLength": 1}, "description_zh": {"type": "string", "minLength": 1},
        "concept_category_zh": {"type": "array", "items": {"type": "string"}},
        "members": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["claim_id", "reason_zh", "quote"],
            "properties": {"claim_id": {"type": "string"}, "reason_zh": {"type": "string", "minLength": 1},
                           "quote": {"type": "string", "minLength": 1}}}},
    },
}

FAILURE = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "kind", "title_zh", "what_happened_zh", "why_zh", "handling_zh", "refs"],
    "properties": {
        "id": {"type": "string", "pattern": r"^fail\.[A-Za-z0-9._-]+$"},
        "kind": {"enum": ["extraction", "curation", "alignment", "source"]},
        "title_zh": {"type": "string"},
        "what_happened_zh": {"type": "string"},
        "why_zh": {"type": "string"},
        "handling_zh": {"type": "string"},
        "refs": {"type": "array", "items": {"type": "string"}},
    },
}

# ------------------------------------------------------------- model output
CAND_SUPPORT = {
    "type": "object", "additionalProperties": False,
    "required": ["status", "layer", "evidence"],
    "properties": {
        "status": {"enum": SUPPORT_STATUS},
        "layer": {"enum": ["primary_text", "tradition_commentary", "translation", "model_inference"]},
        "evidence": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["source_ref", "quote"],
            "properties": {"source_ref": {"type": "string"}, "quote": {"type": "string"}}}},
    },
}


def _cand_el(extra=None, req=None):
    props = {"statement_zh": {"type": "string"}, "support": CAND_SUPPORT}
    props.update(extra or {})
    return {"type": "object", "additionalProperties": False,
            "required": ["statement_zh", "support"] + (req or []), "properties": props}


CANDIDATES = {
    "type": "object",
    "additionalProperties": False,
    "required": ["unit_id", "model_self_report", "passage_assessment_zh", "candidates"],
    "properties": {
        "unit_id": {"type": "string"},
        "model_self_report": {"type": "string"},
        "passage_assessment_zh": {"type": "string"},
        "no_claim_reason_zh": {"type": ["string", "null"]},
        "candidates": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["candidate_id", "claim_type", "reading_basis", "commentary_refs",
                         "principle", "justifications", "claimed_consequences", "scope_zh",
                         "conditions_zh", "exceptions", "assumptions",
                         "interpretation_status", "uncertainty_zh"],
            "properties": {
                "candidate_id": {"type": "string"},
                "claim_type": {"enum": CLAIM_TYPES},
                "reading_basis": {"enum": ["primary_text", "commentary"]},
                "commentary_refs": {"type": "array", "items": {"type": "string"}},
                "principle": _cand_el(),
                "justifications": {"type": "array", "items": _cand_el({"kind": {"enum": JUSTIFICATION_KINDS}}, ["kind"])},
                "claimed_consequences": {"type": "array", "items": _cand_el()},
                "scope_zh": {"type": ["string", "null"]},
                "conditions_zh": {"type": ["string", "null"]},
                "exceptions": {"type": "array", "items": _cand_el()},
                "assumptions": {"type": "array", "items": _cand_el()},
                "interpretation_status": {"enum": INTERPRETATION_STATUS},
                "uncertainty_zh": {"type": "string"},
            },
        }},
    },
}
