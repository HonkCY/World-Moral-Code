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
               "value_ranking", "other"]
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


JUSTIFICATION_KINDS = ["analogy", "thought_experiment", "conceptual_definition", "reciprocity",
                       "appeal_to_authority", "divine_command", "imitation_of_god",
                       "appeal_to_consequence", "appeal_to_human_nature", "rhetorical_question",
                       "exemplar", "other"]
OUTCOME_TYPES = ["character", "relational", "social_political", "supernatural_reward",
                 "supernatural_status", "moral_evaluation", "other"]
ASSUMPTION_KINDS = ["anthropological", "theological", "metaphysical", "social_order", "other"]

CLAIM = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "segment_ids", "tradition", "claim_type", "reading", "principle",
                 "justifications", "claimed_consequences", "scope", "exceptions",
                 "assumptions", "interpretation_status", "provenance"],
    "properties": {
        "id": {"type": "string", "pattern": r"^clm\."},
        "segment_ids": {"type": "array", "minItems": 1, "items": {"type": "string"}},
        "tradition": {"type": "string"},
        "claim_type": {"enum": CLAIM_TYPES},
        "title_zh": {"type": "string"},
        "reading": {
            "type": "object", "additionalProperties": False,
            "required": ["basis", "interpretation_ids", "community"],
            "properties": {
                "basis": {"enum": ["primary_text", "interpretation"]},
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
            },
        },
    },
}

INTERPRETATION = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "segment_ids", "interpreter", "layer", "location", "quote",
                 "reading_label_zh", "summary_zh"],
    "properties": {
        "id": {"type": "string", "pattern": r"^int\."},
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
                "url": {"type": "string"},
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
        "id": {"type": "string", "pattern": r"^rel\."},
        "a": {"type": "string"},
        "b": {"type": "string"},
        "question_zh": {"type": "string"},
        "assessment": {"anyOf": [{"type": "null"}, ASSESSMENT]},
        "independent_check": {"type": ["object", "null"]},
    },
}

FAILURE = {
    "type": "object",
    "additionalProperties": False,
    "required": ["id", "kind", "title_zh", "what_happened_zh", "why_zh", "handling_zh", "refs"],
    "properties": {
        "id": {"type": "string", "pattern": r"^fail\."},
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
