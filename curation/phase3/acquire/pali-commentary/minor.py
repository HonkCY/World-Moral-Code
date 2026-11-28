"""Units for Paramatthajotikā I–II, Dhammapada-aṭṭhakathā, Kaṅkhāvitaraṇī and Visuddhimagga 1–2.

Each function returns Units whose `key` is the group id without the 'pli-att.' /
'pli-vism.' prefix and whose `on` lists the commented groups (without 'pli.')."""

from __future__ import annotations

import re
from pathlib import Path

import cscd
from units import Unit

HEADING_RENDS = {"subhead", "subsubhead", "chapter", "title", "book", "nikaya"}
NUM = re.compile(r"^(\d+)(?:\s*[-–]\s*(\d+))?(?:-(\d+))?(?:\s*…\s*[Pp]e\s*…\s*(\d+))?\.\s*(.*)$")


def head_numbers(text: str) -> tuple[int, int] | None:
    """'5. X' → (5, 5); '3-4. X' → (3, 4); '7-8-9. X' → (7, 9); '15…Pe…20. x' → (15, 20)."""
    m = NUM.match(text)
    if not m:
        return None
    nums = [int(g) for g in m.groups()[:4] if g]
    return nums[0], nums[-1]


def _lines(path: Path):
    return cscd.to_lines(cscd.parse_book(path), HEADING_RENDS)


def _attach_leading(units: list[Unit], pending: list) -> list:
    """Headings collected before a unit head belong to that unit."""
    out = list(pending)
    pending.clear()
    return out


# --------------------------------------------------------------- Khuddakapāṭha
def khp_units(path: Path) -> list[Unit]:
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    book = "Khuddakapāṭha-aṭṭhakathā"
    for ln in _lines(path):
        t = ln.text
        if ln.kind == "heading" and ln.first.rend == "chapter":
            if t == "Ganthārambhakathā":
                cur = Unit("intro", t, [book], key="kp.intro")
            else:
                k = head_numbers(t)[0]
                cur = Unit("sutta", t, [book], key=f"kp{k}", on=[f"kp{k}"])
            cur.lines = _attach_leading(units, pending)
            units.append(cur)
        elif ln.kind == "heading" and t == "Nigamanakathā":
            cur = Unit("nigamana", t, [book], key="kp.nigamana")
            cur.lines = _attach_leading(units, pending)
            units.append(cur)
        elif cur is None:
            pending.append(ln)
            continue
        cur.lines.append(ln)
    return units


# ------------------------------------------------------------------ Dhammapada
DHP_VAGGAS = [(1, 20), (21, 32), (33, 43), (44, 59), (60, 75), (76, 89), (90, 99), (100, 115),
              (116, 128), (129, 145), (146, 156), (157, 166), (167, 178), (179, 196), (197, 208),
              (209, 220), (221, 234), (235, 255), (256, 272), (273, 289), (290, 305), (306, 319),
              (320, 333), (334, 359), (360, 382), (383, 423)]


def dhp_vagga_uid(verse: int) -> str:
    for a, b in DHP_VAGGAS:
        if a <= verse <= b:
            return f"dhp{a}-{b}"
    raise ValueError(verse)


def dhp_units(path: Path) -> list[Unit]:
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    ctx = ["Dhammapada-aṭṭhakathā"]
    for ln in _lines(path):
        t = ln.text
        if ln.kind == "heading" and ln.first.rend == "chapter":        # vagga
            ctx = ["Dhammapada-aṭṭhakathā", t]
            pending.append(ln)
            continue
        if ln.kind == "heading" and ln.first.rend == "subhead":
            if t == "Ganthārambhakathā":
                cur = Unit("intro", t, list(ctx), key="dhp.intro")
            elif t == "Nigamanakathā":
                cur = Unit("nigamana", t, list(ctx), key="dhp.nigamana")
            elif head_numbers(t):
                cur = Unit("story", t, list(ctx))
            else:
                raise ValueError(f"unexpected Dhp-a subhead {t!r}")
            cur.lines = _attach_leading(units, pending)
            units.append(cur)
        elif ln.kind == "heading" and ln.first.rend in ("book", "title", "nikaya"):
            pending.append(ln)          # volume restart lines go with the next story
            continue
        elif cur is None:
            pending.append(ln)
            continue
        cur.lines.append(ln)
    if pending:
        units[-1].lines += pending
    # verses of each story = its numbered lines; key = dhp<first>[-<last>]
    for u in units:
        if u.kind != "story":
            continue
        verses = []
        for ln in u.lines:
            if ln.n:
                a, b = head_numbers(ln.n + ". x") or (None, None)
                verses += list(range(a, b + 1))
        if not verses:
            raise ValueError(f"Dhp-a story without verse numbers: {u.heading}")
        lo, hi = min(verses), max(verses)
        vagga = head_numbers(u.context[-1])[0]
        story = head_numbers(u.heading)[0]
        u.key = f"dhp.{vagga:02d}.{story:02d}"      # vagga . story (CSCD numbering = Burlingame's)
        u.on = sorted({dhp_vagga_uid(v) for v in verses}, key=lambda s: int(re.search(r"\d+", s).group()))
        u.verses = (lo, hi)
    return units


