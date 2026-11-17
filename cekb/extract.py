"""LLM extraction pipeline: prepare prompts → (model runs) → ingest + check.

A *run* lives in runs/<run_id>/:
  meta.json                 template hash, corpus manifest version, model, runner, timestamps
  units/<unit>/prompt.md    the exact prompt the model saw
  units/<unit>/refs.json    the labelled texts quotes may be drawn from
  units/<unit>/raw_output.json   model output exactly as returned
  units/<unit>/checks.json  mechanical quote checks of that output

Model invocation is pluggable:
  * runner "claude-code-workflow-subagent": prompts executed by Claude Code
    subagents (the user's subscription); outputs are passed to `ingest`.
  * `run_api`: optional Anthropic SDK backend for re-running the same prompts.
Both record the model identity and keep the raw output untouched.
"""

from __future__ import annotations

import json

import jsonschema

from . import schema
from .corpus import load_segments
from .kb import load
from .util import PROMPTS, RUNS, dump_json, load_json, now_iso, sha256_bytes

TEMPLATE = PROMPTS / "extract_claims.v1.md"
CANDIDATE_SCHEMA_PATH = PROMPTS / "candidates.schema.json"


def unit_refs(kb, seg: dict) -> dict[str, str]:
    """Label every text the model may quote from."""
    refs = {}
    for t in seg["texts"]:
        refs[f"{seg['id']}/{t['role']}"] = t["text"]
        if t.get("embedded_commentary"):
            refs[f"{seg['id']}/zhuxi-commentary"] = "\n".join(t["embedded_commentary"]["blocks"])
    for it in kb.interpretations.values():
        if seg["id"] in it["segment_ids"] and it["location"]["kind"] in ("snapshot", "url"):
            refs[it["id"]] = it["quote"]
    return refs


def _ref_header(kb, seg: dict, ref: str) -> str:
    if ref.endswith("/original"):
        t = next(t for t in seg["texts"] if t["role"] == "original")
        return f"PRIMARY TEXT ({t['lang']}) — source: {t['source_id']}"
    if ref.endswith("/translation"):
        t = next(t for t in seg["texts"] if t["role"] == "translation")
        return f"TRANSLATION (English, {t.get('extraction', {}).get('translator', 'unnamed')}) — a translation is itself an interpretation"
    if ref.endswith("/zhuxi-commentary"):
        return ("COMMENTARY — 朱熹《集注》 printed with this edition (Zhu Xi, 12th c.; it also quotes "
                "earlier authorities such as 程子、尹氏、胡氏、趙氏). One paragraph per printed note.")
    it = kb.interpretations[ref]
    who = kb.registry[it["interpreter"]]["name_zh"]
    loc = it["location"].get("locator") or it["location"].get("source_id", "")
    return f"COMMENTARY EXCERPT — {who}; {loc} (verbatim excerpt only)"


def render_prompt(kb, seg: dict) -> tuple[str, dict]:
    refs = unit_refs(kb, seg)
    blocks = []
    for ref, text in refs.items():
        blocks.append(f"## source_ref: `{ref}`\n{_ref_header(kb, seg, ref)}\n\n```text\n{text}\n```\n")
    tpl = TEMPLATE.read_text(encoding="utf-8")
    loc = ", ".join(f"{k}: {v}" for k, v in seg["locators"].items())
    prompt = (tpl.replace("{{unit_id}}", seg["id"]).replace("{{label}}", seg["label"])
              .replace("{{locators}}", loc).replace("{{blocks}}", "\n".join(blocks)))
    return prompt, refs


