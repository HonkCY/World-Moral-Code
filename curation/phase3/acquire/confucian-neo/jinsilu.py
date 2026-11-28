"""《近思錄》: parse the punctuated zh.wikisource text, align it with the Siku (葉采集解) witness,
attach commentary layers and speaker attributions.  Pure functions over cached files."""
from __future__ import annotations

import difflib
import re
from pathlib import Path

from wtext import has_markup, plain, pull_refs, tokenize

JUAN_ZH = ["一", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二", "十三", "十四"]
# Topic names: 朱熹's own headings (as listed on the Wikisource index page) and 葉采's short names.
JUAN_TOPIC = ["道體", "為學大要", "格物窮理", "存養", "改過遷善克己復禮", "齊家之道", "出處進退辭受之義",
              "治國平天下之道", "制度", "君子處事之方", "教學之道", "改過及人心疵病", "異端之學", "聖賢氣象"]
JUAN_COUNT = [51, 111, 78, 70, 41, 22, 39, 25, 27, 64, 21, 33, 14, 26]          # 「凡…條」 notes
JUAN_EN = ["The substance of the Way", "The essentials of learning", "Extending knowledge (investigating things)",
           "Preserving the mind and nourishing the nature", "Correcting faults, self-mastery",
           "The way to regulate the family", "Serving and withdrawing, declining and accepting",
           "Governing the state and bringing peace", "Institutions", "The way the gentleman handles affairs",
           "Teaching and learning", "Admonitions (faults and defects of the mind)", "Heterodox teachings",
           "The disposition of sages and worthies"]

MAIN_PUNCT = set("，。、；：？！「」『』《》〈〉（）·…—　 \n\t“”‘’,.;:?!()")

# ------------------------------------------------------------------ main (punctuated) text
def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def parse_main_juan(raw: str) -> dict:
    """Split one 卷 page into heading, 葉采-style summary and numbered 條 (raw wikitext)."""
    body = raw[raw.index("}}", raw.index("{{header")) + 2:]
    pre, items, cur = [], [], None
    for line in body.split("\n"):
        if not line.strip():
            continue
        m = re.match(r"\s*(\d+)\s*、(.*)$", line)
        if m:
            cur = {"n": int(m.group(1)), "raw": [m.group(2)]}
            items.append(cur)
        elif cur is not None:
            cur["raw"].append(line)
        else:
            pre.append(line)
    return {"pre": pre, "items": items}


def fix_items(juan: int, items: list[dict]) -> tuple[list[dict], list[str]]:
    """Repair numbering defects of the transcription. Returns (items, notes)."""
    notes = []
    if juan == 1:
        out = []
        for it in items:
            raw = "\n".join(it["raw"])
            if it["n"] == 14 and "、在物爲理" in raw:
                k = raw.index("、在物爲理")
                out.append({"n": 14, "raw": [raw[:k]]})
                out.append({"n": 15, "raw": [raw[k + 1:]]})
                notes.append("卷一: the transcription numbers 1–14, 16–51; item 14 ends '…所以知其非性之罪也、在物爲理，處物爲義。'. "
                             "The Siku witness has 在物爲理，處物爲義 as a separate 條, so it is split off as 條 15 and the "
                             "stray '、' (left where the number 15 was lost) is dropped.")
            else:
                out.append(it)
        items = out
    nums = [it["n"] for it in items]
    if nums != list(range(1, len(items) + 1)):
        raise ValueError(f"卷{juan}: numbering still irregular: {nums}")
    return items, notes


def clean_item(raw_lines: list[str]) -> dict:
    """Clean one 條: text (paragraphs joined by \\n), small-type notes ({{*|…}}) with the text they
    follow, and <ref> notes."""
    paras_out, comm, after, refs = [], [], [], []
    for para in raw_lines:
        para = para.rstrip()
        text_parts = []
        for tok in tokenize(para):
            if tok[0] == "text":
                text_parts.append(tok[1])
            elif tok[1] == "*":
                note = plain(tok[2][0]).strip()
                if note:
                    comm.append(note)
                    after.append(plain(pull_refs("".join(paras_out) + "".join(text_parts))[0])[-10:])
            else:
                raise ValueError(f"unexpected template {tok[1]!r}")
        t, rs = pull_refs("".join(text_parts))
        refs += [(plain(a), plain(b)) for a, b in rs]
        t = plain(t).strip()
        if has_markup(t):
            raise ValueError(f"markup left: {t[:80]}")
        if t:
            paras_out.append(t)
    return {"text": "\n".join(paras_out), "small_notes": comm, "small_after": after, "refs": refs}


def norm_main(s: str) -> str:
    return "".join(ch for ch in s if ch not in MAIN_PUNCT)


# ------------------------------------------------------------------ Siku (葉采集解) witness
_HEAD = re.compile(r"^(欽定四庫全書|近思[録錄]卷[一二三四五六七八九十]+.*|葉采集解)$")
_TRAILER = re.compile(r"近思[録錄]卷[一二三四五六七八九十]+$")
WS = set("　 \t\n\r")


def render_siku_inline(s: str, chars_note: list) -> str:
    out = []
    for tok in tokenize(s):
        if tok[0] == "text":
            out.append(tok[1])
        elif tok[1] == "SKchar":
            chars_note.append(tok[2][0])
            out.append("〓")
        elif tok[1] in ("SK anchor", "YL"):
            out.append(render_siku_inline(tok[2][0], chars_note))
        else:
            raise ValueError(f"unexpected Siku template {tok[1]!r}")
    return "".join(out)


def _line_plain(line: str) -> str:
    out = []
    for tok in tokenize(line):
        if tok[0] == "text":
            out.append(tok[1])
        elif tok[1] != "SK notes":
            out.append(render_siku_inline("{{" + "|".join([tok[1]] + tok[2]) + "}}", []))
    return "".join(out).strip("　 ")


def parse_siku_juan(raw: str) -> dict:
    """Text stream (whitespace removed), notes [(pos, text)], line starts, title, summary."""
    body = raw[raw.index("<poem>") + 6:raw.index("</poem>")]
    lines = []
    for line in body.split("\n"):
        line = line.strip("　 \t\r")
        if not line or line.startswith("<子部"):
            continue
        if _HEAD.match(_line_plain(line)):
            continue
        lines.append(line)
    title, summary, lines = lines[0], lines[1], lines[2:]
    if not _line_plain(summary).startswith("此卷"):
        raise ValueError(f"unexpected Siku 卷 preamble: {title[:30]!r} / {summary[:30]!r}")
    chars: list[str] = []
    notes: list[tuple[int, str]] = []
    starts: list[int] = []
    skchars: list[tuple[int, str]] = []
    for li, line in enumerate(lines):
        if li == len(lines) - 1:
            # a trailing 「近思録卷X」 glued to the last line (卷十一)
            tail = _TRAILER.search(line)
            if tail:
                line = line[:tail.start()]
        starts.append(len(chars))
        for tok in tokenize(line):
            if tok[0] == "tpl" and tok[1] == "SK notes":
                codes: list = []
                notes.append((len(chars), render_siku_inline(tok[2][0], codes).strip()))
            else:
                codes = []
                txt = tok[1] if tok[0] == "text" else render_siku_inline("{{" + "|".join([tok[1]] + tok[2]) + "}}", codes)
                for c in codes:
                    skchars.append((len(chars), c))
                chars.extend(ch for ch in txt if ch not in WS)
    t = tokenize(title)
    return {"text": "".join(chars), "notes": notes, "line_starts": starts, "skchar": skchars,
            "title": "".join(x[1] for x in t if x[0] == "text").strip("　 "),
            "count_note": next((x[2][0] for x in t if x[0] == "tpl" and x[1] == "SK notes"), None),
            "summary": render_siku_inline(summary, [])}


# ------------------------------------------------------------------ alignment
VARIANTS = ("爲為 德徳 卻却 遠逺 內内 說説 脩修 無无 會㑹 己巳 別别 橫横 教敎 強强 蓋葢 陰隂 己已 寬寛 將将 絕絶 嘗甞 "
            "專専 高髙 既旣 弘𢎞 往徃 虛虚 曾曽 微㣲 達逹 默黙 慎愼 遊游 聽聴 僞偽 恒恆 久乆 跡迹 斷㫁 宮宫 饑飢 "
            "洒灑 蓋盖 胸胷 幾㡬 肯肻 粗麤 歷歴 關闗 濂濓 鑒鑑 邊邉 墻牆 靜静 每毎 晚晩 蘊藴 沒没 點㸃 悅悦 茲兹 "
            "纏纒 寧寜 奧奥 緣縁 冥㝠 增増 群羣 歷厯 荊荆 祿禄 稟禀 朕眹 概槩 腳脚 須湏 場塲 旨㫖 奇竒 脫脱 密宻 "
            "廩廪 隱隠 寇宼 貌貎 床牀 回囘 狹狭 迫廹 乘乗 兌兊 狀状 圖圗 遊逰 捨舎 並竝 濂廉 隨随 拔㧞 穀榖 歲歳 "
            "步歩 箇個 準凖 彥彦 庶庻 斵斲 潛濳 揔總 闊濶 策䇿 麄麤 已巳 修脩 吕呂 黄黃 刪删 兼㢠").split()
def _classes(pairs: list[str]) -> dict[str, str]:
    """Union the variant pairs; map every member to the smallest code point of its class."""
    parent: dict[str, str] = {}

    def find(x: str) -> str:
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for a, b in pairs:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)
    return {ch: find(ch) for ch in list(parent)}


