#!/usr/bin/env bash
# Phase 3 acquisition, group pali-sutta: download (or reuse) the raw sources into
# .cache/sources/pali-sutta/.  Idempotent: nothing that is already cached is fetched again.
#
#   bash curation/phase3/acquire/pali-sutta/fetch.sh
#   python3 -I curation/phase3/acquire/pali-sutta/build.py
#
# Sources (bulk git downloads, no page scraping):
#   * github.com/suttacentral/bilara-data, branch `published` — shallow, blob-less, sparse clone of
#     the Pali root (Mahāsaṅgīti edition), the English translations used, the html markup files
#     (headings only), the division-name files and the publication metadata.
#   * github.com/suttacentral/sc-data, branch `main` — shallow, blob-less, sparse clone of
#     structure/tree/sutta (SuttaCentral's navigation tree = the list of published text uids).
#   * suttacentral.net licensing page strings (the page is a JS app; its text is served as
#     /localization/elements/licensing_en.json) and robots.txt; CBETA's copyright page.
#
# The commits used for the published corpus are recorded in data/corpus/sources/*.json; build.py
# reads the commit from the cached clones, so re-running this script later on an empty cache
# would fetch newer commits (pin them with `git fetch --depth 1 origin <sha>` if needed).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
CACHE="$ROOT/.cache/sources/pali-sutta"
UA="cekb-corpus-fetcher/0.3 (personal non-commercial research)"
mkdir -p "$CACHE"

BOOKS_ROOT="dn mn sn an kn/kp kn/dhp kn/ud kn/iti kn/snp kn/thag kn/thig kn/vv kn/pv"
BOOKS_SUJATO="dn mn sn an kn/kp kn/dhp kn/ud kn/iti kn/snp kn/thag kn/thig"

if [ ! -d "$CACHE/bilara-data/.git" ]; then
  git -c http.userAgent="$UA" clone --depth 1 --filter=blob:none --sparse --branch published \
      https://github.com/suttacentral/bilara-data.git "$CACHE/bilara-data"
  paths=()
  for b in $BOOKS_ROOT; do
    paths+=("root/pli/ms/sutta/$b" "html/pli/ms/sutta/$b")
  done
  for b in $BOOKS_SUJATO; do
    paths+=("translation/en/sujato/sutta/$b")
  done
  paths+=("translation/en/kovilo/sutta/kn/pv" "root/misc/site/name" "translation/en/sujato/name" "_publication")
  git -C "$CACHE/bilara-data" -c http.userAgent="$UA" sparse-checkout set "${paths[@]}"
fi

if [ ! -d "$CACHE/sc-data/.git" ]; then
  git -c http.userAgent="$UA" clone --depth 1 --filter=blob:none --sparse \
      https://github.com/suttacentral/sc-data.git "$CACHE/sc-data"
  git -C "$CACHE/sc-data" -c http.userAgent="$UA" sparse-checkout set --no-cone \
      /structure/tree/sutta/ /structure/tree/super-tree.json /README.md
fi

#   * github.com/cbeta-org/xml-p5, branch `master` — CBETA's XML of 元亨寺《漢譯南傳大藏經》; only the
#     volumes whose table of contents gives the Chinese titles used in label_zh (N06–N18, N26–N28).
if [ ! -d "$CACHE/cbeta-xml-p5/.git" ]; then
  git -c http.userAgent="$UA" clone --depth 1 --filter=blob:none --sparse \
      https://github.com/cbeta-org/xml-p5.git "$CACHE/cbeta-xml-p5"
  git -C "$CACHE/cbeta-xml-p5" -c http.userAgent="$UA" sparse-checkout set --no-cone /README.md \
      /N/N06/N06n0004.xml /N/N07/N07n0004.xml /N/N08/N08n0004.xml \
      /N/N09/N09n0005.xml /N/N10/N10n0005.xml /N/N11/N11n0005.xml /N/N12/N12n0005.xml \
      /N/N13/ /N/N14/ /N/N15/ /N/N16/ /N/N17/ /N/N18/ /N/N26/ /N/N27/ /N/N28/
fi

mkdir -p "$CACHE/web"
fetch() {  # url file — fetch once, 1 s pause between requests
  if [ ! -s "$CACHE/web/$2" ]; then
    curl -sS --fail -L -A "$UA" -o "$CACHE/web/$2" "$1"
    sleep 1
  fi
}
fetch https://suttacentral.net/robots.txt robots.txt
fetch https://suttacentral.net/licensing licensing.html
fetch https://suttacentral.net/localization/elements/licensing_en.json licensing_en.json
fetch https://www.cbeta.org/copyright.php cbeta-copyright.html

echo "bilara-data: $(git -C "$CACHE/bilara-data" rev-parse HEAD)"
echo "sc-data:     $(git -C "$CACHE/sc-data" rev-parse HEAD)"
echo "xml-p5:      $(git -C "$CACHE/cbeta-xml-p5" rev-parse HEAD)"
