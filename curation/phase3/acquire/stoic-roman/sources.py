"""Source records (data/corpus/sources/<id>.json) for group stoic-roman."""
from __future__ import annotations

import re
from pathlib import Path

from common import (CACHE, GREEK_SHA, GREEK_TREE, LATIN_SHA, LATIN_TREE, PERSEUS_LICENCE,
                    PERSEUS_LICENCE_URL, WIKISOURCE_LICENCE_URL, log, retrieved, sha256_concat, sha256_file)

PERSEUS_ATTR = ("Perseus Digital Library, Tufts University (https://www.perseus.tufts.edu/); "
                "TEI from https://github.com/PerseusDL/{repo}")
PERSEUS_NOTES = [
    "Licence statement: <availability><licence target='https://creativecommons.org/licenses/by-sa/4.0/'> in the teiHeader of each file used "
    "(also the repository's license.md). The header asks that reuse credit the Perseus Digital Library with a link, identify each text "
    "with its GitHub repository, and that corrections be offered to Perseus.",
    "sha256: one hash per file used (raw file as downloaded from raw.githubusercontent.com at the pinned commit).",
]


def _rels(prefix: str) -> list[str]:
    lg = log()
    return sorted(r for r in lg if r.startswith(prefix))


def perseus(id_, title, repo, sha, tree, files, edition, language, translator=None, extra_notes=()):
    rels = [f"perseus-{repo}/" + f for f in files]
    return {
        "id": id_, "title": title,
        "urls": [tree + f.split("/", 1)[1].rsplit("/", 1)[0] for f in files[:1]]
                + [f"https://raw.githubusercontent.com/PerseusDL/canonical-{repo}/{sha}/{f}" for f in files],
        "retrieved_at": retrieved(rels),
        "version": f"PerseusDL/canonical-{repo} master@{sha}",
        "sha256": {f.rsplit('/', 1)[1]: sha256_file(r) for f, r in zip(files, rels)},
        "edition": edition, "translator": translator, "language": language,
        "license": PERSEUS_LICENCE, "license_url": PERSEUS_LICENCE_URL, "redistributable": "yes",
        "attribution": PERSEUS_ATTR.format(repo=f"canonical-{repo}"),
        "notes": PERSEUS_NOTES + list(extra_notes),
    }


def wikisource(id_, title, main_titles, page_prefixes, edition, translator, licence_note, extra_notes=()):
    lg = log()
    rels = sorted(r for r in lg if any(r.startswith(p) for p in page_prefixes))
    quality: dict[str, int] = {}
    for r in rels:
        if "/pages/" not in r:
            continue
        m = re.search(r'<pagequality level="(\d)"', (CACHE / r).read_text(encoding="utf-8"))
        q = m.group(1) if m else "?"
        quality[q] = quality.get(q, 0) + 1
    return {
        "id": id_, "title": title,
        "urls": ["https://en.wikisource.org/wiki/" + t.replace(" ", "_") for t in main_titles],
        "retrieved_at": retrieved(rels),
        "version": f"en.wikisource.org, latest revisions as of retrieval ({retrieved(rels)}); {len(rels)} pages read with ?action=raw",
        "sha256": {"concatenation of the cached raw wikitext files in sorted path order": sha256_concat(rels)},
        "edition": edition, "translator": translator, "language": "en",
        "license": "Translation public domain (" + licence_note + "); Wikisource transcription text CC BY-SA 4.0 (site footer)",
        "license_url": WIKISOURCE_LICENCE_URL,
        "redistributable": "yes",
        "attribution": f"{translator} (translation); transcription by Wikisource contributors (https://en.wikisource.org/)",
        "notes": [
            "Pages fetched as /wiki/<title>?action=raw (robots.txt of en.wikisource.org disallows /w/, /api/ and /wiki/Special:). "
            "Revision ids were not recorded; the hash covers the exact wikitext used.",
            "Proofreading status of the transcluded Page: pages used (ProofreadPage level: count): "
            + ", ".join(f"{k}: {v}" for k, v in sorted(quality.items()))
            + " (3 = proofread, 4 = validated, 1 = not proofread).",
        ] + list(extra_notes),
    }


