"""Parser for the static sacred-texts.com pages (archive.sacred-texts.com) of Legge's
Texts of Taoism (SBE 39, 40) and of Suzuki & Carus, Yin Chih Wen (1906).

The pages are simple, hand-made HTML (J. B. Hare's conventions):
  <A NAME="page_N"><FONT ...>p. N</FONT></A>       page number of the printed book
  <FONT SIZE=-2 COLOR=GREEN>[paragraph continues]</FONT>   paragraph continued across a page
  <A NAME="fr_X"></A><A HREF="#fn_Y"><FONT SIZE="1">k</FONT></A>   footnote reference to fn_Y
  <H3>Footnotes</H3> <P><A NAME="fn_Y"></A><A HREF="...#fr_X">164:1</A> text</P>
  <IMG SRC="img/...">                              Chinese characters printed as images
  <TABLE ...><TR><TD>...</TD></TR></TABLE>         Legge's marginal headings (Tractate only)
  <DIR><DIR><P>verse line<BR>verse line</P></DIR></DIR>   indented verse

parse(path) returns {"paras": [...], "footnotes": {fn_id: {...}}, "headings": [...]} where each
paragraph is {"text", "page", "pages", "fnrefs": [(offset, fn_id)], "images": [offset, ...],
"margin": [(offset, text)], "verse": bool, "cont": bool, "img_first": bool, "kind": "p"|"h1".."h5"}.

Only markup is removed.  Nothing is added to the text except "\n" for <BR> / verse lines.
The &nbsp; that the transcription places immediately before a footnote reference is dropped
with the reference.
"""
from __future__ import annotations

import html
import re
from html.parser import HTMLParser