VMAP = _classes([(p[0], p[1]) for p in VARIANTS] + [("惟", "唯")])


def vnorm(s: str) -> str:
    return "".join(VMAP.get(c, c) for c in s)


def align_juan(mains: list[str], siku: dict) -> list[tuple[int, int]]:
    """Map each 條 (normalised main text) to a span [b1, b2) of the Siku stream."""
    m = "".join(mains)
    s = siku["text"]
    starts, p = [], 0
    for x in mains:
        starts.append(p)
        p += len(x)
    ops = difflib.SequenceMatcher(None, vnorm(m), vnorm(s), autojunk=False).get_opcodes()
    lstarts = siku["line_starts"]

    def map_start(a: int) -> int:
        for tag, a1, a2, b1, b2 in ops:
            if tag == "insert" and a1 == a:
                ls = [x for x in lstarts if b1 <= x <= b2]
                if ls:
                    return ls[0]
                # Siku-only text at a 條 boundary: an attribution formula at its end opens the next
                # 條; anything else (e.g. an appended 又曰 passage) closes the previous one.
                att = re.search(rf"({_NAME_RE})先生(曰|云)$", s[b1:b2])
                return b1 + att.start() if att else b2
        for tag, a1, a2, b1, b2 in ops:
            if a1 <= a < a2:
                return b1 + (a - a1) if tag == "equal" else b1
        return len(s)

    bs = [0] + [map_start(a) for a in starts[1:]]
    spans = []
    for k in range(len(mains)):
        b1 = bs[k]
        b2 = bs[k + 1] if k + 1 < len(mains) else len(s)
        spans.append((b1, max(b1, b2)))
    return spans


