#!/bin/sh
# Deterministic regeneration of all outputs of the hyperoval-section kit.
# Requires python3; optionally zig 0.13.0 (zig c++ -std=c++20 -O2) to rebuild
# the third_party gfcap census tool. ZIG can be supplied via env var;
# otherwise a zig on PATH or next to the kit root is used.
set -e
KITROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$KITROOT"
mkdir -p out
if [ -z "$ZIG" ]; then
  if command -v zig >/dev/null 2>&1; then ZIG=zig; fi
fi
if [ -z "$ZIG" ]; then
  for c in "$KITROOT/zig-linux-x86_64-0.13.0/zig" "$KITROOT/../zig-linux-x86_64-0.13.0/zig" "$HOME/zig/zig-linux-x86_64-0.13.0/zig" "$HOME/kf22/zig-linux-x86_64-0.13.0/zig"; do
    if [ -x "$c" ]; then ZIG="$c"; break; fi
  done
fi
if [ -z "$ZIG" ]; then echo "zig not found; set ZIG=/path/to/zig" >&2; exit 1; fi
"$ZIG" c++ -std=c++20 -O2 -o third_party/gfcap third_party/gfcap.cc
python3 scripts/gen_witness.py > out/gen_witness.log 2>&1
python3 scripts/verify_hyperoval.py > out/verify_hyperoval.log 2>&1
tail -n 1 out/verify_hyperoval.log
python3 scripts/verify_ag_independent.py > out/verify_ag_independent.log 2>&1
tail -n 1 out/verify_ag_independent.log
# census cross-check e=2..6 (gfcap census buffers k<=96; e=7 k=130 not run through it)
for e in 2 3 4 5 6; do
  case $e in
    2) mod="1,1,0";;
    3) mod="1,1,0,1";;
    4) mod="1,1,0,0,1";;
    5) mod="1,0,1,0,0,1";;
    6) mod="1,1,0,0,0,0,1";;
  esac
  ids=$(python3 -c "import json;d=json.load(open('out/hyperoval_section_witnesses.json'));print(' '.join(map(str,[r for r in d if r['q']==2**$e][0]['ids'])))")
  ./third_party/gfcap 2 $e "$mod" census $(((1<<e)+2)) $ids > out/census_e$e.log 2>&1
  grep RESULT out/census_e$e.log
done
if [ -f MANIFEST-sha256.txt ]; then
  ( cd "$KITROOT" && grep -v 'MANIFEST-sha256.txt$' MANIFEST-sha256.txt | while read -r sha path; do
      actual=$(sha256sum "$path" | cut -d' ' -f1)
      if [ "$sha" != "$actual" ]; then echo "FRESH-RUN-FAIL $path $sha $actual"; exit 1; fi
    done )
  echo FRESH-RUN-OK
else
  echo "no MANIFEST present; outputs regenerated (first run)"
fi