class _P(HTMLParser):
    def __init__(self, start_page=None) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[dict] = []
        self.cur: dict | None = None
        self.page = start_page
        self.skip = 0                 # >0 while inside text that is markup-only (page no., fn number)
        self.a_stack: list[str] = []  # role of each open <a>
        self.dir_depth = 0
        self.in_table = 0
        self.table_text: list[str] = []
        self.in_footnotes = False
        self.font_stack: list[bool] = []
        self.center = 0

    # ---------------------------------------------------------------- blocks
    def _open(self, kind: str) -> None:
        self._close()
        self.cur = {"kind": kind, "parts": [], "page": self.page, "pages": [self.page] if self.page else [],
                    "fnrefs": [], "images": [], "margin": [], "verse": self.dir_depth > 0, "cont": False,
                    "fn_def": None, "first_is_img": None, "footnote_zone": self.in_footnotes}

    def _close(self) -> None:
        if self.cur is not None:
            self.blocks.append(self.cur)
            self.cur = None

    def _text_len(self) -> int:
        return len("".join(self.cur["parts"])) if self.cur else 0

    def _emit(self, s: str, raw: bool = True) -> None:
        if raw:
            s = re.sub(r"[\r\n\t]", " ", s)       # source newlines are only whitespace; <BR> makes lines
        if self.in_table:
            self.table_text.append(s)
            return
        if self.skip or self.center:
            return
        if self.cur is None:
            if not s.strip():
                return
            self._open("p")
        if self.cur["first_is_img"] is None and s.strip():
            self.cur["first_is_img"] = False
        self.cur["parts"].append(s)

    # ------------------------------------------------------------------ tags
    def handle_starttag(self, tag: str, attrs: list) -> None:
        a = {k.lower(): (v or "") for k, v in attrs}
        tag = tag.lower()
        if tag == "center":
            self.center += 1
            return
        if self.center:
            return
        if tag == "table":
            self.in_table += 1
            self.table_text = []
            return
        if tag in ("tr", "td"):
            return
        if tag == "p":
            self._open("p")
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._open(tag)
            return
        if tag == "br":
            self._emit("\n", raw=False)
            return
        if tag == "dir":
            self.dir_depth += 1
            return
        if tag == "img":
            if self.cur is None:
                self._open("p")
            if self.cur["first_is_img"] is None:
                self.cur["first_is_img"] = True
            self.cur["images"].append(self._text_len())
            return
        if tag == "font":
            # [paragraph continues] marker is a small green font
            self.font_stack.append(a.get("size") == "-2" and a.get("color", "").upper() == "GREEN")
            if self.font_stack[-1]:
                self.skip += 1
                if self.cur is not None:
                    self.cur["cont"] = True
            return
        if tag == "a":
            name, href = a.get("name", ""), a.get("href", "")
            m = re.fullmatch(r"page_(\w+)", name)
            if m:
                pg = m.group(1)
                self.page = int(pg) if pg.isdigit() else pg
                if self.cur is not None:
                    self.cur["pages"].append(self.page)
                self.a_stack.append("page")
                self.skip += 1
                return
            m = re.fullmatch(r"fn_(\d+)", name)
            if m and self.in_footnotes:
                if self.cur is None:
                    self._open("p")
                self.cur["fn_def"] = "fn_" + m.group(1)
                self.a_stack.append("anchor")
                return
            if href.startswith("#fn_"):
                if self.cur is None:
                    self._open("p")
                parts = self.cur["parts"]
                if parts and parts[-1].endswith("\xa0"):
                    parts[-1] = parts[-1][:-1]
                self.cur["fnrefs"].append((self._text_len(), href[1:]))
                self.a_stack.append("fnref")
                self.skip += 1
                return
            if re.search(r"#fr_\d+$", href) and self.in_footnotes:
                # back-link "164:1" at the head of a footnote: keep as label, not as text
                self.a_stack.append("fnlabel")
                self.skip += 1
                if self.cur is not None:
                    self.cur["fn_label_pending"] = True
                return
            self.a_stack.append("other")
            return
        if tag in ("i", "sup", "b", "em", "hr", "html", "body", "script", "span"):
            if tag == "hr":
                self._close()
            if tag == "script":
                self.skip += 1
                self.a_stack.append("script")
            return
        raise ValueError(f"unexpected tag <{tag}>")

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "center":
            self.center -= 1
            return
        if self.center:
            return
        if tag == "table":
            self.in_table -= 1
            txt = re.sub(r"\s+", " ", "".join(self.table_text)).strip()
            if txt:
                if self.cur is None:
                    self._open("p")
                self.cur["margin"].append((self._text_len(), txt))
            return
        if tag in ("tr", "td"):
            return
        if tag in ("p", "h1", "h2", "h3", "h4", "h5", "h6"):
            if self.cur is not None and self.cur["kind"] == "h3":
                t = "".join(self.cur["parts"]).strip()
                if t == "Footnotes":
                    self.in_footnotes = True
            self._close()
            return
        if tag == "dir":
            self.dir_depth -= 1
            return
        if tag == "font":
            if self.font_stack and self.font_stack.pop():
                self.skip -= 1
            return
        if tag == "a":
            role = self.a_stack.pop() if self.a_stack else "other"
            if role in ("page", "fnref", "fnlabel"):
                self.skip -= 1
            if role == "fnlabel" and self.cur is not None:
                pass
            return
        if tag == "script":
            if self.a_stack and self.a_stack[-1] == "script":
                self.a_stack.pop()
                self.skip -= 1
            return

    def handle_data(self, data: str) -> None:
        if self.a_stack and self.a_stack[-1] == "fnlabel" and self.cur is not None:
            self.cur["fn_label"] = self.cur.get("fn_label", "") + data
            return
        self._emit(data)


def _body(raw: str) -> str:
    i = raw.find("<BODY")
    if i < 0:
        i = raw.lower().find("<body")
    j = raw.find("<nav")
    s = raw[i:j if j > 0 else None]
    # drop the top navigation (up to the first <HR>)
    k = s.find("<HR>")
    return s[k + 4:] if k >= 0 else s


def norm_ws(s: str) -> str:
    """Collapse runs of spaces (incl. nbsp) inside lines; trim lines; keep '\n' between lines."""
    lines = [re.sub(r"[ \t\xa0\r]+", " ", ln).strip() for ln in s.split("\n")]
    return "\n".join(ln for ln in lines if ln)


def parse(path, start_page=None) -> dict:
    """start_page: the printed page in force at the top of the file (carried over from the
    previous file of the book, whose last page marker may precede this file's first text)."""
    raw = open(path, encoding="utf-8").read()
    p = _P(start_page)
    p.feed(_body(raw))
    p.close()
    p._close()
    paras: list[dict] = []
    footnotes: dict[str, dict] = {}
    for b in p.blocks:
        text = "".join(b["parts"])
        # offsets were measured on the raw text; normalise while remapping offsets
        new, mapping = _normalise_with_map(text)
        b2 = {"kind": b["kind"], "page": b["page"], "pages": [x for i, x in enumerate(b["pages"]) if x not in b["pages"][:i]],
              "page_marks": [(0, b["page"])],
              "verse": b["verse"], "cont": b["cont"], "img_first": bool(b["first_is_img"]),
              "fnrefs": [(mapping(o), f) for o, f in b["fnrefs"]],
              "images": [mapping(o) for o in b["images"]],
              "margin": [(mapping(o), t) for o, t in b["margin"]],
              "text": new}
        if b.get("fn_def"):
            footnotes[b["fn_def"]] = {"label": (b.get("fn_label") or "").strip(), "text": new,
                                      "images": b2["images"], "fnrefs": b2["fnrefs"]}
            continue
        if not new and not b2["images"] and not b2["fnrefs"] and not b2["margin"]:
            continue
        if b["footnote_zone"] and paras and footnotes:
            # a footnote that continues in a second <P> (verse or new paragraph inside a note)
            last = list(footnotes)[-1]
            footnotes[last]["text"] += "\n" + new
            continue
        paras.append(b2)
    return {"paras": paras, "footnotes": footnotes, "last_page": p.page}