def all_sources() -> list[dict]:
    out = []
    out.append(perseus(
        "perseus-grc-epictetus-schenkl",
        "Epictetus, Dissertationes ab Arriano digestae and Encheiridion, ed. H. Schenkl (Teubner 1916) — Perseus TEI",
        "greekLit", GREEK_SHA, GREEK_TREE,
        ["data/tlg0557/tlg001/tlg0557.tlg001.perseus-grc2.xml", "data/tlg0557/tlg002/tlg0557.tlg002.perseus-grc2.xml",
         "data/tlg0557/tlg001/__cts__.xml", "data/tlg0557/tlg002/__cts__.xml"],
        "H. Schenkl, Epicteti dissertationes ab Arriano digestae, editio maior, Leipzig: Teubner 1916 (scan: archive.org ldpd_10922736_000)",
        "grc"))
    out.append(perseus(
        "perseus-en-long-epictetus",
        "George Long (tr.), The Encheiridion, or Manual, of Epictetus — Perseus TEI",
        "greekLit", GREEK_SHA, GREEK_TREE,
        ["data/tlg0557/tlg002/tlg0557.tlg002.perseus-eng3.xml"],
        "George Long, The Discourses of Epictetus, with the Encheiridion and Fragments, London: George Bell and Sons 1890 (translation first published 1877; scan: archive.org dscrsesepictetus00epiciala)",
        "en", translator="George Long (1800–1879)",
        extra_notes=["Public domain worldwide (translator died 1879). Perseus encoding note: 'Perseus OCR', corrections status medium."]))
    out.append(perseus(
        "perseus-grc-marcus-leopold",
        "Marcus Aurelius, Ad se ipsum (Meditations), ed. J. H. Leopold (Teubner 1908) — Perseus TEI",
        "greekLit", GREEK_SHA, GREEK_TREE,
        ["data/tlg0562/tlg001/tlg0562.tlg001.perseus-grc2.xml", "data/tlg0562/tlg001/__cts__.xml"],
        "J. H. Leopold, M. Antoninus Imperator Ad se ipsum, Leipzig: Teubner 1908 (scans: archive.org mantoninusimpera00marcuoft; HathiTrust uc1.b3218103)",
        "grc"))
    out.append(perseus(
        "perseus-lat-seneca-gummere",
        "Seneca, Ad Lucilium Epistulae Morales, Latin text ed. R. M. Gummere (Loeb 1917–1925) — Perseus TEI",
        "latinLit", LATIN_SHA, LATIN_TREE,
        ["data/phi1017/phi015/phi1017.phi015.perseus-lat2.xml", "data/phi1017/phi015/__cts__.xml"],
        "R. M. Gummere, Seneca, Ad Lucilium Epistulae Morales, 3 vols, Loeb Classical Library, London: Heinemann / Cambridge MA: Harvard 1917–1925 (Latin text; based on Hense)",
        "la",
        extra_notes=["The printed Latin text of 1917–1925 is public domain in the US; Perseus' encoding is CC BY-SA 4.0."]))
    out.append(perseus(
        "perseus-lat-cicero-off-miller",
        "Cicero, De officiis, Latin text ed. W. Miller (Loeb 1913) — Perseus TEI",
        "latinLit", LATIN_SHA, LATIN_TREE,
        ["data/phi0474/phi055/phi0474.phi055.perseus-lat2.xml", "data/phi0474/phi055/__cts__.xml"],
        "Walter Miller, Cicero, De officiis, Loeb Classical Library, London: Heinemann / New York: Putnam 1913 (Perseus source: 1928 reprint; scan archive.org deofficiiswithen00ciceuoft)",
        "la"))
    out.append(perseus(
        "perseus-en-miller-cicero-off",
        "Walter Miller (tr.), Cicero, De officiis (Loeb 1913) — Perseus TEI",
        "latinLit", LATIN_SHA, LATIN_TREE,
        ["data/phi0474/phi055/phi0474.phi055.perseus-eng1.xml", "data/phi0474/phi055/phi0474.phi055.perseus-eng1.tracking.json"],
        "Walter Miller, Cicero, De officiis, with an English translation, Loeb Classical Library, London: Heinemann / New York: Putnam 1913",
        "en", translator="Walter Miller (1864–1949)",
        extra_notes=[
            "This file's teiHeader has no <availability> element; the repository-wide licence (license.md: CC BY-SA 4.0) applies. "
            "The translation (1913) is public domain in the US and, the translator having died in 1949, in life+70 countries since 2020.",
            "Perseus tracking file: migrated from texts/Classics/Cicero/opensource/cic.off_eng.xml (Perseus 2007.01.0048); epidoc_compliant false."]))
    out.append(wikisource(
        "ws-en-oldfather-epictetus",
        "W. A. Oldfather (tr.), Epictetus: The Discourses as reported by Arrian (Loeb 1925–1928) — English Wikisource transcription",
        ["Epictetus, the Discourses as reported by Arrian, the Manual, and Fragments",
         "Index:Discourses of Epictetus volume 1 Oldfather 1925.djvu",
         "Index:Discourses of Epictetus volume 2 Oldfather 1928.djvu"],
        ["wikisource-en/oldfather/", "wikisource-en/pages/Discourses_of_Epictetus"],
        "W. A. Oldfather, Epictetus. The Discourses as reported by Arrian, the Manual, and Fragments, 2 vols, Loeb Classical Library 131 and 218, "
        "Cambridge MA: Harvard / London: Heinemann; vol. 1 1925, vol. 2 1928 (scans on Wikisource: vol. 1 reprint of 1956, vol. 2 as in the index file)",
        "William Abbott Oldfather (1880–1945)",
        "pages carry {{translation license|original={{PD-old}}|translation={{PD-US|pubyear=1925/1928|deathyear=1945}}}}; the translator died in 1945, so the translation is also public domain in life+70 countries",
        extra_notes=["The Greek facing pages of the Loeb are not transcribed on Wikisource (ProofreadPage level 0, 'without text'); only the English pages were used."]))
    out.append(wikisource(
        "ws-en-gummere-seneca",
        "R. M. Gummere (tr.), Seneca, Moral letters to Lucilius (Loeb 1917–1925) — English Wikisource transcription",
        ["Moral letters to Lucilius",
         "Index:Ad Lucilium epistulae morales, volume 1.djvu",
         "Index:Ad Lucilium epistulae morales (IA adlucilium02sene).pdf",
         "Index:Ad Lucilium epistulae morales, volume 3.djvu"],
        ["wikisource-en/gummere/", "wikisource-en/pages/Ad_Lucilium"],
        "R. M. Gummere, Seneca, Ad Lucilium Epistulae Morales, with an English translation, 3 vols, Loeb Classical Library 75–77, "
        "London: Heinemann / New York: Putnam 1917, 1920, 1925",
        "Richard Mott Gummere (1883–1969)",
        "the work page carries {{PD/US|1969}}: public domain in the US (published 1917–1925); NOT yet public domain in life+70 countries (translator died 1969, so until 2040)",
        extra_notes=["Licence caveat: the translation is public domain in the US and in life+50 countries, but not in the EU/UK until 2040. See the acquisition report §6."]))
    lg = log()
    rel = "gutenberg/15877-8.txt"
    out.append({
        "id": "pg-en-long-marcus",
        "title": "George Long (tr.), The Thoughts of the Emperor Marcus Aurelius Antoninus — Project Gutenberg eBook #15877",
        "urls": ["https://www.gutenberg.org/ebooks/15877", "https://gutenberg.pglaf.org/1/5/8/7/15877/15877-8.txt"],
        "retrieved_at": lg[rel]["retrieved_at"][:10],
        "version": "Project Gutenberg eBook #15877, release date 2005-05-22 (file dated 2020-12-14 on the PGLAF mirror)",
        "sha256": {"15877-8.txt": sha256_file(rel)},
        "edition": "George Long's translation (first ed. London: Bell and Daldy 1862), with his Biographical Sketch, Philosophy and Index of Terms; "
                   "the printing used by the Project Gutenberg volunteers is not named in the eBook",
        "translator": "George Long (1800–1879)", "language": "en",
        "license": "Public domain (translator died 1879); Project Gutenberg eBook — the Project Gutenberg License restricts only the use of the PG trademark, whose header/footer are not reproduced",
        "license_url": "https://www.gutenberg.org/policy/license.html",
        "redistributable": "yes",
        "attribution": "George Long (translation); produced by Juliet Sutherland, Turgut Dincer, Leonard Johnson and the Online Distributed Proofreading Team (Project Gutenberg)",
        "notes": ["Downloaded from the PGLAF mirror (gutenberg.org asks automated clients to use mirrors; www.gutenberg.org returned 503 to this client). "
                  "File is ISO-8859-1 text with CRLF line ends; decoded as Latin-1. Greek words in Long's notes are transliterated by the eBook as [Greek: …]."],
    })
    return out
