"""Extract text blocks from bookofconcord.org pages (Triglot Concordia English)."""

from __future__ import annotations

import html
import re

from common import read_bytes, ws

BLOCK = re.compile(r"<(h[1-6]|p|li|blockquote|dt|dd)\b[^>]*>(.*?)</\1>", re.S | re.I)


def main_html(name: str) -> str:
    s = read_bytes(name).decode("utf-8")
    i = s.find("<main")
    j = s.find("</main>")
    body = s[i:j]
    # navigation boxes
    body = re.sub(r'<div class="next-previous-box">.*?</div>', "", body, flags=re.S)
    # Triglot marginal paragraph numbers rendered as anchor spans
    body = re.sub(r'<span[^>]*class="bocanchor-content"[^>]*>.*?</span>', "", body, flags=re.S)
    return body


def blocks(name: str) -> list[tuple[str, str]]:
    body = main_html(name)
    out = []
    for m in BLOCK.finditer(body):
        tag = m.group(1).lower()
        inner = m.group(2)
        inner = re.sub(r"<br\s*/?>", " ", inner)
        txt = html.unescape(re.sub(r"<[^>]+>", "", inner))
        txt = ws(txt)
        if txt:
            out.append((tag, txt))
    return out
