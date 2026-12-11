"""Check one phase-3 batch output (what an extraction / revision agent writes).

    python3 -m cekb check-batch runs/phase3/extract/<work>/<batch>.json

The file looks like:

    {"batch_id": "...", "work": "...", "segment_ids": [...], "model": "...",
     "screening": [SCREENING ...], "interpretations": [INTERPRETATION ...],
     "claims": [CLAIM_V3 ...], "notes_zh": "..."}

Everything mechanical is checked here so the agent can fix it before handing the batch
over: schemas, ids, verbatim quotes, layer rules, reading rules, ontology ids, screening
consistency, tradition/system of the work, Chinese-script sanity. Nothing here judges
whether a reading is *right* — that is the independent verifier's job.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import jsonschema

from . import schema
from .corpus3 import load_works, normalise
from .util import DATA, ROOT, SEGMENTS, load_json

CJK = re.compile(r"[㐀-鿿]")
# characters that exist only in simplified Chinese (a small, safe list)
SIMPLIFIED = set("这们个说为时会对发学关门问题应当书爱话让种还进样与东车长无过见现头实动后么经节们给认识诉讼让变边达运选这钱铁银错间闻阳阴陈张杨刘赵孙吴郑冯韩蒋沈许吕卫齐楚燕宁乐亲观觉视现规则贵买卖贫贱财货资质购")
CLAIM_ID = re.compile(r"^clm\.(?P<seg>.+)\.(?P<suffix>[a-z]{1,2}[0-9]?)$")

POSITIVE = {"require", "recommend", "permit", "praise"}
NEGATIVE = {"prohibit", "discourage", "condemn"}


def _load_light(work_ids: set[str]):
    from .kb import KB
    from .corpus import SPEC
    registry = {e["id"]: e for e in load_json(DATA / "registry.json")["entities"]}
    works = load_works()
    segments = {}
    for wid in work_ids:
        p = SEGMENTS / f"{wid}.json"
        if p.exists():
            for s in load_json(p)["segments"]:
                segments[s["id"]] = normalise(s)
    interps = {}
    idir = DATA / "interpretations"
    for p in sorted(idir.glob("*.json")) if idir.exists() else []:
        for it in load_json(p)["interpretations"]:
            if p.name.startswith("p3-"):  # merged phase-3 record: it came from some batch, re-checked when that batch is
                it = {**it, "_p3": True}
            interps[it["id"]] = it
    claims = {}
    for wid in work_ids | {"analects", "mencius", "matthew"}:
        p = DATA / "claims" / f"{wid}.json"
        if p.exists():
            for c in load_json(p)["claims"]:
                claims[c["id"]] = c
    kb = KB(spec=load_json(SPEC) if SPEC.exists() else {}, manifest={}, registry=registry, segments=segments,
            interpretations=interps, claims=claims, relations={}, failures={}, works=works)
    return kb


def _concepts() -> set[str]:
    p = DATA / "ontology" / "concepts.json"
    return {c["id"] for c in load_json(p)["concepts"]} if p.exists() else set()


def fill_defaults(doc: dict, base: dict | None = None) -> dict:
    """Fill the fields a script can derive (tradition, system, provenance) so agents need not write them.

    Agents may omit `tradition`, `system` and `provenance` on each claim (guide §4). Filled in place:
    tradition/system from the work record; provenance.extraction from the batch id; provenance.curation
    from the top-level `model` and `date`. When `base` (the extraction a revision patches) is given, a
    claim with the same id inherits the base claim's provenance (relation "edited"); a new id becomes
    "curator_added". An explicit provenance written by the agent is kept as is.
    """
    work = load_works().get(doc.get("work"), {})
    base_by = {c.get("id"): c for c in (base or {}).get("claims", [])}
    model = doc.get("model") or (base or {}).get("model") or "unknown"
    date = doc.get("date") or (base or {}).get("date") or "unknown"
    for c in doc.get("claims", []):
        if not isinstance(c, dict):
            continue
        for k in ("tradition", "system"):
            if k not in c and work.get(k):
                c[k] = work[k]
        if "provenance" in c:
            continue
        note = c.pop("curation_note_zh", "") or ""
        if base is not None and c.get("id") in base_by and "provenance" in base_by[c["id"]]:
            prov = json.loads(json.dumps(base_by[c["id"]]["provenance"]))
            prov.setdefault("extraction", {})["relation_to_candidates"] = "edited"
            prov["curation"] = {"by": f"agent:{model}", "date": date, "notes_zh": note}
        else:
            prov = {"extraction": {"run_id": "phase3-extract-v1", "unit_id": doc.get("batch_id", ""),
                                   "candidate_ids": [],
                                   "relation_to_candidates": "curator_added" if base is not None else "accepted_as_is"},
                    "curation": {"by": f"agent:{model}", "date": date, "notes_zh": note}}
        c["provenance"] = prov
    return doc


def _restates(a: str, b: str) -> bool:
    """True when statement a is (nearly) the principle b itself: ≥ 80 % of a's CJK characters, in
    order-insensitive bigrams, occur in b. Used to warn about 'consequences' that only restate the rule."""
    ca = "".join(CJK.findall(a or ""))
    cb = "".join(CJK.findall(b or ""))
    if len(ca) < 4:
        return False
    big_a = {ca[i:i + 2] for i in range(len(ca) - 1)}
    big_b = {cb[i:i + 2] for i in range(len(cb) - 1)}
    o = len(big_a & big_b)
    return o / len(big_a) >= 0.8 and o / max(len(big_b), 1) >= 0.6


MAX_STANCES = 4  # 3 in the extract guide; one more secondary concept allowed by the 2026-12-11 tag-completion pass


def check_batch(doc: dict, batch_file: dict | None = None, strict: bool = True) -> tuple[list[str], list[str], dict]:
    """strict=False (merge of batches written under the older guide) reports the guide-v3.1 rules
    (stance count, commentary speech act) as warnings instead of errors."""
    from .verify import check_claim, check_interpretation
    fill_defaults(doc)
    errs: list[str] = []
    warns: list[str] = []
    E = errs.append
    W = warns.append
    E31 = E if strict else W   # rules added in guide v3.1 (2026-11-26)
    for key in ("batch_id", "work", "segment_ids", "screening", "interpretations", "claims"):
        if key not in doc:
            E(f"top level: missing key {key!r}")
    if errs:
        return errs, warns, {}
    work_id = doc["work"]
    seg_ids = list(doc["segment_ids"])
    if batch_file is not None and list(batch_file.get("segment_ids", [])) != seg_ids:
        E("segment_ids differ from the batch file — copy them exactly")
    from .corpus3 import segment_work_index
    index = segment_work_index()
    referenced = set(seg_ids)
    for c in doc["claims"]:
        referenced.update(c.get("segment_ids", []))
        for _, el in _all_elements(c):
            for ev in (el.get("support") or {}).get("evidence", []):
                if "segment_id" in ev:
                    referenced.add(ev["segment_id"])
    for it in doc["interpretations"]:
        referenced.update(it.get("segment_ids", []))
    work_ids = {work_id} | {index[s] for s in referenced if s in index}
    kb = _load_light(work_ids)
    work = kb.works.get(work_id)
    if not work:
        E(f"unknown work {work_id}")
        return errs, warns, {}
    for sid in seg_ids:
        if sid not in kb.segments:
            E(f"segment {sid} not found in data/corpus/segments/{work_id}.json")
    concepts = _concepts()

    # ---------------------------------------------------------- screening
    scr_v = jsonschema.Draft202012Validator(schema.SCREENING)
    screened = {}
    for i, sc in enumerate(doc["screening"]):
        for e in scr_v.iter_errors(sc):
            E(f"screening[{i}]: schema: {'/'.join(map(str, e.path))} {e.message[:150]}")
        sid = sc.get("segment_id")
        if sid in screened:
            E(f"screening: {sid} screened twice")
        screened[sid] = sc
    for sid in seg_ids:
        if sid not in screened:
            E(f"screening: segment {sid} has no screening record")
    for sid in screened:
        if sid not in seg_ids:
            E(f"screening: {sid} is not one of this batch's segments")

    # ---------------------------------------------------- interpretations
    int_v = jsonschema.Draft202012Validator(schema.INTERPRETATION)
    batch_ints = {}
    for i, it in enumerate(doc["interpretations"]):
        for e in int_v.iter_errors(it):
            E(f"interpretation[{i}] {it.get('id')}: schema: {'/'.join(map(str, e.path))} {e.message[:150]}")
        iid = it.get("id", f"#{i}")
        if iid in batch_ints:
            E(f"{iid}: duplicate interpretation id")
        old = kb.interpretations.get(iid)
        same_batch = old is not None and old.get("_p3") and set(old.get("segment_ids") or []) <= set(seg_ids)
        if old is not None and old.get("_batch") != doc["batch_id"] and not same_batch:
            E(f"{iid}: interpretation id already exists in the knowledge base")
        batch_ints[iid] = it
        ent = kb.registry.get(it.get("interpreter", ""))
        if not ent or ent["kind"] != "interpreter":
            E(f"{iid}: interpreter {it.get('interpreter')!r} must be a registry entity of kind interpreter")
        for s in it.get("segment_ids", []):
            if s not in seg_ids:
                E(f"{iid}: segment {s} is not in this batch")
    kb.interpretations.update(batch_ints)
    for iid, it in batch_ints.items():
        try:
            st = check_interpretation(kb, it)
            if st["status"] != "verified":
                E(f"{iid}: quote not found verbatim ({st['method']}): {it.get('quote', '')[:50]}")
        except Exception as exc:  # noqa: BLE001
            E(f"{iid}: cannot check location ({type(exc).__name__}: {exc})")

    # -------------------------------------------------------------- claims
    cl_v = jsonschema.Draft202012Validator(schema.CLAIM_V3)
    batch_claims = {}
    per_seg = {sid: 0 for sid in seg_ids}
    for i, c in enumerate(doc["claims"]):
        cid = c.get("id", f"#{i}")
        bad = False
        for e in cl_v.iter_errors(c):
            E(f"{cid}: schema: {'/'.join(map(str, e.path))} {e.message[:160]}")
            bad = True
        if cid in batch_claims:
            E(f"{cid}: duplicate claim id in batch")
        if cid in kb.claims and kb.claims[cid].get("provenance", {}).get("extraction", {}).get("unit_id") != doc["batch_id"]:
            E(f"{cid}: claim id already exists in the knowledge base")
        batch_claims[cid] = c
        m = CLAIM_ID.match(cid)
        if not m or m.group("seg") not in c.get("segment_ids", []):
            E(f"{cid}: id must be clm.<one of its segment ids>.<a–z suffix> (e.g. clm.{(c.get('segment_ids') or ['seg'])[0]}.a)")
        if bad:
            continue
        for sid in c["segment_ids"]:
            if sid in per_seg:
                per_seg[sid] += 1
            elif sid not in kb.segments:
                E(f"{cid}: unknown segment {sid}")
            else:
                W(f"{cid}: cites segment {sid} outside this batch")
        if c["tradition"] != work.get("tradition"):
            E(f"{cid}: tradition {c['tradition']!r} != work tradition {work.get('tradition')!r}")
        if c["system"] != work.get("system"):
            E(f"{cid}: system {c['system']!r} != work system {work.get('system')!r}")
        for st in c["stances"]:
            con = st["concept"]
            if con.startswith("proposed:"):
                if not c.get("concept_proposals"):
                    E(f"{cid}: stance on {con} but no concept_proposals entry")
            elif con not in concepts:
                E(f"{cid}: unknown concept {con!r} (see data/ontology/concepts.json, or use proposed:<label> + concept_proposals)")
        stances = {s["stance"] for s in c["stances"]}
        ct = c["claim_type"]
        if ct == "action_prohibition" and not stances & {"prohibit", "discourage", "condemn"}:
            W(f"{cid}: action_prohibition without a prohibit/discourage/condemn stance")
        if ct == "action_obligation" and not stances & {"require", "recommend"}:
            W(f"{cid}: action_obligation without a require/recommend stance")
        if ct == "permission" and "permit" not in stances and "exempt" not in stances:
            W(f"{cid}: permission without a permit/exempt stance")
        if ct == "value_ranking" and "rank" not in stances:
            W(f"{cid}: value_ranking without a rank stance")
        for where, txt in _zh_fields(c):
            if txt and not CJK.search(txt) and where.endswith("statement_zh"):
                E(f"{cid}: {where} has no Chinese characters — write the statement in Traditional Chinese")
            simp = sorted({ch for ch in (txt or "") if ch in SIMPLIFIED})
            if simp:
                W(f"{cid}: {where}: simplified characters {''.join(simp)} — use Traditional Chinese")
        if len(c["principle"]["statement_zh"]) > 400:
            W(f"{cid}: principle statement is very long ({len(c['principle']['statement_zh'])} chars)")
        if not c["principle"]["support"]["evidence"] and c["principle"]["support"]["layer"] not in ("curator", "model_inference"):
            E(f"{cid}: principle has no evidence quote")
        rd = c["reading"]
        if rd["basis"] == "primary_text":
            for where, el in _all_elements(c):
                if el["support"]["layer"] in ("tradition_commentary", "scholarly"):
                    E(f"{cid}: {where}: a primary-text reading may not contain {el['support']['layer']} elements — "
                      "put the commentator's reading in its own claim (basis interpretation) or in known_issues_zh")
        sa_mode = (c.get("speech_act") or {}).get("mode")
        if rd["basis"] == "interpretation" and sa_mode != "commentary":
            E31(f"{cid}: reading.basis is interpretation, so speech_act.mode must be 'commentary' and speaker_zh "
              f"the commentator (e.g. 朱熹), not the root-text speaker (found mode {sa_mode!r})")
        if rd["basis"] == "primary_text" and sa_mode == "commentary":
            E31(f"{cid}: a primary-text reading cannot have speech_act.mode 'commentary' — use the root text's own mode")
        if rd["basis"] == "interpretation":
            lab = (rd.get("label_zh") or "")
            spk = ((c.get("speech_act") or {}).get("speaker_zh") or "")
            if lab and spk and not (set(CJK.findall(lab)) & set(CJK.findall(spk))):
                W(f"{cid}: speech_act.speaker_zh {spk!r} does not name the commentator of reading.label_zh {lab!r}")
        if len(c["stances"]) > MAX_STANCES:
            E31(f"{cid}: {len(c['stances'])} stances — keep the 1–{MAX_STANCES} concepts the text itself is about "
              "(drop concepts that are only inferred or come from a commentary)")
        pst = c["principle"]["statement_zh"]
        for k in ("claimed_consequences", "justifications"):
            for j, el in enumerate(c.get(k) or []):
                if _restates(el.get("statement_zh", ""), pst):
                    W(f"{cid}: {k}[{j}] nearly repeats the whole principle — a {'consequence' if k[0] == 'c' else 'reason'} "
                      "must add something (what follows / why); otherwise delete it")
        if work.get("layer") == "tradition_commentary" and rd["basis"] != "commentary_work":
            E(f"{cid}: this work is a commentary/catechism — reading.basis must be commentary_work")
    kb.claims.update(batch_claims)
    for cid, c in batch_claims.items():
        try:
            for iss in check_claim(kb, c):
                (E if iss["level"] == "error" else W)(f"{cid}: {iss['where']}: {iss['message']}")
        except Exception as exc:  # noqa: BLE001
            E(f"{cid}: cannot run claim checks ({type(exc).__name__}: {exc}) — fix the schema errors first")

    # -------------------------------------------------- screening vs claims
    for sid, sc in screened.items():
        n = per_seg.get(sid, 0)
        if sc.get("normative") == "no" and n:
            E(f"screening: {sid} marked normative=no but {n} claim(s) cite it")
        if sc.get("normative") == "yes" and not n:
            E(f"screening: {sid} marked normative=yes but no claim cites it (extract its claims, or mark partial/no and explain)")
    stats = {"segments": len(seg_ids), "claims": len(batch_claims), "interpretations": len(batch_ints),
             "normative": {k: sum(1 for s in screened.values() if s.get("normative") == k) for k in ("yes", "partial", "no")}}
    return errs, warns, stats


def _all_elements(c: dict):
    if isinstance(c.get("principle"), dict):
        yield "principle", c["principle"]
    for k in ("justifications", "claimed_consequences", "exceptions", "assumptions"):
        for i, el in enumerate(c.get(k) or []):
            if isinstance(el, dict):
                yield f"{k}[{i}]", el
    if isinstance(c.get("scope"), dict):
        yield "scope", c["scope"]


def _zh_fields(c: dict):
    yield "principle.statement_zh", c["principle"]["statement_zh"]
    for k in ("justifications", "claimed_consequences", "exceptions", "assumptions"):
        for i, el in enumerate(c[k]):
            yield f"{k}[{i}].statement_zh", el["statement_zh"]
    yield "title_zh", c.get("title_zh", "")


def main(path: str, batch_path: str | None = None) -> int:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    bf = json.loads(Path(batch_path).read_text(encoding="utf-8")) if batch_path else None
    errs, warns, stats = check_batch(doc, bf)
    for w in warns[:150]:
        print("WARN ", w)
    if len(warns) > 150:
        print(f"WARN  … {len(warns) - 150} more")
    for e in errs[:300]:
        print("ERROR", e)
    if len(errs) > 300:
        print(f"ERROR … {len(errs) - 300} more")
    print(json.dumps(stats, ensure_ascii=False))
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))


# ---------------------------------------------------------------- screening-only batches
def check_screen(doc: dict, batch_file: dict | None = None) -> tuple[list[str], dict]:
    errs = []
    for key in ("batch_id", "work", "segment_ids", "screening"):
        if key not in doc:
            errs.append(f"top level: missing key {key!r}")
    if errs:
        return errs, {}
    seg_ids = list(doc["segment_ids"])
    if batch_file is not None and list(batch_file.get("segment_ids", [])) != seg_ids:
        errs.append("segment_ids differ from the batch file — copy them exactly")
    v = jsonschema.Draft202012Validator(schema.SCREENING)
    seen = {}
    for i, sc in enumerate(doc["screening"]):
        for e in v.iter_errors(sc):
            errs.append(f"screening[{i}]: schema: {'/'.join(map(str, e.path))} {e.message[:150]}")
        sid = sc.get("segment_id")
        if sid in seen:
            errs.append(f"{sid}: screened twice")
        seen[sid] = sc
    for sid in seg_ids:
        if sid not in seen:
            errs.append(f"{sid}: no screening record")
    for sid in seen:
        if sid not in seg_ids:
            errs.append(f"{sid}: not in this batch")
    stats = {k: sum(1 for s in seen.values() if s.get("normative") == k) for k in ("yes", "partial", "no")}
    return errs, stats


def main_screen(path: str, batch_path: str | None = None) -> int:
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    bf = json.loads(Path(batch_path).read_text(encoding="utf-8")) if batch_path else None
    errs, stats = check_screen(doc, bf)
    for e in errs:
        print("ERROR", e)
    print(json.dumps(stats))
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0


# ---------------------------------------------------------------- revision patches
def apply_patch(base: dict, patch: dict) -> dict:
    """Revised batch = extraction output + a revision patch (replace / add / remove records)."""
    doc = json.loads(json.dumps(base))
    rep = {c["id"]: c for c in patch.get("replace_claims", [])}
    rm = set(patch.get("remove_claims", []))
    doc["claims"] = [rep.get(c["id"], c) for c in doc["claims"] if c["id"] not in rm] + list(patch.get("add_claims", []))
    rs = {s["segment_id"]: s for s in patch.get("replace_screening", [])}
    doc["screening"] = [rs.get(s["segment_id"], s) for s in doc["screening"]]
    ri = {i["id"]: i for i in patch.get("replace_interpretations", [])}
    rmi = set(patch.get("remove_interpretations", []))
    doc["interpretations"] = [ri.get(i["id"], i) for i in doc["interpretations"] if i["id"] not in rmi] + \
        list(patch.get("add_interpretations", []))
    if patch.get("model"):
        doc["revised_by"] = patch["model"]
    rev = {"work": doc.get("work"), "batch_id": doc.get("batch_id"), "model": patch.get("model") or doc.get("model"),
           "date": patch.get("date") or doc.get("date"),
           "claims": [c for c in doc["claims"] if isinstance(c, dict) and "provenance" not in c]}
    fill_defaults(rev, base)
    return doc


def main_apply_patch(base_path: str, patch_path: str, out_path: str) -> int:
    base = json.loads(Path(base_path).read_text(encoding="utf-8"))
    patch = json.loads(Path(patch_path).read_text(encoding="utf-8"))
    for key in ("replace_claims", "add_claims", "remove_claims", "replace_screening",
                "add_interpretations", "replace_interpretations", "remove_interpretations"):
        if key in patch and not isinstance(patch[key], list):
            print(f"ERROR patch.{key} must be a list")
            return 1
    known = {c["id"] for c in base["claims"]}
    for c in patch.get("replace_claims", []):
        if c.get("id") not in known:
            print(f"ERROR replace_claims: {c.get('id')} is not in the base batch (use add_claims)")
            return 1
    doc = apply_patch(base, patch)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    Path(out_path).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {out_path}: {len(doc['claims'])} claims, {len(doc['interpretations'])} interpretations")
    return 0
