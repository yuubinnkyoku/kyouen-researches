#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
tmp=$(mktemp -d);trap 'rm -r "$tmp"' EXIT
repo=$1
p46=$2
p44=${3:-}
sh "$p46/prepare.sh" "$repo" "$tmp" "$p44"
cp "$p46/clique.cpp" "$tmp/clique.cpp"
cp "$p46/flat.inc" "$tmp/flat.inc"
cp "$p46/new36.txt" "$tmp/new36.txt"
(cd "$tmp"; sha256sum -c "$here/input.sha256")
sed -i 's/if constexpr(R==2){for(W rem=full;/if constexpr(R==-1){}else if constexpr(R==2){for(W rem=full;/' "$tmp/flat.inc"
grep -q 'constexpr(R==-1)' "$tmp/flat.inc"
sed 's/4120261230/4720261230/g' "$tmp/holdout.py" > "$tmp/new.py"
python3 "$tmp/new.py" "$tmp/test36.txt" "$tmp/test36.json"
cmp "$tmp/test36.txt" "$here/test36.txt";cmp "$tmp/test36.json" "$here/test36.json"
python3 - "$tmp/test36.json" "$tmp/holdout.json" "$p46/new36.json" "$p44/fresh36.json" <<'PY'
import json,sys
def prefixes(path):return {tuple(sorted(r['prefix'])) for s in json.load(open(path))['suites'] for r in s}
new=prefixes(sys.argv[1]);assert len(new)==36 and all(not new & prefixes(p) for p in sys.argv[2:])
PY
g++ --version | head -1
g++ -std=c++17 -O2 -I"$tmp" "$here/cache.cpp" -o "$tmp/run"
"$tmp/run" key
for it in 1 2 3; do for f in fixed27 holdout36 fresh36.txt new36.txt test36.txt;do echo "O2 $it $f";"$tmp/run" < "$tmp/$f";done;done
g++ -std=c++17 -O1 -fsanitize=undefined -fno-sanitize-recover=all -I"$tmp" "$here/cache.cpp" -o "$tmp/run"
"$tmp/run" key
for f in fixed27 holdout36 fresh36.txt new36.txt test36.txt;do echo "UBSan $f";"$tmp/run" check < "$tmp/$f";done
