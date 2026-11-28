"""Bhagavad Gītā: GRETIL Sanskrit (BORI critical edition, 700 verses) + K. T. Telang (SBE 8).

Segments are groups of 3-8 verses at topical breaks (a few short speaker units are merged
into a neighbouring group).  Sanskrit is line-aligned (one line per verse; the speaker formula
'X uvāca' that the edition attaches to a verse number is a line of its own with ref '<ch>.<v>u').
Telang's translation is continuous prose without verse numbers, so it is given per segment as a
separate text: the chapter text is cut at the first words of each group, listed below.  Where one
of Telang's sentences translates the end of one verse together with the beginning of the next,
the cut is made at the nearest sentence boundary (noted per segment when it matters).
"""

from __future__ import annotations

import common as C
import gita_src as G

# chapter -> [(first verse of group, first words of the group in Telang's translation)]
GROUPS: dict[int, list[tuple[int, str]]] = {
    1: [(1, "Dhritarâshtra said What did my"), (4, "In it are heroes"),
        (12, "Then his powerful grandsire"), (20, "Then seeing (the people of ) Dhritarâshtra's party"),
        (24, "Sañgaya said: Thus addressed by Gudâkesa"), (28, "Arguna said: Seeing these kinsmen"),
        (36, "What joy shall be ours"), (40, "On the extinction of a family"),
        (45, "Alas! we are engaged")],
    2: [(1, "Sañgaya said: To him, who was thus overcome"), (4, "Arguna said: How, O destroyer of Madhu!"),
        (11, "The Deity said: You have grieved"), (16, "There is no existence for that which is unreal"),
        (22, "As a man, casting off old clothes"), (26, "But even if you think that it is constantly born"),
        (31, "Having regard to your own duty also"), (39, "The knowledge here declared to you"),
        (42, "The state of mind consisting in firm understanding regarding steady contemplation"),
        (47, "Your business is with action alone"), (51, "The wise who have obtained devotion"),
        (54, "Arguna said: What are the characteristics"), (59, "Objects of sense draw back"),
        (64, "But the self-restrained man who moves among objects"), (69, "The self-restrained man is awake")],
    3: [(1, "Arguna said: If, O Ganârdana!"), (4, "A man does not attain freedom from action"),
        (9, "This world is fettered by all action"), (14, "From food are born (all) creatures"),
        (17, "But the man who is attached to his self only"), (20, "By action alone, did Ganaka"),
        (27, "He whose mind is deluded by egoism"), (30, "Dedicating all actions to me"),
        (33, "Even a man of knowledge acts consonantly"), (36, "Arguna said: But by whom"),
        (40, "The senses, the mind, and the understanding are said")],
    4: [(1, "The Deity said: This everlasting"), (4, "Arguna said: Later is your birth"),
        (9, "Whoever truly knows thus my divine birth"), (13, "The fourfold division of castes"),
        (16, "Even sages are confused"), (19, "The wise call him learned"),
        (24, "Brahman is the oblation"), (28, "Others perform the sacrifice of wealth"),
        (33, "The sacrifice of knowledge, O terror"), (38, "For there is in this world no means of sanctification")],
    5: [(1, "Arguna said: O Krishna! you praise renunciation"), (7, "He who is possessed of devotion, whose self is pure"),
        (13, "The self-restrained, embodied (self)"), (18, "The wise look upon a Brâhmana"),
        (22, "For the enjoyments born of contact"), (27, "The sage who excludes (from his mind)")],
    6: [(1, "The Deity said: He who, regardless of the fruit"), (5, "(A man) should elevate his self"),
        (10, "A devotee should constantly devote his self to abstraction"), (16, "Devotion is not his, O Arguna!"),
        (20, "That (mental condition), in which"), (24, "Abandoning, without exception, all desires"),
        (29, "He who has devoted his self to abstraction, by devotion"), (33, "Arguna said: I cannot see"),
        (37, "Arguna said: What is the end of him"), (40, "The Deity said: O son of Prithâ! neither in this world")],
    7: [(1, "The Deity said: O son of Prithâ! now hear"), (4, "Earth, water, fire, air, space"),
        (8, "I am the taste in water"), (13, "The whole universe deluded by these three"),
        (16, "But, O Arguna! doers of good (acts)"), (20, "Those who are deprived of knowledge by various desires"),
        (24, "The undiscerning ones"), (27, "All beings, O terror of (your) foes!")],
    8: [(1, "Arguna said: What is that Brahman"), (5, "And he who leaves this body and departs"),
        (9, "He who, possessed of reverence (for the supreme Being)"),
        (14, "To the devotee who constantly practises abstraction"), (17, "Those who know a day of Brahman"),
        (23, "I will state the times")],
    9: [(1, "Now I will speak to you, who are not given"), (4, "This whole universe is pervaded by me"),
        (7, "At the expiration of a Kalpa"), (11, "Deluded people of vain hopes"), (16, "I am the Kratu"),
        (20, "Those who know the three (branches of) knowledge"),
        (23, "Even those, O son of Kuntî! who being devotees of other divinities"),
        (26, "Whoever with devotion offers me leaf"), (30, "Even if a very ill-conducted man")],
    10: [(1, "Yet again, O you of mighty arms!"), (4, "Intelligence, knowledge, freedom from delusion"),
         (8, "The wise, full of love, worship me"), (12, "Arguna said: You are the supreme Brahman"),
         (19, "The Deity said: Well then, O best of Kauravas!"), (25, "I am Bhrigu among the great sages"),
         (32, "Of created things I am the beginning"), (39, "And, O Arguna! I am also that which is the seed")],
    11: [(1, "Arguna said: In consequence of the excellent"), (5, "The Deity said: In hundreds and in thousands"),
         (9, "Sañgaya said Having spoken thus, O king!"), (15, "Arguna said: O god! I see within your body"),
         (21, "For here these groups of gods are entering into you"), (26, "And all these sons of Dhritarâshtra"),
         (32, "The Deity said: I am death"), (35, "Sañgaya said: Hearing these words of Kesava"),
         (41, "Whatever I have said contemptuously"), (47, "The Deity said: O Arguna! being pleased"),
         (51, "Arguna said: O Ganardana! seeing this mild")],
    12: [(1, "Arguna said: Of the worshippers"), (6, "As to those, however, O son of Prithâ!"),
         (9, "But if you are unable to fix your mind steadily"), (13, "That devotee of mine, who hates no being"),
         (17, "He who is full of devotion to me, who feels no joy")],
    13: [(1, "The Deity said: This body, O son of Kuntî!"), (5, "The great elements, egoism"),
         (12, "I will declare that which is the object of knowledge"), (19, "Know nature and spirit both"),
         (24, "Some by concentration see the self"), (29, "He sees (truly), who sees (all) actions")],
    14: [(1, "The Deity said: Again I will declare"), (5, "Goodness, passion, darkness, these qualities"),
         (10, "Passion and darkness being repressed"), (14, "When an embodied (self) encounters death"),
         (21, "Arguna said: What are the characteristics, O lord!")],
    15: [(1, "The Deity said: They say the inexhaustible Asvattha"), (7, "An eternal portion of me it is"),
         (12, "Know that glory (to be) mine"), (16, "There are these two beings in the world")],
    16: [(1, "Freedom from fear, purity of heart"), (6, "(There are) two classes of created beings"),
         (11, "Indulging in boundless thoughts"), (17, "Honoured (only) by themselves"),
         (21, "Threefold is this way, to hell")],
    17: [(1, "Arguna said: What is the state of those"), (7, "The food also, which is liked by all"),
         (11, "That sacrifice is good which"), (14, "Paying reverence to gods"),
         (20, "That gift is said (to be) good"), (23, "Om, Tad, and Sat")],
    18: [(1, "Arguna said: O you of mighty arms! O Hrishîkesa!"), (4, "As to that abandonment, O best"),
         (7, "The renunciation of prescribed action is not proper"),
         (13, "Learn from me, O you of mighty arms! these five causes"),
         (18, "Knowledge, the object of knowledge, the knower"), (23, "That action is called good"),
         (29, "Now hear, O Dhanañgaya! the threefold division"),
         (36, "Now, O chief of the descendants of Bharata! bear from me"),
         (41, "The duties of Brâhmanas, Kshatriyas, and Vaisyas"),
         (45, "(Every) man intent on his own respective duties"),
         (50, "Learn from me, only in brief, O son of Kuntî!"),
         (56, "Even performing all actions, always depending on me"),
         (63, "Thus have I declared to you the knowledge more mysterious"),
         (67, "This you should never declare"), (73, "Arguna said: Destroyed is my delusion")],
}

