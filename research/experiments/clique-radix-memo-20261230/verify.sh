#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo=$1
tmp=$(mktemp -d)
trap 'rm -r "$tmp"' EXIT
sh "$here/prepare.sh" "$repo" "$tmp" "${2:-}"
sed s/4120261230/4620261230/g "$tmp/holdout.py" > "$tmp/new.py"
python3 "$tmp/new.py" "$tmp/new36.txt" "$tmp/new36.json"
cmp "$tmp/new36.txt" "$here/new36.txt"; cmp "$tmp/new36.json" "$here/new36.json"
sed s/4120261230/4420261230/g "$tmp/holdout.py" > "$tmp/old44.py"
python3 "$tmp/old44.py" "$tmp/re44.txt" "$tmp/re44.json"; cmp "$tmp/re44.txt" "$tmp/fresh36.txt"
python3 - "$tmp/holdout.json" "$tmp/re44.json" "$tmp/new36.json" <<'PY'
import json,sys
def prefixes(p):return {tuple(sorted(r['prefix'])) for rows in json.load(open(p))['suites'] for r in rows}
A,B,C=map(prefixes,sys.argv[1:]);assert len(A)==len(B)==len(C)==36 and not(A&B or A&C or B&C)
print('36+36+36 distinct sampled prefixes')
PY
g++ --version | head -1
for opt in O2 UBSan; do
 if [ "$opt" = O2 ]; then flags=-O2; else flags="-O1 -fsanitize=undefined -fno-sanitize-recover=all"; fi
 for src in clique flatbench; do
  g++ -std=c++17 $flags -I"$tmp" "$here/$src.cpp" -o "$tmp/$src"
 done
 "$tmp/clique" small
 if [ "$opt" = O2 ]; then
  for run in 1 2 3; do for f in fixed27 holdout36 fresh36.txt new36.txt; do
   for exe in clique flatbench; do echo "$opt $run $f $exe"; "$tmp/$exe" < "$tmp/$f"; done
  done; done
 else
  for f in fixed27 holdout36 fresh36.txt new36.txt; do echo "$opt $f"; "$tmp/clique" check < "$tmp/$f"; "$tmp/flatbench" check < "$tmp/$f"; done
 fi
done
