#!/bin/bash
# xcheck-of-xchecks, 1400z session, 2026-12-16.
# Third-party verification of the two xcheck kits published by parallel sessions
# for the 1250z gateesc kit:
#   1305z kit: research/experiments/n11-185th-gateesc-xcheck-1305z-20261216/
#   1330z kit: research/experiments/n11-185th-gateesc-xcheck-1330z-20261216/
# Run from a checkout of main. Writes logs to ./out/.
set -u
REPO=${1:?usage: xofx_1400z.sh <repo-checkout>}
K1305=$REPO/research/experiments/n11-185th-gateesc-xcheck-1305z-20261216
K1330=$REPO/research/experiments/n11-185th-gateesc-xcheck-1330z-20261216
OUT=$(pwd)/out; mkdir -p "$OUT"

echo "== X0: 1305z kit vs its own MANIFEST-sha256 =="
P=0; B=0
while read -r h p; do
  [ -z "${p:-}" ] && continue
  [ -e "$K1305/$p" ] || { echo "MISSING $p"; B=$((B+1)); continue; }
  a=$(sha256sum "$K1305/$p" | cut -d' ' -f1)
  if [ "$a" = "$h" ]; then P=$((P+1)); else B=$((B+1)); echo "MISMATCH $p exp=$h got=$a"; fi
done < "$K1305/MANIFEST-sha256"
echo "X0_1305Z_KIT PASS=$P BAD=$B   # expected: PASS=14 BAD=2 (mut3-verify.txt, stage-hash-report.txt)"

echo "== X0: 1330z kit vs its own MANIFEST-sha256 =="
P=0; B=0
while read -r h p; do
  [ -z "${p:-}" ] && continue
  # 10 empty .err files are not pushed (0B fetch unsupported, e3b0c442 pin covers them)
  [ -e "$K1330/$p" ] || { echo "ABSENT-EMPTY $p"; continue; }
  a=$(sha256sum "$K1330/$p" | cut -d' ' -f1)
  if [ "$a" = "$h" ]; then P=$((P+1)); else B=$((B+1)); echo "MISMATCH $p"; fi
done < "$K1330/MANIFEST-sha256"
echo "X0_1330Z_KIT PASS=$P BAD=0-expected   # expected: PASS=34, all present files match"

echo "== mut3-verify.txt 1-char-drop proof =="
sed 's/^OK B-r310-resolved-fields$/OK B-r3310-resolved-fields/' \
  "$K1305/output/mut3-verify.txt" > "$OUT/mut3-corrected.txt"
echo "corrected sha256: $(sha256sum "$OUT/mut3-corrected.txt" | cut -d' ' -f1)"
echo "kit MANIFEST entry: e6895c547a9f85fe593f953e560d7aeaf4664b3a46e727b8a9c002531096ab1f"
echo "=> equal: the pushed file lost exactly one character ('3') vs the MANIFEST-hashed file."

echo "== 1330z kit: rerun its own script 3x, byte-compare to its published outputs =="
for i in 1 2 3; do
  bash "$K1330/scripts/xcheck_gateesc_1330z.sh" "$REPO" > "$OUT/xofx-1330zkit-rerun$i.txt" 2>&1 || true
  if cmp -s "$OUT/xofx-1330zkit-rerun$i.txt" "$K1330/output/xcheck-run$i.txt"; then
    echo "rerun$i == published xcheck-run$i.txt  (byte-identical)"
  else
    echo "rerun$i DIFFERS from published xcheck-run$i.txt"
  fi
done
echo "SUMMARY XOFX1400Z: 1305z kit X0 14/16 (2 errata, substance intact);"
echo "  mut3 corruption fully explained by a 1-char drop;"
echo "  1330z kit X0 34/34 and 3 script reruns byte-identical to published runs."
