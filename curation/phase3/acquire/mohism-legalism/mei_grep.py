"""Alignment aid: show Mei's English of a chapter around a search string.
    python3 -I curation/phase3/acquire/mohism-legalism/mei_grep.py <chapter> <regex> [width]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mei import chapter_text  # noqa: E402

n, pat = int(sys.argv[1]), sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 200
t = chapter_text(n)
for m in re.finditer(pat, t):
    print(f"@{m.start()}: …{t[max(0, m.start() - w):m.start()]}⟦{t[m.start():m.start() + w]}…".replace("\n", " ¶ "))