def diff_notes(main_norm: str, siku_span: str, min_len: int = 4) -> list[str]:
    """Human-readable notes on differences between the two witnesses (after normalising common
    graphic variants): one note per longer difference, one summary note for short ones."""
    out, small = [], []
    a, b = vnorm(main_norm), vnorm(siku_span)
    for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal" or set(siku_span[b1:b2]) == {"〓"}:
            continue
        if max(a2 - a1, b2 - b1) < min_len:
            small.append(f"{main_norm[a1:a2] or '∅'}→{siku_span[b1:b2] or '∅'}")
            continue
        if tag == "insert":
            out.append(f"Siku witness has text not in the punctuated text: 「{siku_span[b1:b2]}」")
        elif tag == "delete":
            out.append(f"Punctuated text has text not in the Siku witness: 「{main_norm[a1:a2]}」")
        else:
            out.append(f"Witnesses differ: punctuated 「{main_norm[a1:a2]}」 / Siku 「{siku_span[b1:b2]}」")
    if small:
        out.append("Short differences, punctuated text → Siku witness (∅ = absent): " + "; ".join(small))
    return out


# ------------------------------------------------------------------ speakers
SPEAKER_NAMES = {"周敦頤": "周敦頤（濂溪）", "程顥": "程顥（明道）", "程頤": "程頤（伊川）", "張載": "張載（橫渠）"}
_MASTER = {"濂溪": "周敦頤", "濓溪": "周敦頤", "廉溪": "周敦頤", "明道": "程顥", "伊川": "程頤",
           "橫渠": "張載", "横渠": "張載", "正叔": "程頤"}
_REPORTER = {"謝顯道": "謝良佐", "劉安禮": "劉立之", "侯師聖": "侯仲良", "邢和叔": "邢恕", "呂與叔": "呂大臨"}
_NAME_RE = "濂溪|濓溪|廉溪|明道|伊川|橫渠|横渠|正叔"

