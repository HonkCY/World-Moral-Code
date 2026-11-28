"""Minimal reader for CBETA TEI P5 XML (github.com/cbeta-org/xml-p5) — body text only.

It turns the <body> of one CBETA file into a flat list of *blocks* in document order:

    Block(kind, text, lb_start, lb_end, juan, div_path, attrs, lbmap)

kind is one of
    "p"        a prose paragraph (<p>)
    "verse"    one verse group (<lg>); its <l> lines are joined with "\n"
    "head"     a heading (<head>) — structural, not stored as segment text by build.py
    "jhead"    a juan heading (<cb:jhead>, at the opening or closing of a juan) — structural
    "byline"   translator / author line — metadata
    "mulu"     a CBETA table-of-contents entry (<cb:mulu>) — not printed text, structure only

`lbmap` is a list of (offset, lb) pairs: from character `offset` of `text` on, the characters were
printed on Taishō line `lb` (e.g. "1004b16"), so any sub-span of a block can be given an exact
page/column/line locator.

Cleaning rules (all deterministic; build.py records them in the works' notes):
  * <lb>, <pb>, <milestone>, <anchor>, <cb:docNumber> are dropped (lb ids become locators);
  * the critical apparatus is stand-off in <back> (cb:div apparatus / taisho-notes / cbeta-notes /
    add-notes) and is not read; the body already carries CBETA's adopted reading.  An inline
    <app>/<lem>/<rdg>/<choice> in the body would raise an error;
  * <note place="inline"> (small-type interlinear notes printed in the Taishō line) are KEPT and
    wrapped in fullwidth parentheses （…）; any other <note> in the body raises an error;
  * <g ref="#CBxxxxx"> gaiji: the character of the file's own <charDecl> `unicode` mapping; if the
    declaration has no `unicode` mapping, its `normal_unicode` mapping (logged in `gaiji_log`);
    anything else raises an error;
  * <caesura/> (gap between the half-lines of a verse line) and <space quantity="0"/> add nothing
    (the CBETA punctuation already separates the half-lines); any other <space> raises an error;
  * whitespace from the XML layout (line breaks after each <lb>) is removed inside paragraphs —
    Chinese text has no inter-word spaces; an error is raised if whitespace separated ASCII words.
"""

from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

TEI = "{http://www.tei-c.org/ns/1.0}"
CB = "{http://www.cbeta.org/ns/1.0}"
XML = "{http://www.w3.org/XML/1998/namespace}"

LB_RE = re.compile(r"(\d{4})([abc])(\d{2})")


class CbetaError(Exception):
    pass


@dataclass
class Block:
    kind: str
    text: str
    lb_start: str | None
    lb_end: str | None
    juan: int | None
    div_path: tuple = ()
    attrs: dict = field(default_factory=dict)
    lbmap: list = field(default_factory=list)

    def lb_at(self, offset: int) -> str:
        """Taishō line of the character at `offset`."""
        if not self.lbmap:
            raise CbetaError("block without line map")
        cur = self.lbmap[0][1]
        for off, lb in self.lbmap:
            if off > offset:
                break
            cur = lb
        return cur


def _local(tag: str) -> str:
    return tag.split("}", 1)[1] if "}" in tag else tag


def _ns(tag: str) -> str:
    if tag.startswith(TEI):
        return "tei"
    if tag.startswith(CB):
        return "cb"
    return "?"


class _Collector:
    """Accumulates cleaned text and the line map of one paragraph-like element."""

    def __init__(self, reader):
        self.r = reader
        self.parts: list[str] = []
        self.n = 0
        self.lbmap: list[tuple[int, str]] = []
        self.normal_gaiji: list[tuple[int, str, str, str]] = []   # (offset, cb id, composition, char)

    def put(self, s):
        if not s:
            return
        if re.search(r"[A-Za-z0-9]\s+[A-Za-z0-9]", s):
            raise CbetaError(f"{self.r.path}: ASCII words separated by whitespace at lb {self.r._lb}: {s!r}")
        s2 = re.sub(r"\s+", "", s)
        if not s2:
            return
        if not self.lbmap or self.lbmap[-1][1] != self.r._lb:
            self.lbmap.append((self.n, self.r._lb))
        self.parts.append(s2)
        self.n += len(s2)

    @property
    def text(self):
        return "".join(self.parts)


