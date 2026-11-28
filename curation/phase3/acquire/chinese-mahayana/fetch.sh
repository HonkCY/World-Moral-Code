#!/usr/bin/env bash
# Phase 3 acquisition, group chinese-mahayana: download (or reuse) the raw sources into
# .cache/sources/chinese-mahayana/.  Idempotent: nothing that is already cached is fetched again.
#
#   bash curation/phase3/acquire/chinese-mahayana/fetch.sh
#   python3 -I curation/phase3/acquire/chinese-mahayana/build.py
#
# Sources (bulk git download, no page scraping):
#   * github.com/cbeta-org/xml-p5, branch `master` — CBETA's TEI P5 XML of the Taishō canon.
#     Shallow, blob-less, sparse clone of exactly the five files used:
#       T22n1429  四分律比丘戒本        (Dharmaguptaka bhikṣu prātimokṣa)
#       T22n1431  四分比丘尼戒本        (Dharmaguptaka bhikṣuṇī prātimokṣa)
#       T24n1484  梵網經 (盧舍那佛說菩薩心地戒品第十)
#       T24n1488  優婆塞戒經
#       T40n1811  菩薩戒義疏 (智顗說、灌頂記) — only for the Fanwang precept names used in label_zh
#     plus the repository README (which points to CBETA's copyright page).
#   * CBETA's copyright / usage page (www.cbeta.org/copyright.php) and robots.txt.
#
# The commit used for the published corpus is recorded in data/corpus/sources/cbeta-t{1484,1429,1431,1488}.json
# and cbeta-t1811-names.json;
# build.py reads the commit from the cached clone, so re-running this script on an empty cache
# would fetch a newer commit (pin it with `git fetch --depth 1 origin <sha>` if needed).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
CACHE="$ROOT/.cache/sources/chinese-mahayana"
UA="cekb-corpus-fetcher/0.3 (personal non-commercial research)"
mkdir -p "$CACHE"

if [ ! -d "$CACHE/cbeta-xml-p5/.git" ]; then
  git -c http.userAgent="$UA" clone --depth 1 --filter=blob:none --sparse \
      https://github.com/cbeta-org/xml-p5.git "$CACHE/cbeta-xml-p5"
fi
# idempotent: only blobs that are not yet in the clone are fetched
git -C "$CACHE/cbeta-xml-p5" -c http.userAgent="$UA" sparse-checkout set --no-cone /README.md \
    /T/T22/T22n1429.xml /T/T22/T22n1431.xml /T/T24/T24n1484.xml /T/T24/T24n1488.xml /T/T40/T40n1811.xml

mkdir -p "$CACHE/web"
fetch() {  # url file — fetch once, 1 s pause between requests
  if [ ! -s "$CACHE/web/$2" ]; then
    curl -sS --fail -L -A "$UA" -o "$CACHE/web/$2" "$1"
    sleep 1
  fi
}
fetch https://www.cbeta.org/robots.txt cbeta-robots.txt || true
fetch https://www.cbeta.org/copyright.php cbeta-copyright.html

echo "xml-p5: $(git -C "$CACHE/cbeta-xml-p5" rev-parse HEAD)"
ls -l "$CACHE/cbeta-xml-p5/T/T22" "$CACHE/cbeta-xml-p5/T/T24" "$CACHE/cbeta-xml-p5/T/T40"
