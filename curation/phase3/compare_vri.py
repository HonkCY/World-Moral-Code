"""Compare the Pali root text in the corpus (SuttaCentral, Mahāsaṅgīti edition) with VRI's Chaṭṭha Saṅgāyana (CSCD).

    python3 curation/phase3/compare_vri.py <tipitaka-xml checkout>/romn      -> work/phase3/pali-vri-compare.json

Headings, variant notes, page and paragraph numbers, punctuation, case and ṁ/ṃ are ignored. Texts are aligned word by word
(GNU diff); a differing passage whose letters are the same once spaces are removed counts as word division only.
"""
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SETS = {"長部": (["pli-dn"], ["s0101m", "s0102m", "s0103m"]), "中部": (["pli-mn"], ["s0201m", "s0202m", "s0203m"]),
        "相應部": (["pli-sn"], [f"s030{i}m" for i in range(1, 6)]),
        "增支部": (["pli-an"], ["s0401m", "s0402m1", "s0402m2", "s0402m3", "s0403m1", "s0403m2", "s0403m3", "s0404m1", "s0404m2",
                          "s0404m3", "s0404m4"]),
        "小誦": (["pli-kp"], ["s0501m"]), "法句": (["pli-dhp"], ["s0502m"]), "自說": (["pli-ud"], ["s0503m"]),
        "如是語": (["pli-iti"], ["s0504m"]), "經集": (["pli-snp"], ["s0505m"]), "天宮事": (["pli-vv"], ["s0506m"]),
        "餓鬼事": (["pli-pv"], ["s0507m"]), "長老偈": (["pli-thag"], ["s0508m"]), "長老尼偈": (["pli-thig"], ["s0509m"]),
        "律・兩部分別": (["pli-vin-bu", "pli-vin-bi"], ["vin01m", "vin02m1"]), "律・犍度": (["pli-vin-kd"], ["vin02m2", "vin02m3"])}
RELAX = [(r"[ṅñṇnm](?=[kgcjṭḍtdpb])", "ṃ"), (r"(.)h?\1(h?)", r"\1\2"), ("ḷ", "l"), ("ṇ", "n"), ("ī", "i"), ("ū", "u"), ("ā", "a")]


def words(t):
    t = unicodedata.normalize("NFC", t).lower().replace("ṁ", "ṃ")
    return re.findall(r"[^\W\d_]+", re.sub(r"[’‘'“”\"]", "", t))


def ours(ids):
    out = []
    for w in ids:
        for s in json.loads((ROOT / f"data/corpus/segments/{w}.json").read_text(encoding="utf-8"))["segments"]:
            for ln in s.get("lines", []):
                if ln.get("kind") == "heading" or re.search(r"[:.]0(\.\d+)*$", ln["ref"]) or not ln.get("o"):
                    continue
                out += [(x, s["id"]) for x in words(ln["o"])]
    return out


def vri(d, files):
    out = []
    for f in files:
        raw = (d / f"{f}.mul.xml").read_bytes()
        t = raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8")
        for rend, p in re.findall(r'<p rend="([^"]+)"[^>]*>(.*?)</p>', t, re.S):
            if rend in ("centre", "nikaya", "book", "chapter", "title", "subhead", "subsubhead"):
                continue
            p = re.sub(r'<note>.*?</note>|<hi rend="(paranum|dot)">.*?</hi>', " ", p, flags=re.S)
            out += words(re.sub(r"<pb[^>]*/>", "", re.sub(r"</?hi[^>]*>", "", p)))
    return out


def relax(s):
    for a, b in RELAX:
        s = re.sub(a, b, s)
    return s


def main(d):
    res, tot, examples, common = {}, Counter(), [], Counter()
    for name, (ids, files) in SETS.items():
        ids = [i for i in ids if (ROOT / f"data/corpus/segments/{i}.json").exists()]
        if not ids:
            continue
        a, b = ours(ids), vri(d, files)
        with tempfile.TemporaryDirectory() as td:
            pa, pb = Path(td, "a"), Path(td, "b")
            pa.write_text("\n".join(x for x, _ in a) + "\n", encoding="utf-8")
            pb.write_text("\n".join(b) + "\n", encoding="utf-8")
            r = subprocess.run(["diff", "-d", "--speed-large-files", str(pa), str(pb)], capture_output=True, text=True).stdout
        c = Counter()
        for m in re.finditer(r"^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$", r, re.M):
            a1, a2, op, b1, b2 = m.groups()
            a1, b1 = int(a1), int(b1); a2, b2 = int(a2 or a1), int(b2 or b1)
            A = [x for x, _ in a[a1 - 1:a2]] if op != "a" else []
            B = b[b1 - 1:b2] if op != "d" else []
            sa, sb, n = "".join(A), "".join(B), max(len(A), len(B))
            kind = ("division" if sa == sb else "spelling" if A and B and relax(sa) == relax(sb) else
                    "only_ours" if not B else "only_vri" if not A else "wording")
            c[kind] += n; c[kind + "_places"] += 1
            if kind == "wording" and n <= 4:
                common[(" ".join(A), " ".join(B))] += 1
            if kind in ("only_ours", "only_vri", "wording"):
                examples.append({"set": name, "kind": kind, "words": n, "segment": a[min(a1, len(a)) - 1][1],
                                 "ours": " ".join(A)[:300], "vri": " ".join(B)[:300]})
        c["words_ours"], c["words_vri"] = len(a), len(b)
        res[name] = dict(c); tot.update(c)
        print(name, dict(c))
    print("TOTAL", dict(tot))
    examples.sort(key=lambda e: -e["words"])
    (ROOT / "work/phase3/pali-vri-compare.json").write_text(json.dumps(
        {"by_set": res, "total": dict(tot), "largest": examples[:300],
         "frequent_wording": [{"ours": k[0], "vri": k[1], "n": n} for k, n in common.most_common(150)]},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


main(Path(sys.argv[1]))