# Groups whose English begins or ends with a sentence that also renders part of a verse of the
# neighbouring group (Telang's sentences do not always end at a verse boundary).
BOUNDARY_NOTES = {
    (1, 24): "The last sentence ('And seeing all those kinsmen ... spake thus despondingly.') renders 1.27cd-28ab; "
             "1.28cd begins the next group.",
    (2, 42): "Telang renders 2.42-44 as one sentence, beginning with 2.44 ('The state of mind ... does not belong "
             "to those ...').",
    (8, 9): "Telang renders 8.9-10 as one sentence.",
    (9, 11): "Telang renders 9.11-12 as one sentence.",
}

ZH_NUM = "〇一二三四五六七八九"


def build() -> tuple[list[dict], dict]:
    sa = G.sanskrit()
    if sum(len(v) for v in sa.values()) != 700 or sorted(sa) != list(range(1, 19)):
        raise ValueError("Bhagavad Gītā: expected 18 chapters / 700 verses")
    segs: list[dict] = []
    stats = {"verses": 0, "groups": 0, "speaker_lines": 0, "en_chars": 0}
    for ch in range(1, 19):
        heads = G.telang_heads(ch)
        if not any(h.startswith("CHAPTER ") for h in heads):
            raise ValueError(f"Telang page for chapter {ch}: {heads}")
        en = G.telang(ch)
        groups = GROUPS[ch]
        verses = {r["v"]: r for r in sa[ch]}
        nv = len(sa[ch])
        cuts = []
        pos = 0
        for i, (v0, phrase) in enumerate(groups):
            k = en.find(phrase)
            if k < 0 or en.find(phrase, k + 1) >= 0:
                raise ValueError(f"Gītā {ch}.{v0}: phrase not found exactly once: {phrase!r}")
            if i == 0 and k != 0:
                raise ValueError(f"Gītā {ch}: first group does not start the chapter text")
            if k < pos:
                raise ValueError(f"Gītā {ch}.{v0}: phrase out of order")
            cuts.append(k)
            pos = k
        cuts.append(len(en))
        for i, (v0, _) in enumerate(groups):
            v1 = groups[i + 1][0] - 1 if i + 1 < len(groups) else nv
            if not 2 <= v1 - v0 + 1 <= 8:
                raise ValueError(f"Gītā {ch}.{v0}-{v1}: group size {v1 - v0 + 1}")
            text_en = en[cuts[i]:cuts[i + 1]].strip()
            lines = []
            for v in range(v0, v1 + 1):
                r = verses[v]
                if r["speaker"]:
                    lines.append({"ref": f"{ch}.{v}u", "o": r["speaker"]})
                    stats["speaker_lines"] += 1
                lines.append({"ref": f"{ch}.{v}", "o": r["text"]})
            m0, m1 = verses[v0]["mbh"], verses[v1]["mbh"]
            seg = {
                "id": f"gita.{ch:02d}.{v0:02d}-{v1:02d}",
                "work": "gita",
                "label": f"Bhagavad Gītā {ch}.{v0}–{v1}",
                "label_zh": f"《薄伽梵歌》第 {ch} 章第 {v0}–{v1} 頌",
                "tradition": "hinduism",
                "system": "hinduism",
                "locators": {"conventional": f"BhG {ch}.{v0}–{v1}",
                             "mbh_critical": f"MBh {m0}–{m1.split('.')[-1]}" if m0.rsplit('.', 1)[0] == m1.rsplit('.', 1)[0]
                             else f"MBh {m0}–{m1}",
                             "telang_sbe8": f"Chapter {roman(ch)}"},
                "group": f"gita.{ch:02d}",
                "context": ["Mahābhārata 6 (Bhīṣmaparvan)", "Bhagavad Gītā", f"Adhyāya {ch}"],
                "line_meta": {"o": {"role": "original", "lang": "sa", "source_id": "gretil-bhagavadgita"}},
                "lines": lines,
                "texts": [{"role": "translation", "lang": "en", "source_id": "st-telang-sbe08", "text": text_en}],
            }
            note = BOUNDARY_NOTES.get((ch, v0))
            if note:
                seg["notes"] = [note]
            segs.append(seg)
            stats["verses"] += v1 - v0 + 1
            stats["groups"] += 1
            stats["en_chars"] += len(text_en)
    if stats["verses"] != 700:
        raise ValueError(f"Gītā verses covered: {stats['verses']}")
    return segs, stats


def roman(n: int) -> str:
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out
