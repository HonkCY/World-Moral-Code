"""Check every internal link and anchor in a generated site directory (stdlib only)."""

from __future__ import annotations

import html
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class _Collector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, str]] = []   # (attr, value)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a and a["id"] is not None:
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        for attr in ("href", "src", "action"):
            if a.get(attr) is not None and (tag != "link" or attr == "href"):
                self.links.append((attr, a[attr]))


def parse(path: Path) -> _Collector:
    c = _Collector()
    c.feed(path.read_text(encoding="utf-8"))
    return c


def check_site(root: Path) -> list[str]:
    pages = {p.name: parse(p) for p in sorted(root.glob("*.html"))}
    problems: list[str] = []
    for name, c in pages.items():
        for attr, raw in c.links:
            url = html.unescape(raw)
            parts = urlsplit(url)
            if parts.scheme in ("http", "https", "mailto") or url.startswith("//"):
                continue
            if parts.scheme:
                problems.append(f"{name}: unexpected scheme in {attr}={url}")
                continue
            target = unquote(parts.path) if parts.path else name
            if parts.path and not (root / target).exists():
                problems.append(f"{name}: broken {attr} -> {url}")
                continue
            frag = unquote(parts.fragment)
            if frag and target.endswith(".html"):
                ids = pages[target].ids if target in pages else set()
                if frag not in ids:
                    problems.append(f"{name}: missing anchor -> {url}")
    return problems


def main(path: str = "review") -> int:
    probs = check_site(Path(path))
    for p in probs:
        print(p)
    print("OK" if not probs else f"{len(probs)} problem(s)")
    return 1 if probs else 0


if __name__ == "__main__":
    import sys
    sys.exit(main(*sys.argv[1:]))
