#!/bin/bash
# build_gather.sh -- reconstruct the lane output dir into the published
# gather format: "==> <filename> <size>\n" + raw bytes, files in sorted
# order. Deterministic; run from the kit root.
set -u
LANE=/home/user/knowledge/kyouen-research/_n11-209th-class16513-lane
OUT="$1"
: "${OUT:=input/lane-output-gather-16513.txt}"
mkdir -p "$(dirname "$OUT")"
: > "$OUT"
cd "$LANE/output" || exit 1
n=0
for f in $(ls -1 | sort); do
  [ -f "$f" ] || continue
  sz=$(wc -c < "$f")
  printf '==> %s %s\n' "$f" "$sz" >> "$OLDPWD/$OUT"
  cat "$f" >> "$OLDPWD/$OUT"
  n=$((n+1))
done
cd "$OLDPWD"
echo "gathered $n files -> $OUT ($(wc -c < "$OUT") bytes)"
