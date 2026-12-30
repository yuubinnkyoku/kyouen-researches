#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -r "$tmp"' EXIT
sh "$here/prepare.sh" "$1" "$tmp" "${2:-}"
cp "$here/new36.txt" "$tmp/new36.txt"
PYTHONDONTWRITEBYTECODE=1 python3 "$here/coalesce.py" "$tmp/fixed27" "$tmp/holdout36" "$tmp/fresh36.txt" "$tmp/new36.txt" > "$tmp/coalesce.json"
cmp "$here/coalesce.json" "$tmp/coalesce.json"
g++ -std=c++17 -O2 -I"$tmp" "$here/reuse.cpp" -o "$tmp/reuse"
for i in 1 2 3;do for f in fixed27 holdout36 fresh36.txt new36.txt;do echo "O2 $i $f"; "$tmp/reuse" < "$tmp/$f"; done;done