# ------------------------------------------------------------------ Suttanipāta
SNP_SPECIAL = {"Vatthugāthāvaṇṇanā": "snp5.1", "Pārāyanatthutigāthāvaṇṇanā": "snp5.18",
               "Pārāyanānugītigāthāvaṇṇanā": "snp5.19"}


def snp_units(path: Path) -> list[Unit]:
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    vagga = 0
    ctx = ["Suttanipāta-aṭṭhakathā"]
    for ln in _lines(path):
        t = ln.text
        if ln.kind == "heading" and ln.first.rend == "chapter":
            vagga = head_numbers(t)[0]
            ctx = ["Suttanipāta-aṭṭhakathā", t]
            pending.append(ln)
            continue
        is_sutta = ln.kind == "heading" and ln.first.rend == "subhead" and (
            t in SNP_SPECIAL or t in ("Ganthārambhakathā", "Nigamanakathā") or
            (head_numbers(t) and t.endswith("vaṇṇanā")))
        if is_sutta:
            if t == "Ganthārambhakathā":
                cur = Unit("intro", t, list(ctx), key="snp.intro")
            elif t == "Nigamanakathā":
                cur = Unit("nigamana", t, list(ctx), key="snp.nigamana")
            elif t in SNP_SPECIAL:
                uid = SNP_SPECIAL[t]
                cur = Unit("sutta", t, list(ctx), key=uid, on=[uid])
            else:
                k = head_numbers(t)[0]
                uid = f"snp{vagga}.{k + 1}" if vagga == 5 else f"snp{vagga}.{k}"
                cur = Unit("sutta", t, list(ctx), key=uid, on=[uid])
            cur.lines = _attach_leading(units, pending) + [ln]
            units.append(cur)
            continue
        if ln.kind == "heading" and ln.first.rend in ("book", "title", "nikaya") and cur is not None \
                and cur.kind != "intro":
            pending.append(ln)          # volume restart ('Suttanipāta-aṭṭhakathā', '(Dutiyo bhāgo)')
            continue
        if cur is None:
            pending.append(ln)
            continue
        if pending:                     # restart lines followed by text: keep them in place
            cur.lines += pending
            pending.clear()
        cur.lines.append(ln)
    if pending:
        units[-1].lines += pending
    return units


# ------------------------------------------------------------- Kaṅkhāvitaraṇī
KANDA = {"Pārājikakaṇḍo": "pj", "Saṅghādisesakaṇḍo": "ss", "Aniyatakaṇḍo": "ay",
         "Nissaggiyakaṇḍo": "np", "Pācittiyakaṇḍo": "pc", "Pāṭidesanīyakaṇḍo": "pd",
         "Sekhiyakaṇḍo": "sk"}
# first rule number of each vagga (1-based vagga index) in the bhikkhu / bhikkhunī Pātimokkha
VAGGA_START = {("bu", "np"): [1, 11, 21], ("bu", "pc"): [1, 11, 21, 31, 41, 51, 61, 71, 83],
               ("bi", "pc"): [1, 11, 21, 31, 41, 51, 61, 71, 84]}


