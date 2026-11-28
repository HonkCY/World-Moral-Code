"""Vidura-nīti (Mahābhārata 5.33-40, Prajāgaraparvan): GRETIL BORI text + K. M. Ganguli.

Segments are groups of <= 15 verses of the critical edition (CE) within one adhyāya, cut at changes
of topic or speaker.  Sanskrit: one line per CE verse (speaker formula as its own line, ref '…u');
passages of the critical apparatus that the e-text interleaves are kept as separate lines with
refs '<adhy>.<after>*<no>' (star passage) or '<adhy>.<after>@<no>' (Appendix I passage).
Ganguli translated the vulgate; his section numbers XXXIII-XL coincide with the CE adhyāyas but
he gives no verse numbers.  His text is cut at the first words of each group (table below).
"""

from __future__ import annotations

import common as C
import vidura_src as V

EN_PAGES = V.EN_PAGES

# adhyāya -> [(first CE verse of the group, first words of the group in Ganguli's section | None)]
# None: Ganguli has no translation of these verses (absent from the text he translated).
GROUPS: dict[int, list[tuple[int, str | None]]] = {
    33: [(1, "\"Vaisampayana said, 'King Dhritarashtra endued"), (16, "Vidura replied, 'King (Yudhishthira), graced"),
         (30, "He, on the other hand, who is ignorant of scripture"), (40, "Who, again, is more heartless than he"),
         (49, "Even as a serpent devoureth animals"),
         (55, "O bull of the Bharata race, persons versed in the Vedas"),
         (62, "O bull of the Bharata race, these five fires"), (73, "A king should renounce these seven faults"),
         (84, "In this connection is cited the old story"), (94, "He who exulteth not at his own happiness")],
    34: [(1, "\"Dhritarashtra said, 'Tell me what may be done"), (12, None), (20, None), (30, None), (39, None),
         (52, "As the stars are affected by the planets"), (63, "Desire and anger, O king, break through wisdom"),
         (73, "To control speech, O king, is said")],
    35: [(1, "\"Dhritarashtra said, 'O thou of great intelligence, tell me again"),
         (5, "In this connection is cited an old story about the conversation between Virochana"),
         (9, "Virochana said, 'O amiable and timid girl"),
         (16, "Sudhanwan said, 'Having wagered our lives"),
         (24, "Sudhanwan said, 'The person that misuseth his tongue"),
         (28, "Prahlada said, 'Angiras is superior to myself"),
         (32, "\"Vidura continued, 'For these reasons, O king of kings"),
         (39, "One that setteth fire to a dwelling house"),
         (44, "Prosperity taketh its birth in good deeds"),
         (49, "That is no assembly where there are no old men"),
         (54, "He that is envious, he that injureth others deeply"),
         (59, "The wise prize that food which is easily digested")],
    36: [(1, "\"Vidura said, 'In this connection is cited the old story of the discourse"),
         (5, "One should not return the slanders"), (13, "A man becometh exactly like him"),
         (22, "\"Dhritarashtra said, 'The gods, they that regard both virtue"),
         (34, "As the Sandal tree, O king"), (42, "Sorrow killeth beauty"),
         (47, "\"Dhritarashtra said, 'King Yudhishthira who is like a flame"),
         (56, "As milk is possible in kine"), (65, "O king, without wealth no good quality")],
    37: [(1, "\"Vidura said, 'O son of Vichitravirya, Manu"),
         (8, "\"Dhritarashtra said, 'Man hath been spoken of"), (14, "'They are abundant, O king"),
         (20, "That master, O sire, who doth not give vent"), (29, "He that performeth ablutions winneth these ten"),
         (38, "'Behold the evils of a rupture"), (44, "He that desires the highest success in all matters"),
         (52, "Having provoked the hostility of a person")],
    38: [(1, "\"Vidura said, 'The heart of a young man"), (8, "Having wronged an intelligent person"),
         (15, "That king whose counsels cannot be known"), (24, "The king should be content with the name"),
         (34, "He that is without deceitfulness, he that is active")],
    39: [(1, "\"Dhritarashtra said, 'Man is not the disposer"), (7, "\"Dhritarashtra said, 'All that you sayest"),
         (15, "He that helpeth his poor and wretched"), (24, "O king, be thou, O giver of honours"),
         (31, "Reflecting on the well-spoken words of the wise"),
         (39, "Humility, love of all creatures, forgiveness"), (49, "The man that is humble, and who from humility"),
         (58, "Anger must be conquered by forgiveness")],
    40: [(1, "\"Vidura said, 'Worshipped by the good"), (8, "Let goats, brass, silver"),
         (13, "Behold, illustrious and mighty kings"), (19, "O Bharata, the soul is spoken of as a river"),
         (24, "Having studied the Vedas, poured libations")],
}

