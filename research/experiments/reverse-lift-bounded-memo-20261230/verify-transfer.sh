#!/bin/sh
# Use a checkout with the pinned objects; non-destructive temp build outside the checkout.
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
repo=$1
tmp=$(mktemp -d)
trap 'rm -r "$tmp"' EXIT
r=research/experiments
grab(){ hash=$1; out=$2; git -C "$repo" cat-file blob "$hash" > "$tmp/$out"; test "$(git -C "$repo" hash-object "$tmp/$out")" = "$hash"; }
grab 97fb64b1dfcb4758dd39cd6c5ee7e26db7286212 k8122.cpp
sed '/^struct Counts/,$d' "$tmp/k8122.cpp" > "$tmp/k8122_subset.inc"
grab 66038db1355af181501aa50663945cd9f7eeed4e lut.cpp
sed '/^int main()/,$d' "$tmp/lut.cpp" > "$tmp/lut_subset.inc"
grab 559e784e0389d814216f19b3a99686fe866f8fcb dispatch.cpp
sed '/^int main()/,$d' "$tmp/dispatch.cpp" > "$tmp/dispatch_subset.inc"
grab ec275be1122f6fd35ded2f5724eb4fea0ebfaa50 bench.cpp
grab 7273772f8391b11c3a5a4f91fe43949ad766cb33 kyouen_residual_micro.hpp
grab c22c52e69517a1c8b216816c95f03649225de154 fixed27
grab 001d46c2ea8c834a03210b175fb7dabce9206676 holdout36
grab 710fbea29d721276fd2cf956c0240a6060c4554c k8125.cpp
sed -n '/^struct Perm {/,/^};/p' "$tmp/k8125.cpp" > "$tmp/perm.inc"
grab 37f8f1da97f3a8c72d8f8c6eee790cff2b563d17 holdout.py
grab 24fdd8de0deb06b40dc485af36d4dd008c58159b holdout.json
sed 's/4120261230/4420261230/g' "$tmp/holdout.py" > "$tmp/fresh.py"
python3 "$tmp/fresh.py" "$tmp/new.txt" "$tmp/new.json"
cmp "$tmp/new.txt" "$here/fresh36.txt"; cmp "$tmp/new.json" "$here/fresh36.json"
python3 - "$tmp/holdout.json" "$tmp/new.json" <<'PY'
import json,sys
def states(f):return {tuple(sorted(row['prefix'])) for suite in json.load(open(f))['suites'] for row in suite}
old,new=map(states,sys.argv[1:]);assert len(old)==len(new)==36 and not old&new
PY
g++ -std=c++17 -O2 -I"$tmp" "$here/transfer.cpp" -o "$tmp/run"
for i in 1 2 3; do echo "O2 process $i fresh36"; "$tmp/run" < "$tmp/new.txt"; done
g++ -std=c++17 -O1 -fsanitize=undefined -fno-sanitize-recover=all -I"$tmp" "$here/transfer.cpp" -o "$tmp/run"
echo "UBSan fresh36"; "$tmp/run" check < "$tmp/new.txt"
