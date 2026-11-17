"""Command line entry: python -m cekb <command>."""

from __future__ import annotations

import argparse
import sys


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="cekb", description="Comparative Ethics Knowledge Base tools")
    sub = ap.add_subparsers(dest="cmd", required=True)

    f = sub.add_parser("fetch", help="fetch sources, update manifest, extract segments")
    f.add_argument("--refresh", action="store_true", help="re-download even if a snapshot exists")

    p = sub.add_parser("prepare", help="render extraction prompts into a new run directory")
    p.add_argument("--segments", nargs="*", help="segment ids (default: all)")
    p.add_argument("--run-id", required=True)

    i = sub.add_parser("ingest", help="ingest model outputs for a prepared run")
    i.add_argument("--run-id", required=True)
    i.add_argument("--outputs", required=True, help="JSON file: {unit_id: candidate_object}")
    i.add_argument("--model", required=True, help="model identity as recorded")
    i.add_argument("--runner", required=True, help="how the model was invoked")

    a = sub.add_parser("run-api", help="run a prepared run through the Anthropic SDK (optional)")
    a.add_argument("--run-id", required=True)
    a.add_argument("--model", default="claude-opus-5-5")

    sub.add_parser("verify", help="mechanical evidence verification of candidates, interpretations, claims")
    v = sub.add_parser("verify-sources", help="re-fetch interpretation URLs and check quotes live")
    v.add_argument("--timeout", type=int, default=40)
    sub.add_parser("validate", help="schema + integrity validation of all data")
    sub.add_parser("render", help="build the static site in review/ (explore mode + audit mode)")
    m = sub.add_parser("migrate-relations", help="convert a v1 relations file to schema v2 (old assessments kept in history)")
    m.add_argument("path", nargs="?", default=None, help="relations JSON (default data/relations.json)")
    m.add_argument("--out", default=None, help="write here instead of printing a summary only")
    x = sub.add_parser("export-standalone", help="bundle review/ into one offline HTML file")
    x.add_argument("out", nargs="?", default="dist/review-standalone.html")

    r = sub.add_parser("review", help="record a HUMAN review decision (append-only log)")
    r.add_argument("record_id")
    r.add_argument("--decision", required=True, choices=["accept", "reject", "needs_revision", "comment"])
    r.add_argument("--reviewer", required=True)
    r.add_argument("--note", default="")

    args = ap.parse_args(argv)

    if args.cmd == "fetch":
        from . import corpus
        corpus.run(refresh=args.refresh)
    elif args.cmd == "prepare":
        from . import extract
        extract.prepare(args.run_id, args.segments)
    elif args.cmd == "ingest":
        from . import extract
        extract.ingest(args.run_id, args.outputs, model=args.model, runner=args.runner)
    elif args.cmd == "run-api":
        from . import extract
        extract.run_api(args.run_id, model=args.model)
    elif args.cmd == "verify":
        from . import verify
        return verify.main()
    elif args.cmd == "verify-sources":
        from . import verify
        return verify.verify_sources_live(timeout=args.timeout)
    elif args.cmd == "validate":
        from . import validate
        return validate.main()
    elif args.cmd == "render":
        from . import render
        render.main()
    elif args.cmd == "migrate-relations":
        from . import migrate
        return migrate.main(args.path, args.out)
    elif args.cmd == "export-standalone":
        from . import standalone
        return standalone.main(args.out)
    elif args.cmd == "review":
        from . import review
        review.record(args.record_id, args.decision, args.reviewer, args.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