# Hand-checked attributions (the regexes below cannot resolve these); value None = no speaker named.
SPEAKER_OVERRIDE = {
    "02.004": ("程顥", "明道先生曰"),             # 橫渠先生問於明道先生曰…明道先生曰 (定性書: 明道's answer)
    "02.027": ("程顥", "明道先生以"),             # 明道先生以記誦博識爲「玩物喪志」
    "03.069": ("程頤", "客有見伊川者…先生曰"),
    "04.024": ("程顥", "明道先生…因語以戒學者"),
    "06.015": ("程子", "程子葬父…先生。曰"),       # 程子 = the one whose father died (1090), i.e. 程頤
    "07.030": ("程子", "見程子。子曰"),
    "09.003": ("程顥", "明道先生論十事"),
    "09.006": (None, "明道先生行狀云"),            # quotes the 行狀 (written by 程頤); writer not named here
    "09.019": ("邢恕", "邢和叔叙明道先生事云"),
    "09.024": (None, None),                        # narrative about 橫渠 (from 呂大臨's 行狀)
    "10.003": (None, None),                        # narrative about 明道
    "13.011": ("程頤", "問伊川先生。先生曰"),
    "14.017": ("程頤", "伊川先生撰明道先生行狀曰"),
    "14.024": ("呂大臨", "呂與叔撰明道先生哀辭云"),
    "14.025": ("呂大臨", "呂與叔撰橫渠先生行狀云"),
    "09.023": ("呂大臨", "呂與叔撰橫渠先生行狀云"),
    "10.057": ("程頤", "伊川每見人論前輩之短，則曰"),
}


def detect_speaker(text: str) -> tuple[str | None, str | None]:
    """Speaker named by the 條 itself (explicit attribution near its start), else (None, None)."""
    t = text.replace("\n", "")
    m = re.match(r"(謝顯道|劉安禮|侯師聖|邢和叔|呂與叔)[^，。：「」]{0,12}?(云|曰)", t)
    if m:
        return _REPORTER[m.group(1)], m.group(0)
    m = re.match(rf"({_NAME_RE})(先生)?(嘗|又)?([^，。：；「」]{{0,12}}?)(曰|云)", t)
    if m:
        return _MASTER[m.group(1)], m.group(0)
    m = re.match(rf"(問|或問).{{0,80}}?[。？]\s*({_NAME_RE})(先生)?曰", t)
    if m:
        return _MASTER[m.group(2)], m.group(0)[m.group(0).rfind(m.group(2)):]
    m = re.match(rf"[^「」]{{0,40}}?[。，]\s*({_NAME_RE})(先生)?(一日謂之|不答。良久，)?曰", t)
    if m:
        return _MASTER[m.group(1)], m.group(0)[m.group(0).rfind(m.group(1)):]
    return None, None


def detect_speaker_siku(text: str) -> tuple[str | None, str | None]:
    m = re.match(rf"({_NAME_RE})先生(曰|[^曰云]{{0,12}}?(曰|云))", text)
    if m and not re.search("行狀|哀辭|叙|問於", m.group(0)):
        return _MASTER[m.group(1)], m.group(0)
    m = re.match(rf"(問|或問)[^曰]{{0,70}}?({_NAME_RE})(先生)?曰", text)
    if m:
        return _MASTER[m.group(2)], m.group(0)[m.group(0).rfind(m.group(2)):]
    return None, None


_ZH_DIGIT = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def zh_number(s: str) -> int:
    """'凡一百一十一條。' -> 111 (numbers below 1000)."""
    m = re.search(r"凡([一二三四五六七八九十百]+)條", s)
    t, total, cur = m.group(1), 0, 0
    for ch in t:
        if ch in _ZH_DIGIT:
            cur = _ZH_DIGIT[ch]
        elif ch == "十":
            total += (cur or 1) * 10
            cur = 0
        elif ch == "百":
            total += (cur or 1) * 100
            cur = 0
    return total + cur


_NAME_OF = {"周敦頤": "濂溪|濓溪|廉溪|周子|茂叔", "程顥": "明道|伯淳", "程頤": "伊川|正叔|頤", "張載": "橫渠|横渠|子厚"}


def name_in(master: str, text: str) -> bool:
    return bool(re.search(_NAME_OF[master], text))


def looks_narrative(text: str) -> bool:
    """A 條 that mentions a master (or 先生) near its start is about him, not necessarily by the last-named master."""
    return bool(re.search("先生|濂溪|明道|伊川|橫渠|伯淳|正叔|子厚|茂叔|程子|周子|張子", text[:20]))
