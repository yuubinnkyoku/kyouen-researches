#!/usr/bin/env bash
# shv_r35.sh -- second-host verification re-runner for the ranks 3-5 closeout
# verifier kit (research/experiments/n11-ranks35-closeout-verifier-1650z-20261209).
#
# Reproduces the bash side of the 2000z SHV session on any host with a repo
# checkout of the original kit: stages the kit, verifies every staged file
# against the published MANIFEST-sha256, rebuilds the fixtures, runs each
# fixture x2, and compares every re-run output byte-for-byte against the
# published output blobs.
#
# Usage:  bash shv_r35.sh <repo-checkout-root> [workdir]
#   <repo-checkout-root>  a checkout of yuubinnkyoku/kyouen-researches whose
#                         research/experiments/n11-ranks35-closeout-verifier-1650z-20261209/
#                         matches the published MANIFEST-sha256 (main 6fd2caca or later;
#                         the kit has not been modified since publication).
#   [workdir]             scratch dir (default: a fresh mktemp -d).
#
# Note: run_all_r35.sh writes its outputs into <kit>/output/, so the original
# kit is COPIED to the workdir before running; the original checkout is never
# modified. Outputs embed the workdir path in 2 lines per file (see the SHV
# kit's output/alt-path-diff.txt); byte-identity with the published blobs is
# expected only when the copy lives at the same absolute path the authoring
# session used (/home/user/work/r35/kit); at any other path the comparison
# below reports path-line-only differences, which is also a PASS.
set -u
export LC_ALL=C
REPO=${1:?usage: shv_r35.sh <repo-checkout-root> [workdir]}
WORK=${2:-$(mktemp -d)}
SRC="$REPO/research/experiments/n11-ranks35-closeout-verifier-1650z-20261209"
[ -d "$SRC" ] || { echo "FAIL missing kit dir $SRC" >&2; exit 1; }
mkdir -p "$WORK"
if [ -e "$WORK/kit" ]; then
  echo "FAIL $WORK/kit already exists; choose a fresh workdir (cp -r would nest)" >&2
  exit 1
fi
cp -r "$SRC" "$WORK/kit"
cd "$WORK/kit"

echo "== S1 staged-file pins vs published MANIFEST-sha256"
BAD=0
while read -r sha path; do
  case "$path" in output/*) continue ;; esac
  got=$(sha256sum "$path" 2>/dev/null | cut -d' ' -f1)
  if [ "$got" = "$sha" ]; then echo "MATCH  $path"; else echo "MISMATCH $path expected=$sha got=$got"; BAD=$((BAD+1)); fi
done < MANIFEST-sha256

echo "== S2 deterministic fixture rebuild"
bash scripts/build_fixtures_r35.sh >/dev/null || { echo "FAIL fixture build" >&2; exit 1; }

echo "== S3 re-execution x2 per fixture + byte-identity vs the published blobs"
bash scripts/run_all_r35.sh > "$WORK/runner-log.txt" 2>&1 || true
cat "$WORK/runner-log.txt"
# The outputs embed the workdir path in exactly two lines per file ("== lane:"
# and the S6 "found in ... lane*.log" line; see the SHV kit's
# output/alt-path-diff.txt for the session evidence). The path-normalizing
# filter below removes exactly those lines before comparing.
norm() { grep -v -e '^== lane: ' -e '^STATE S6 .* found in ' "$1"; }
for f in output/fixtureE35-run1.txt output/fixtureE35-run2.txt \
         output/fixtureG35-run1.txt output/fixtureG35-run2.txt \
         output/fixtureH35-run1.txt output/fixtureH35-run2.txt; do
  pin=$(awk -v p="$f" '$2==p{print $1}' MANIFEST-sha256)
  pub="$SRC/$f"
  got=$(sha256sum "$f" | cut -d' ' -f1)
  if [ "$got" = "$pin" ]; then
    echo "MATCH  $f sha256=$got (== published pin; byte-identical to the published blob)"
  elif [ -f "$pub" ] && diff <(norm "$pub") <(norm "$f") >/dev/null 2>&1 \
       && ! diff "$pub" "$f" | grep '^[<>]' | grep -vF -e '== lane: ' -e ' found in ' | grep -q .; then
    nd=$(diff "$pub" "$f" | grep -c '^[<>]')
    echo "MATCH(path-lines-only) $f: $nd differing lines, all in the two path-embedding line types (see output/alt-path-diff.txt)"
  else
    echo "MISMATCH $f sha256=$got != published pin $pin (non-path differences present)"
    BAD=$((BAD+1))
  fi
done

echo "== S4 summary"
echo "SHV_R35_BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
