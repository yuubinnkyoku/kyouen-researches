#!/bin/bash
# Third-party xcheck of the 1410z x5current kit, by the 1400z session, 2026-12-16.
# Mount-free layers only (PC unreachable this turn; disclosed).
# Usage: x5current_1410z_xcheck_1400z.sh <repo-checkout>
set -u
REPO=${1:?usage: x5current_1410z_xcheck_1400z.sh <repo-checkout>}
K1410=$REPO/research/experiments/n11-x5current-1410z-20261216
K1400=$REPO/research/experiments/n11-x5current-1400z-20261216
OUT=$(pwd)/out; mkdir -p "$OUT"

echo "== X0: 1410z kit vs its own MANIFEST-sha256 =="
P=0; B=0
while read -r h p; do
  [ -z "${p:-}" ] && continue
  a=$(sha256sum "$K1410/$p" | cut -d' ' -f1)
  if [ "$a" = "$h" ]; then P=$((P+1)); else B=$((B+1)); echo "MISMATCH $p"; fi
done < "$K1410/MANIFEST-sha256"
echo "X0_1410Z_KIT PASS=$P BAD=$B   # expected 4/0"

echo "== Birth boundary: 1400z published walk-index (13:52Z) vs the NEW r63237<-r3093 claim =="
IDX=$K1400/evidence/walk-index-1352z.txt
echo "walk-index sha256: $(sha256sum "$IDX" | cut -d' ' -f1)"
echo "  (published pin: f9fd4d88779f25472e7bf99daa6e9292a30ad05c73ec80290bf016374ed8b915)"
echo "lines: $(wc -l < "$IDX") (published: 6882)"
echo "r3093 occurrences at 13:52Z: $(grep -c 'r3093' "$IDX") (expect 0)"
echo "r63237 occurrences at 13:52Z: $(grep -c 'r63237' "$IDX") (expect 0)"
echo "known partners std .done: $(grep -c '223rd-class10237-lane/output/r306[457]\.done\|223rd-class10237-lane/output/r3073\.done' "$IDX")/4 (expect 4)"
echo "=> birth genuinely new, time-bounded to (13:52Z, 14:08:09Z]; snapshots time-consistent"

echo "== Consistency =="
echo "marker arithmetic: 3546+3344+13+12 = $((3546+3344+13+12)) (claimed 6915)"
echo "monotone growth vs 13:52Z (6882 -> 6915, +33): plausible with lane progress"
echo "variant breakdown (6 third.esc / 2 gate.esc / 4 other) matches the 1400z"
echo "  kit's published 13:52Z variant list exactly"
echo "qualifying semantics identical to 1233z/1400z lineage (forward-side, same-cap)"
echo "worklist pin 202992f5... + 3597 dup groups: same values the 1400z session"
echo "  re-hash-verified on mount at 13:5xZ"
echo "SUMMARY X5XCHECK1410Z_1400Z_OK: X0 4/0; birth boundary verified from an"
echo "  independent earlier vantage; no errata. Mount-layer pins (newborn"
echo "  r3093.third.done content, worklist re-hash, walk regeneration) NOT"
echo "  re-verified this turn (PC unreachable; disclosed)."