ROMAN = {33: "XXXIII", 34: "XXXIV", 35: "XXXV", 36: "XXXVI", 37: "XXXVII", 38: "XXXVIII", 39: "XXXIX", 40: "XL"}

UNITIZATION_ZH = ("依批判版（BORI）第 33–40 章分段，每章再依話題或說話者轉換切成不超過 15 頌的單位；梵文每頌一行"
                  "（「某某說」另成一行，ref 以 u 結尾），電子本夾在正文間的校勘記補充段落（星號段 *、附錄段 @）"
                  "另成一行並標明；Ganguli 英譯（據通行本，無頌號）依各單位起首文字切出、作為整段譯文附上。")
SCOPE_ZH = ("批判版第 5 篇第 33–40 章全部 530 頌（另有 49 個說話者行，以及電子本所附的 77 個星號段〔199 行〕與 1 個"
            "附錄段）；Ganguli 英譯第 XXXIII–XL 節全文均已分配到各單位。")
TRANSLATION_NOTE_ZH = ("英譯為 K. M. Ganguli（1883–1896，公有領域），據加爾各答／孟買通行本翻譯，不是批判版：通行本"
                       "多出的頌（多半即批判版校勘記中的星號段）也在英譯中；批判版第 34 章第 12–51 頌在 Ganguli "
                       "譯本中沒有對應文字，這 4 個單位只有梵文。英譯各單位的起訖按內容對應到批判版頌段，但不保證逐句"
                       "對齊。中文由整理者依梵文與英譯轉述。")
NOTES = [
    "Sanskrit: GRETIL mbh_05_u.htm (BORI critical edition e-text of M. Tokunaga et al., revised by J. Smith), "
    "adhyāyas 5.33-5.40. One line per CE verse: the pāda-pair lines of the file joined with a space; the "
    "speaker line ('vidura uvāca' etc., bare verse number in the file) is a line of its own (ref '<a>.<v>u'). "
    "Where an apparatus passage is inserted inside a verse (after pāda b), the verse is split into two lines "
    "with refs '<a>.<v>ab' and '<a>.<v>cd'. No characters changed.",
    "Apparatus passages: the e-text includes, between the verses, the star (*) passages of the critical "
    "apparatus (found in some manuscripts, printed by the CE at the foot of the page) and one Appendix I passage "
    "(@001, after 39.31d). They are NOT part of the constituted text; they are kept, as separate lines with refs "
    "'<a>.<after>*<no>' and '<a>.<after>@<no>', because Ganguli's vulgate-based translation contains much of "
    "this material. Claims should treat them as variant tradition.",
    "Numbering: segment ids and locators use the CE adhyāya.verse numbers; Ganguli's section numbers (XXXIII-XL) "
    "coincide with the CE adhyāyas, but he gives no verse numbers and the vulgate's verse numbers are not "
    "available from either source.",
    "Alignment: GROUPS in vidura.py gives, for each unit, the first CE verse and the first words of the "
    "corresponding passage in Ganguli's section (each phrase must occur exactly once); the English runs to the "
    "next unit's first words. Ganguli's order follows the vulgate, so inside a unit the order of maxims can "
    "differ from the CE; vulgate-only maxims stay in the unit in which Ganguli prints them. CE 34.12-51 (four "
    "units) has no counterpart in Ganguli's translation.",
]


def _verse_ref(a: int, u: dict, split: bool) -> str:
    if not split:
        return f"{a}.{u['v']}"
    half = {"a": "ab", "c": "cd", "e": "ef"}
    return f"{a}.{u['v']}{''.join(half.get(p, p) for p in u['padas'])}"