def kkh_units(path: Path) -> list[Unit]:
    """vin04t.nrf.xml holds the Dvemātikāpāḷi (both Pātimokkhas) followed by the
    Kaṅkhāvitaraṇī; only the latter is taken.  One unit per rule heading; on-ids use the
    bhikkhu (`vin.bu.*`) or bhikkhunī (`vin.bi.*`) Pātimokkha numbering."""
    lines = _lines(path)
    start = next(i for i, ln in enumerate(lines) if ln.text == "Kaṅkhāvitaraṇī-aṭṭhakathā")
    if lines[start - 1].text.startswith("Namo tassa"):
        start -= 1
    lines = lines[start:]
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    side, cls, vagga = "bu", None, 0
    side_t = kanda_t = sub_t = None

    def ctx() -> list[str]:
        return [c for c in ("Kaṅkhāvitaraṇī-aṭṭhakathā", side_t, kanda_t, sub_t) if c]

    def open_unit(kind, heading, key, on, ln):
        nonlocal cur
        cur = Unit(kind, heading, ctx(), key=key, on=on)
        cur.lines = list(pending) + [ln]
        pending.clear()
        units.append(cur)

    def rid(c: str, i: int) -> str:
        return f"vin.{side}.{c}{i:02d}"

    def rule_ids(a: int, b: int) -> list[str]:
        if (side, cls) in VAGGA_START and vagga:
            off = VAGGA_START[(side, cls)][vagga - 1] - 1
            a, b = a + off, b + off
        return [rid(cls, i) for i in range(a, b + 1)]

    def key_for(ids: list[str]) -> str:
        first, last = ids[0].split(".")[-1], ids[-1].split(".")[-1]
        tail = first if first == last else f"{first}-{re.sub(r'^[a-z]+', '', last)}"
        return f"kkh.{'' if side == 'bu' else 'bi.'}{tail}"

    for ln in lines:
        t = ln.text
        r = ln.first.rend
        if ln.kind == "heading":
            if t == "Ganthārambhakathā":
                open_unit("intro", t, "kkh.intro", [], ln)
                continue
            if t == "Nidānavaṇṇanā":
                open_unit("nidana", t, "kkh.nidana", [], ln)
                continue
            if t == "Bhikkhunīpātimokkhavaṇṇanā":
                side, cls, vagga = "bi", None, 0
                side_t, kanda_t, sub_t = t, None, None
                pending.append(ln)
                continue
            if r == "chapter" and t in KANDA:
                cls, vagga = KANDA[t], 0
                kanda_t, sub_t = t, None
                pending.append(ln)
                continue
            if r == "title":
                hn = head_numbers(t)
                vagga = hn[0] if hn and hn[0] == hn[1] else None
                sub_t = t
                pending.append(ln)
                continue
            if r == "subhead":
                hn = head_numbers(t)
                ids = None
                if t == "Nigamanavaṇṇanā" and cls == "ss":
                    open_unit("rule", t, f"kkh.{'' if side == 'bu' else 'bi.'}ss-nigamana", [], ln)
                    continue
                if t == "Nigamanakathā":
                    open_unit("nigamana", t, "kkh.nigamana", [], ln)
                    continue
                if t == "Adhikaraṇasamathavaṇṇanā":
                    ids = [rid("as", i) for i in range(1, 8)]
                elif t == "Musāvādādisikkhāpadavaṇṇanā" and side == "bi":     # shared pc 97–166
                    ids = [rid("pc", i) for i in range(97, 167)]
                elif side == "bi" and "Parimaṇḍalādi" in t:                   # all 75 sekhiyas
                    ids = [rid("sk", i) for i in range(1, 76)]
                elif hn and cls:
                    if side == "bi" and cls == "pd" and hn == (2, 2):          # Telaviññāpanādi = pd 2–8
                        ids = [rid("pd", i) for i in range(2, 9)]
                    elif side == "bi" and cls == "ss" and hn == (14, 14):      # Saṅghabhedakādi = ss 14–17
                        ids = [rid("ss", i) for i in range(14, 18)]
                    else:
                        ids = rule_ids(*hn)
                if ids:
                    open_unit("rule", t, key_for(ids), ids, ln)
                    continue
        if cur is None:
            pending.append(ln)
            continue
        if pending:
            cur.lines += pending
            pending.clear()
        cur.lines.append(ln)
    if pending:
        units[-1].lines += pending
    return units


# ---------------------------------------------------------------- Visuddhimagga
def vism_units(path: Path) -> list[Unit]:
    """Nidānādikathā + chapters 1 (Sīlaniddesa) and 2 (Dhutaṅganiddesa), one unit per section."""
    lines = _lines(path)
    end = next(i for i, ln in enumerate(lines)
               if ln.kind == "heading" and ln.first.rend == "chapter" and ln.text.startswith("3. "))
    lines = lines[:end]
    units: list[Unit] = []
    pending: list = []
    cur: Unit | None = None
    chap, sec = 1, 0
    ctx = ["Visuddhimagga"]
    for ln in lines:
        t = ln.text
        if ln.kind == "heading" and ln.first.rend == "subsubhead" and t == "Nidānādikathā":
            cur = Unit("section", t, list(ctx), key="01.00")
            cur.lines = pending + [ln]
            pending = []
            units.append(cur)
            continue
        if ln.kind == "heading" and ln.first.rend == "chapter":
            chap, sec = head_numbers(t)[0], 0
            ctx = ["Visuddhimagga", t]
            pending.append(ln)
            continue
        if ln.kind == "heading" and ln.first.rend == "subhead" and cur is not None:
            sec += 1
            cur = Unit("section", t, list(ctx), key=f"{chap:02d}.{sec:02d}")
            cur.lines = pending + [ln]
            pending = []
            units.append(cur)
            continue
        if cur is None:
            pending.append(ln)
            continue
        if pending:
            cur.lines += pending
            pending = []
        cur.lines.append(ln)
    if pending:
        units[-1].lines += pending
    return units
