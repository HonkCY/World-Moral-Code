#!/usr/bin/env bash
# Download the sources of the bible group into .cache/sources/bible/ (run from the repository root).
# Already-cached files are not downloaded again.  build.py only reads this cache.
# Retrieved 2026-11-19; build.py records the sha256 of every archive / file set it used.
set -euo pipefail
UA="cekb-corpus-fetcher/0.3 (personal non-commercial research)"
C=.cache/sources/bible
mkdir -p "$C/ebible" "$C/git"

# eBible.org bulk USFM zips (+ the details page that states the licence)
for id in engwebu cmn-cu89t grcbrent eng-Brenton; do
  mkdir -p "$C/ebible/$id/usfm"
  if [ ! -f "$C/ebible/$id/${id}_usfm.zip" ]; then
    curl -sS -A "$UA" -o "$C/ebible/$id/${id}_usfm.zip" "https://ebible.org/Scriptures/${id}_usfm.zip"; sleep 2
    curl -sS -A "$UA" -o "$C/ebible/$id/details.html" "https://ebible.org/find/details.php?id=${id}"; sleep 2
  fi
  (cd "$C/ebible/$id/usfm" && unzip -q -o "../${id}_usfm.zip")
done
[ -f "$C/translations.csv" ] || curl -sS -A "$UA" -o "$C/translations.csv" https://ebible.org/Scriptures/translations.csv

# Open Scriptures Hebrew Bible (WLC) and SBL Greek New Testament: shallow git clones
[ -d "$C/git/morphhb" ] || git -c http.userAgent="$UA" clone --depth 1 https://github.com/openscriptures/morphhb.git "$C/git/morphhb"
sleep 2
[ -d "$C/git/SBLGNT" ] || git -c http.userAgent="$UA" clone --depth 1 https://github.com/LogosBible/SBLGNT.git "$C/git/SBLGNT"
