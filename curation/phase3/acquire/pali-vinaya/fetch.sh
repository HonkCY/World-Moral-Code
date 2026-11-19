#!/usr/bin/env bash
# Phase 3 acquisition, group pali-vinaya: download (or reuse) the raw sources into
# .cache/sources/pali-vinaya/.  Idempotent: nothing that is already cached is fetched again.
#
#   bash curation/phase3/acquire/pali-vinaya/fetch.sh
#   python3 -I curation/phase3/acquire/pali-vinaya/build.py
#
# Sources (bulk git downloads, no page scraping):
#   * github.com/suttacentral/bilara-data, branch `published`: shallow, blob-less, sparse clone of
#       root/pli/ms/vinaya            Pali root text (Mahāsaṅgīti edition)
#       translation/en/brahmali/vinaya  Bhikkhu Brahmali's English translation (CC0)
#       html/pli/ms/vinaya            markup templates (section / heading / rule structure only)
#       reference/pli/ms/vinaya       page references of printed editions (PTS volume.page)
#       _publication*, LICENSE.md, root/en/site/licensing_root-en-site.json  (licence statements)
#     The Parivāra (pli-tv-pvr) is excluded from the sparse checkout: it is out of scope.
#   * github.com/suttacentral/suttacentral (site code), only LICENSE.md and the licensing page
#     component, to confirm where the licensing strings come from.
#   * suttacentral.net/robots.txt and the /licensing page shell (a JS app; its text is the
#     bilara-data file root/en/site/licensing_root-en-site.json listed above).
#
# The commit used for the published corpus is recorded in data/corpus/sources/*.json; build.py
# reads it from the cached clone.  To reproduce exactly on an empty cache, run this script with
# PIN=<sha> (e.g. PIN=b8defc2a2297f07c69afd71f38226c4b6e4de461).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../../../.." && pwd)"
CACHE="$ROOT/.cache/sources/pali-vinaya"
UA="cekb-corpus-fetcher/0.3 (personal non-commercial research)"
mkdir -p "$CACHE"

if [ ! -d "$CACHE/bilara-data/.git" ]; then
  git -c http.userAgent="$UA" clone --filter=blob:none --no-checkout --depth 1 --branch published \
      https://github.com/suttacentral/bilara-data.git "$CACHE/bilara-data"
  if [ -n "${PIN:-}" ]; then
    git -C "$CACHE/bilara-data" -c http.userAgent="$UA" fetch --depth 1 origin "$PIN"
  fi
  git -C "$CACHE/bilara-data" sparse-checkout init --no-cone
  cat > "$CACHE/bilara-data/.git/info/sparse-checkout" <<'EOF'
/LICENSE.md
/README.md
/_publication.json
/_publication-v2.json
/_author.json
/_edition.json
/_project.json
/_project-v2.json
/root/pli/ms/vinaya/
!/root/pli/ms/vinaya/pli-tv-pvr/
/translation/en/brahmali/vinaya/
!/translation/en/brahmali/vinaya/pli-tv-pvr/
/html/pli/ms/vinaya/
!/html/pli/ms/vinaya/pli-tv-pvr/
/reference/pli/ms/vinaya/
!/reference/pli/ms/vinaya/pli-tv-pvr/
/_publication/en/brahmali/
/root/en/site/licensing_root-en-site.json
EOF
  if [ -n "${PIN:-}" ]; then
    git -C "$CACHE/bilara-data" -c http.userAgent="$UA" checkout "$PIN"
  else
    git -C "$CACHE/bilara-data" -c http.userAgent="$UA" checkout published
  fi
fi

if [ ! -d "$CACHE/sc-site/.git" ]; then
  git -c http.userAgent="$UA" clone --filter=blob:none --no-checkout --depth 1 \
      https://github.com/suttacentral/suttacentral.git "$CACHE/sc-site"
  git -C "$CACHE/sc-site" sparse-checkout init --no-cone
  printf '/LICENSE.md\n/client/elements/static/sc-static-licensing.js\n' \
      > "$CACHE/sc-site/.git/info/sparse-checkout"
  git -C "$CACHE/sc-site" -c http.userAgent="$UA" checkout
fi

mkdir -p "$CACHE/web"
if [ ! -f "$CACHE/web/robots.txt" ]; then
  curl -sS -A "$UA" -o "$CACHE/web/robots.txt" https://suttacentral.net/robots.txt
  sleep 1
fi
if [ ! -f "$CACHE/web/licensing.html" ]; then
  curl -sS -A "$UA" -o "$CACHE/web/licensing.html" https://suttacentral.net/licensing
fi
echo "cache ready: $CACHE"
