#!/bin/sh
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd);tmp=$(mktemp -d);trap 'rm -r "$tmp"' EXIT
sh "$2/prepare.sh" "$1" "$tmp" "$3"
cp "$2/clique.cpp" "$2/flat.inc" "$2/new36.txt" "$tmp/"
(cd "$tmp";sha256sum -c "$here/input.sha256")
sed -i 's/if constexpr(R==2){for(W rem=full;/if constexpr(R==-1){}else if constexpr(R==2){for(W rem=full;/' "$tmp/flat.inc"
sed 's/4120261230/4720261231/g' "$tmp/holdout.py" > "$tmp/h.py"
python3 "$tmp/h.py" "$tmp/hybrid36.txt" "$tmp/hybrid36.json"
cmp "$tmp/hybrid36.txt" "$here/hybrid36.txt";cmp "$tmp/hybrid36.json" "$here/hybrid36.json"
cp "$here/test36.txt" "$tmp/test36.txt"
python3 - "$tmp/hybrid36.json" "$tmp/holdout.json" "$2/new36.json" "$3/fresh36.json" "$here/test36.json" <<'PY'
import json,sys
def prefixes(path):return {tuple(sorted(r['prefix'])) for s in json.load(open(path))['suites'] for r in s}
new=prefixes(sys.argv[1]);assert len(new)==36 and all(not new & prefixes(p) for p in sys.argv[2:])
PY
for cc in O2 UBSan;do
 if [ "$cc" = O2 ];then opts=-O2;else opts="-O1 -fsanitize=undefined -fno-sanitize-recover=all";fi
 g++ -std=c++17 $opts -I"$tmp" "$here/hybrid.cpp" -o "$tmp/run"
 "$tmp/run" codec
 "$tmp/run" small
 for f in fixed27 holdout36 fresh36.txt new36.txt test36.txt hybrid36.txt;do echo "$cc check $f";"$tmp/run" check < "$tmp/$f";done
 if [ "$cc" = O2 ];then for i in 1 2 3;do for f in fixed27 holdout36 fresh36.txt new36.txt test36.txt hybrid36.txt;do echo "$cc $i $f";"$tmp/run" < "$tmp/$f";done;done;fi
done