def build() -> tuple[list[dict], dict]:
    sa = V.sanskrit()
    segs: list[dict] = []
    stats = {"verses": 0, "speaker_lines": 0, "star_lines": 0, "appendix_lines": 0, "groups": 0,
             "groups_without_english": 0, "en_chars": 0}
    for a in range(33, 41):
        heads = V.ganguli_heads(a)
        if f"SECTION {ROMAN[a]}" not in heads:
            raise ValueError(f"Ganguli page for adhyāya {a}: {heads}")
        en = V.ganguli(a)
        groups = GROUPS[a]
        units = sa[a]
        verse_nums = sorted({u["v"] for u in units if u["kind"] == "verse"})
        if verse_nums != list(range(1, verse_nums[-1] + 1)):
            raise ValueError(f"adhyāya {a}: verse numbers not contiguous")
        # English cut points
        cuts: dict[int, int] = {}
        pos = -1
        for i, (v0, phrase) in enumerate(groups):
            if phrase is None:
                continue
            k = en.find(phrase)
            if k < 0 or en.find(phrase, k + 1) >= 0:
                raise ValueError(f"Vidura {a}.{v0}: phrase not found exactly once: {phrase!r}")
            if k <= pos:
                raise ValueError(f"Vidura {a}.{v0}: phrase out of order")
            if i == 0 and k != 0:
                raise ValueError(f"Vidura {a}: first unit does not start the section text")
            cuts[v0] = k
            pos = k
        starts = [v0 for v0, _ in groups]
        # split verses: which verse numbers occur in more than one verse unit
        count: dict[int, int] = {}
        for u in units:
            if u["kind"] == "verse" and u["text"]:
                count[u["v"]] = count.get(u["v"], 0) + 1
        # assign units to groups in text order
        buckets: dict[int, list[dict]] = {v0: [] for v0 in starts}
        cur = starts[0]
        for u in units:
            if u["kind"] == "verse" and u["v"] in buckets and u["v"] != cur and u["v"] > cur:
                cur = u["v"]
            buckets[cur].append(u)
        for i, (v0, phrase) in enumerate(groups):
            v1 = (starts[i + 1] - 1) if i + 1 < len(starts) else verse_nums[-1]
            if v1 - v0 + 1 > 15:
                raise ValueError(f"Vidura {a}.{v0}-{v1}: {v1 - v0 + 1} verses")
            lines = []
            has_app = False
            for u in buckets[v0]:
                if u["kind"] == "verse":
                    if u["speaker"]:
                        lines.append({"ref": f"{a}.{u['v']}u", "o": u["speaker"]})
                        stats["speaker_lines"] += 1
                    if u["text"]:
                        lines.append({"ref": _verse_ref(a, u, count.get(u["v"], 0) > 1), "o": u["text"]})
                else:
                    mark = "*" if u["kind"] == "star" else "@"
                    if u["text"]:
                        lines.append({"ref": f"{a}.{u['after']}{mark}{u['no']}", "o": u["text"]})
                        stats["star_lines" if mark == "*" else "appendix_lines"] += 1
                        has_app = True
            stats["verses"] += v1 - v0 + 1
            seg = {
                "id": f"vidura.{a}.{v0:03d}-{v1:03d}",
                "work": "vidura-niti",
                "label": f"Mahābhārata 5.{a}.{v0}–{v1} (Vidura-nīti)",
                "label_zh": f"《維杜羅治世箴言》（《摩訶婆羅多》第 5 篇第 {a} 章）第 {v0}–{v1} 頌",
                "tradition": "hinduism",
                "system": "hinduism",
                "locators": {"conventional": f"MBh 5.{a}.{v0}–{v1}", "bori_critical": f"5.{a}.{v0}–{v1}",
                             "ganguli": f"Udyoga Parva, Section {ROMAN[a]}" + ("" if phrase else " (no counterpart)")},
                "group": f"vidura.{a}",
                "context": ["Mahābhārata 5 (Udyogaparvan)", "Prajāgaraparvan (Vidura-nīti)", f"Adhyāya {a}"],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-mbh-udyoga"}},
                "lines": lines,
            }
            notes = []
            if phrase:
                nxt = [cuts[s] for s in starts[i + 1:] if s in cuts]
                end = nxt[0] if nxt else len(en)
                text_en = en[cuts[v0]:end].strip()
                seg["texts"] = [{"role": "translation", "lang": "en", "source_id": "st-ganguli-udyoga",
                                 "text": text_en}]
                stats["en_chars"] += len(text_en)
            else:
                stats["groups_without_english"] += 1
                notes.append("Ganguli's translation (vulgate text) has no counterpart for these verses; Sanskrit only.")
            if has_app:
                notes.append("Lines with '*' or '@' in the ref are passages of the critical apparatus (star passages / "
                             "Appendix I), not part of the constituted text.")
            if notes:
                seg["notes"] = notes
            segs.append(seg)
            stats["groups"] += 1
        # every Ganguli character assigned exactly once
        assigned = sorted(cuts.values())
        if assigned[0] != 0:
            raise ValueError(f"Vidura {a}: English before first unit")
    return segs, stats
