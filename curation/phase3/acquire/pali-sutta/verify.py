"""Independent check of the pali-sutta corpus files against the cached bilara-data.

    python3 -I curation/phase3/acquire/pali-sutta/verify.py

Written separately from bilara.py/build.py (own tag stripping, own file discovery) so that a bug
in the builder cannot hide itself.  Checks, for each of the 13 works:
  1. every leaf uid of SuttaCentral's tree is present (as pli.<uid> or its parts pli.<uid>.pNN);
  2. per uid, the stored line refs are exactly the root file's ids, in order, minus ids whose
     Pali and English are both empty;
  3. every stored 'o' equals the root value and every 'en' the translation value after only the
     documented cleaning (markup removed, whitespace collapsed) — i.e. no letter or punctuation
     differs;  every non-empty source value is stored;
  4. segment ids unique, parts numbered p01… without gaps, `group` set on parts only.
Exit status 0 = all checks passed.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B = ROOT / ".cache/sources/pali-sutta/bilara-data"
S = ROOT / ".cache/sources/pali-sutta/sc-data"
SEG = ROOT / "data/corpus/segments"

BOOKS = {"dn": ("dn", "sujato"), "mn": ("mn", "sujato"), "sn": ("sn", "sujato"), "an": ("an", "sujato"),
         "kp": ("kn/kp", "sujato"), "dhp": ("kn/dhp", "sujato"), "ud": ("kn/ud", "sujato"),
         "iti": ("kn/iti", "sujato"), "snp": ("kn/snp", "sujato"), "thag": ("kn/thag", "sujato"),
         "thig": ("kn/thig", "sujato"), "vv": ("kn/vv", None), "pv": ("kn/pv", "kovilo")}


def strip(v: str) -> str:
    out, i = [], 0
    while i < len(v):                      # hand-rolled tag remover (not the builder's regex)
        if v[i] == "<":
            j = v.index(">", i)
            out.append(" " if v[i:j + 1] == "<j>" else "")
            i = j + 1
        else:
            out.append(v[i])
            i += 1
    return " ".join("".join(out).split())


def letters(v: str) -> str:
    return "".join(ch for ch in v if not ch.isspace())


def leaves(node, out):
    if isinstance(node, str):
        out.append(node)
    else:
        for children in node.values():
            for c in children:
                leaves(c, out)


def main() -> int:
    errors: list[str] = []
    totals = {"segments": 0, "lines": 0, "uids": 0}
    for book, (sub, tr) in BOOKS.items():
        tree = json.loads((S / f"structure/tree/sutta/{book}-tree.json").read_text(encoding="utf-8"))
        uids: list[str] = []
        leaves(tree, uids)
        segs = json.loads((SEG / f"pli-{book}.json").read_text(encoding="utf-8"))["segments"]
        ids = [s["id"] for s in segs]
        if len(set(ids)) != len(ids):
            errors.append(f"{book}: duplicate segment ids")
        by_uid: dict[str, list[dict]] = {}
        for s in segs:
            m = re.fullmatch(r"pli\.(.+?)(?:\.p(\d\d))?", s["id"])
            uid, part = m.group(1), m.group(2)
            if part and s.get("group") != f"pli.{uid}":
                errors.append(f"{s['id']}: group {s.get('group')!r}")
            if not part and "group" in s:
                errors.append(f"{s['id']}: whole text has a group")
            by_uid.setdefault(uid, []).append(s)
        if list(by_uid) != uids:
            errors.append(f"{book}: uid order/set differs from the tree "
                          f"(missing {sorted(set(uids) - set(by_uid))[:5]}, extra {sorted(set(by_uid) - set(uids))[:5]})")
        root_files = {p.name.split("_")[0]: p for p in (B / "root/pli/ms/sutta" / sub).rglob("*.json")}
        tr_files = ({p.name.split("_")[0]: p for p in (B / f"translation/en/{tr}/sutta" / sub).rglob("*.json")}
                    if tr else {})
        for uid in uids:
            parts = by_uid.get(uid, [])
            totals["uids"] += 1
            nums = [re.fullmatch(r"pli\..+?(?:\.p(\d\d))?", s["id"]).group(1) for s in parts]
            if len(parts) > 1 and nums != [f"{i:02d}" for i in range(1, len(parts) + 1)]:
                errors.append(f"{uid}: part numbering {nums}")
            root = json.loads(root_files[uid].read_text(encoding="utf-8"))
            trans = json.loads(tr_files[uid].read_text(encoding="utf-8")) if uid in tr_files else {}
            expect = [k for k in root if strip(root[k]) or strip(trans.get(k, ""))]
            got = [ln for s in parts for ln in s["lines"]]
            if [ln["ref"] for ln in got] != expect:
                errors.append(f"{uid}: line refs differ from the root file")
                continue
            for ln in got:
                k = ln["ref"]
                o_src, en_src = strip(root[k]), strip(trans.get(k, ""))
                if ln.get("o", "") != o_src or ln.get("en", "") != en_src:
                    errors.append(f"{k}: stored text differs from source")
                if letters(ln.get("o", "")) != letters(re.sub(r"<[^>]*>", "", root[k])):
                    errors.append(f"{k}: Pali letters changed")
            totals["lines"] += len(got)
        totals["segments"] += len(segs)
    for e in errors[:50]:
        print("ERROR", e)
    print(f"checked {totals['uids']} uids, {totals['segments']} segments, {totals['lines']} lines: "
          + ("OK" if not errors else f"{len(errors)} error(s)"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