class Reader:
    def __init__(self, path):
        self.path = str(path)
        self.tree = ET.parse(self.path)
        self.root = self.tree.getroot()
        self.xml_id = self.root.get(XML + "id")
        self.chars = self._char_decl()
        self.gaiji_log: list[tuple[str, str, str, str]] = []   # (cb id, lb, how, char)
        self.blocks: list[Block] = []
        self._lb = None
        self._juan = None
        self._divs: list[tuple] = []

    # ------------------------------------------------------------ header
    def _char_decl(self) -> dict:
        out = {}
        for ch in self.root.iter(TEI + "char"):
            cid = ch.get(XML + "id")
            props = {p.find(TEI + "localName").text: p.find(TEI + "value").text
                     for p in ch.findall(TEI + "charProp")}
            maps = {m.get("type"): m.text for m in ch.findall(TEI + "mapping")}
            out[cid] = {"props": props, "maps": maps}
        return out

    def header(self) -> dict:
        h = self.root.find(TEI + "teiHeader")
        fd = h.find(TEI + "fileDesc")
        ts = fd.find(TEI + "titleStmt")
        titles = [("".join(t.itertext())).strip() for t in ts.findall(TEI + "title")]
        author = (ts.findtext(TEI + "author") or "").strip()
        pub = fd.find(TEI + "publicationStmt")
        avail = " ".join("".join(p.itertext()).strip() for p in pub.find(TEI + "availability").findall(TEI + "p"))
        date = (pub.findtext(TEI + "date") or "").strip()
        extent = (fd.findtext(TEI + "extent") or "").strip()
        src = (fd.find(TEI + "sourceDesc").findtext(TEI + "bibl") or "").strip()
        proj = {}
        pd = h.find(TEI + "encodingDesc").find(TEI + "projectDesc")
        if pd is not None:
            for p in pd.findall(TEI + "p"):
                proj[p.get(XML + "lang")] = "".join(p.itertext()).strip()
        punct = [("".join(p.itertext())).strip() for p in h.iter(TEI + "punctuation")]
        return {"xml_id": self.xml_id, "titles": titles, "author": author, "availability": avail,
                "date": date, "extent": extent, "source": src, "project": proj, "punctuation": punct}

    def taisho_note(self, n: str) -> str | None:
        """Text of the Taishō footnote (cb:div type=taisho-notes) with the given number, e.g. '1003003'."""
        back = self.root.find(TEI + "text").find(TEI + "back")
        for div in back.iter(CB + "div"):
            if div.get("type") != "taisho-notes":
                continue
            for note in div.iter(TEI + "note"):
                if note.get("n") == n:
                    return "".join(note.itertext()).strip()
        return None

    # ------------------------------------------------------------ body
    def read(self) -> list[Block]:
        body = self.root.find(TEI + "text").find(TEI + "body")
        self._walk_container(body)
        return self.blocks

    def _walk_container(self, el):
        """Walk an element whose own text is layout whitespace (body, div, ...)."""
        if el.text and el.text.strip():
            raise CbetaError(f"{self.path}: unexpected text {el.text.strip()[:30]!r} in <{_local(el.tag)}>")
        for ch in el:
            self._dispatch(ch)
            if ch.tail and ch.tail.strip():
                raise CbetaError(f"{self.path}: unexpected text {ch.tail.strip()[:30]!r} after "
                                 f"<{_local(ch.tag)}> at lb {self._lb}")

    def _block(self, kind, el, attrs):
        c = _Collector(self)
        self._collect(el, c, top=True)
        first = c.lbmap[0][1] if c.lbmap else None
        last = c.lbmap[-1][1] if c.lbmap else None
        attrs = dict(attrs, normal_gaiji=c.normal_gaiji)
        self.blocks.append(Block(kind, c.text, first, last, self._juan, tuple(self._divs), attrs, c.lbmap))

    def _dispatch(self, el):
        tag = _local(el.tag)
        ns = _ns(el.tag)
        if tag == "lb":
            self._lb = el.get("n")
        elif tag in ("pb", "anchor"):
            pass
        elif tag == "milestone":
            if el.get("unit") == "juan":
                self._juan = int(el.get("n"))
        elif ns == "cb" and tag == "docNumber":
            pass
        elif ns == "cb" and tag == "div":
            self._divs.append(el.get("type"))
            self._walk_container(el)
            self._divs.pop()
        elif ns == "cb" and tag == "juan":
            if el.text and el.text.strip():
                raise CbetaError(f"{self.path}: text in cb:juan")
            for ch in el:
                t = _local(ch.tag)
                if t == "mulu":
                    self._block("mulu", ch, {"type": ch.get("type"), "n": ch.get("n"),
                                             "fun": el.get("fun"), "juan_n": el.get("n")})
                elif t == "jhead":
                    self._block("jhead", ch, {"fun": el.get("fun"), "juan_n": el.get("n"), "type": ch.get("type")})
                elif t == "byline":
                    self._block("byline", ch, {"type": ch.get(CB + "type")})
                elif t == "lb":
                    self._lb = ch.get("n")
                elif t in ("anchor", "pb"):
                    pass
                else:
                    raise CbetaError(f"{self.path}: unexpected <{t}> in cb:juan")
                if ch.tail and ch.tail.strip():
                    raise CbetaError(f"{self.path}: text after <{t}> in cb:juan")
        elif ns == "cb" and tag == "mulu":
            self._block("mulu", el, {"type": el.get("type"), "level": el.get("level"), "n": el.get("n")})
        elif tag == "head":
            self._block("head", el, {})
        elif tag == "byline":
            self._block("byline", el, {"type": el.get(CB + "type")})
        elif tag == "p":
            self._block("p", el, {"inline": el.get(CB + "place") == "inline", "xml_id": el.get(XML + "id")})
        elif tag == "lg":
            self._verse(el)
        else:
            raise CbetaError(f"{self.path}: unhandled <{ns}:{tag}> at lb {self._lb}")

    def _verse(self, el):
        lines: list[str] = []
        lbmap: list[tuple[int, str]] = []
        gaiji: list[tuple[int, str, str, str]] = []
        n = 0
        if el.text and el.text.strip():
            raise CbetaError(f"{self.path}: text directly in lg")
        for ch in el:
            t = _local(ch.tag)
            if t == "lb":
                self._lb = ch.get("n")
            elif t == "l":
                c = _Collector(self)
                self._collect(ch, c, top=True)
                if not c.text:
                    raise CbetaError(f"{self.path}: empty verse line at lb {self._lb}")
                if lines:
                    n += 1          # the "\n" joining verse lines
                for off, lb in c.lbmap:
                    if not lbmap or lbmap[-1][1] != lb:
                        lbmap.append((n + off, lb))
                gaiji += [(n + off, ref, comp, ch_) for off, ref, comp, ch_ in c.normal_gaiji]
                lines.append(c.text)
                n += len(c.text)
            elif t in ("anchor", "pb"):
                pass
            else:
                raise CbetaError(f"{self.path}: unexpected <{t}> in lg at lb {self._lb}")
            if ch.tail and ch.tail.strip():
                raise CbetaError(f"{self.path}: text after <{t}> in lg")
        self.blocks.append(Block("verse", "\n".join(lines), lbmap[0][1], lbmap[-1][1], self._juan,
                                 tuple(self._divs), {"xml_id": el.get(XML + "id"), "lines": len(lines),
                                                     "normal_gaiji": gaiji}, lbmap))

    def _collect(self, e, c: _Collector, top=False):
        tag = _local(e.tag)
        ns = _ns(e.tag)
        if not top:
            if tag == "lb":
                self._lb = e.get("n")
                return
            if tag in ("anchor", "pb", "caesura"):
                return
            if tag == "space":
                if e.get("quantity") != "0":
                    raise CbetaError(f"{self.path}: <space quantity={e.get('quantity')}> at lb {self._lb}")
                return
            if tag == "g":
                ch, how, comp, ref = self._gaiji(e)
                if how == "normal_unicode":
                    c.normal_gaiji.append((c.n, ref, comp, ch))
                c.put(ch)
                return
            if tag == "note":
                if e.get("place") != "inline" or set(e.attrib) - {"place"}:
                    raise CbetaError(f"{self.path}: non-inline note in body at lb {self._lb}: {e.attrib}")
                c.put("（")
                c.put(e.text)
                for ch in e:
                    self._collect(ch, c)
                    c.put(ch.tail)
                c.put("）")
                return
            if tag == "title":
                pass   # transparent (titles inside headings)
            elif tag in ("app", "lem", "rdg", "choice", "sic", "corr", "orig", "reg", "unclear", "del", "add"):
                raise CbetaError(f"{self.path}: inline apparatus <{tag}> in body at lb {self._lb}")
            else:
                raise CbetaError(f"{self.path}: unhandled inline <{ns}:{tag}> at lb {self._lb}")
        c.put(e.text)
        for ch in e:
            self._collect(ch, c)
            c.put(ch.tail)

    def _gaiji(self, e) -> str:
        ref = (e.get("ref") or "").lstrip("#")
        decl = self.chars.get(ref)
        if decl is None:
            raise CbetaError(f"{self.path}: undeclared gaiji {ref}")
        maps = decl["maps"]
        if "unicode" in maps:
            ch = chr(int(maps["unicode"][2:], 16))
            if e.text and e.text != ch:
                raise CbetaError(f"{self.path}: gaiji {ref} text {e.text!r} != unicode mapping {ch!r}")
            self.gaiji_log.append((ref, self._lb, "unicode", ch))
            return ch, "unicode", decl["props"].get("composition", ""), ref
        if "normal_unicode" in maps:
            ch = chr(int(maps["normal_unicode"][2:], 16))
            self.gaiji_log.append((ref, self._lb, "normal_unicode " + decl["props"].get("composition", ""), ch))
            return ch, "normal_unicode", decl["props"].get("composition", ""), ref
        raise CbetaError(f"{self.path}: gaiji {ref} has no unicode or normal_unicode mapping")


def taisho_range(lb_start: str, lb_end: str) -> str:
    """'1004b13–c02' style page/column/line range from two lb ids ('1004b13', '1004c02')."""
    def parts(lb):
        m = LB_RE.fullmatch(lb)
        if not m:
            raise CbetaError(f"bad lb id {lb!r}")
        return int(m.group(1)), m.group(2), m.group(3)
    p1, c1, l1 = parts(lb_start)
    p2, c2, l2 = parts(lb_end)
    if (p1, c1, l1) > (p2, c2, l2):
        raise CbetaError(f"reversed range {lb_start}–{lb_end}")
    a = f"{p1:04d}{c1}{l1}"
    if (p1, c1, l1) == (p2, c2, l2):
        return a
    if p1 == p2 and c1 == c2:
        return f"{a}–{l2}"
    if p1 == p2:
        return f"{a}–{c2}{l2}"
    return f"{a}–{p2:04d}{c2}{l2}"