def prepare(run_id: str, segment_ids: list[str] | None = None) -> None:
    kb = load()
    segs = load_segments()
    ids = segment_ids or list(segs)
    run_dir = RUNS / run_id
    if run_dir.exists():
        raise SystemExit(f"run {run_id} already exists — runs are immutable; choose a new id")
    dump_json(schema.CANDIDATES, CANDIDATE_SCHEMA_PATH)
    units = []
    for sid in ids:
        prompt, refs = render_prompt(kb, segs[sid])
        udir = run_dir / "units" / sid
        udir.mkdir(parents=True)
        (udir / "prompt.md").write_text(prompt, encoding="utf-8")
        dump_json(refs, udir / "refs.json")
        units.append({"unit_id": sid, "prompt_path": str((udir / "prompt.md").relative_to(RUNS.parent)),
                      "prompt_sha256": sha256_bytes(prompt.encode("utf-8"))})
    meta = {
        "run_id": run_id, "created_at": now_iso(), "status": "prepared",
        "template": str(TEMPLATE.relative_to(RUNS.parent)),
        "template_sha256": sha256_bytes(TEMPLATE.read_bytes()),
        "output_schema": str(CANDIDATE_SCHEMA_PATH.relative_to(RUNS.parent)),
        "output_schema_sha256": sha256_bytes(CANDIDATE_SCHEMA_PATH.read_bytes()),
        "corpus_manifest_version": kb.manifest["manifest_version"],
        "units": units, "model": None, "runner": None,
    }
    dump_json(meta, run_dir / "meta.json")
    print(f"prepared {len(units)} units in {run_dir}")


def ingest(run_id: str, outputs_path: str, model: str, runner: str) -> None:
    run_dir = RUNS / run_id
    meta = load_json(run_dir / "meta.json")
    outputs = load_json(outputs_path) if not isinstance(outputs_path, dict) else outputs_path
    kb = load()
    from .verify import check_candidates
    summary = []
    for u in meta["units"]:
        uid = u["unit_id"]
        udir = run_dir / "units" / uid
        out = outputs.get(uid)
        if out is None:
            summary.append({"unit_id": uid, "status": "missing_output"})
            continue
        dump_json(out, udir / "raw_output.json")
        try:
            jsonschema.validate(out, schema.CANDIDATES)
            valid = True
            err = None
        except jsonschema.ValidationError as exc:
            valid, err = False, exc.message
        refs = load_json(udir / "refs.json")
        checks = check_candidates(kb, out, {"refs": refs}) if valid else {"schema_error": err}
        dump_json(checks, udir / "checks.json")
        nq = sum(c["quotes"] for c in checks.get("candidates", []))
        nv = sum(c["verbatim"] for c in checks.get("candidates", []))
        summary.append({"unit_id": uid, "status": "ok" if valid else "schema_invalid",
                        "candidates": len(out.get("candidates", [])), "quotes": nq, "verbatim_quotes": nv,
                        "model_self_report": out.get("model_self_report")})
    meta.update({"status": "ingested", "ingested_at": now_iso(), "model": model, "runner": runner,
                 "summary": summary})
    dump_json(meta, run_dir / "meta.json")
    for s in summary:
        print(json.dumps(s, ensure_ascii=False))


def run_api(run_id: str, model: str = "claude-opus-5-5") -> None:  # pragma: no cover - needs credentials
    """Optional: execute a prepared run with the Anthropic SDK (structured output)."""
    try:
        import anthropic
    except ImportError as exc:
        raise SystemExit("pip install anthropic (and set credentials) to use run-api") from exc
    client = anthropic.Anthropic()
    run_dir = RUNS / run_id
    meta = load_json(run_dir / "meta.json")
    outputs, raw_responses = {}, {}
    for u in meta["units"]:
        prompt = (RUNS.parent / u["prompt_path"]).read_text(encoding="utf-8")
        resp = client.messages.create(
            model=model, max_tokens=16000,
            thinking={"type": "adaptive"}, output_config={
                "effort": "high",
                "format": {"type": "json_schema", "schema": schema.CANDIDATES}},
            messages=[{"role": "user", "content": prompt}],
        )
        if resp.stop_reason == "refusal":
            raw_responses[u["unit_id"]] = {"stop_reason": "refusal"}
            continue
        text = "".join(b.text for b in resp.content if b.type == "text")
        raw_responses[u["unit_id"]] = resp.model_dump()
        outputs[u["unit_id"]] = json.loads(text)
    dump_json(raw_responses, run_dir / "api_responses.json")
    ingest(run_id, outputs, model=model, runner="anthropic-python-sdk")