def _normalise_with_map(text: str):
    """norm_ws(text) plus a function mapping raw offsets to offsets in the normalised string."""
    out: list[str] = []
    raw_to_new: list[int] = []
    lines = text.split("\n")
    pos = 0
    first_line = True
    for ln in lines:
        stripped_lead = len(ln) - len(ln.lstrip(" \t\xa0\r"))
        content = re.sub(r"[ \t\xa0\r]+", " ", ln).strip()
        # build a char map for this line
        line_map = []
        if content:
            if not first_line:
                out.append("\n")
            first_line = False
            base = len("".join(out))
            # walk raw line chars and map to content chars
            ci = 0
            prev_space = True
            for ch in ln:
                if ch in " \t\xa0\r":
                    if not prev_space and ci < len(content) and content[ci] == " ":
                        line_map.append(base + ci)
                        ci += 1
                    else:
                        line_map.append(base + ci)
                    prev_space = True
                else:
                    line_map.append(base + ci)
                    ci += 1
                    prev_space = False
            out.append(content)
        else:
            base = len("".join(out))
            line_map = [base] * len(ln)
        raw_to_new.extend(line_map)
        raw_to_new.append(len("".join(out)))   # the '\n' (or end)
        pos += len(ln) + 1
    final = "".join(out)

    def mapping(o: int) -> int:
        if o >= len(raw_to_new):
            return len(final)
        return min(raw_to_new[o], len(final))
    return final, mapping


def join_paragraphs(paras: list[dict]) -> list[dict]:
    """Merge a paragraph that continues across a page break into the previous one.

    A paragraph continues the previous one when the transcription marks it with
    '[paragraph continues]', or when it begins with a lower-case letter, or when the previous
    paragraph does not end with sentence-final punctuation.  Verse paragraphs and headings are
    never merged."""
    out: list[dict] = []
    for p in paras:
        if out and p["kind"] == "p" and out[-1]["kind"] == "p" and not p["verse"] and not out[-1]["verse"] \
                and _continues(out[-1], p):
            prev = out[-1]
            sep = " "
            base = len(prev["text"]) + len(sep)
            prev["text"] = prev["text"] + sep + p["text"]
            prev["fnrefs"] += [(base + o, f) for o, f in p["fnrefs"]]
            prev["images"] += [base + o for o in p["images"]]
            prev["margin"] += [(base + o, t) for o, t in p["margin"]]
            prev["pages"] += [x for x in p["pages"] if x not in prev["pages"]]
            prev["page_marks"] = prev["page_marks"] + [(base + o, pg) for o, pg in p["page_marks"]]
            prev["merged"] = prev.get("merged", 0) + 1
            continue
        q = dict(p)
        q["page_marks"] = list(p["page_marks"])
        out.append(q)
    return out


def page_at(para: dict, offset: int):
    """Printed page on which the character at offset of a (joined) paragraph stands."""
    pg = para["page_marks"][0][1]
    for o, p in para["page_marks"]:
        if o <= offset:
            pg = p
    return pg


def _continues(prev: dict, p: dict) -> bool:
    """Only a <P> that follows a page marker can be a continuation."""
    if not p["text"]:
        return False
    if p["cont"]:
        return True
    if p["page"] is None or (prev["pages"] and p["page"] == prev["pages"][-1]):
        return False                       # same printed page: a real paragraph break
    first = p["text"][0]
    if first.islower():
        return True
    last = prev["text"].rstrip()[-1:] if prev["text"].strip() else ""
    return last not in ".?!'\":)]’”" and not prev["text"].rstrip().endswith("--")


def unescape(s: str) -> str:
    return html.unescape(s)
