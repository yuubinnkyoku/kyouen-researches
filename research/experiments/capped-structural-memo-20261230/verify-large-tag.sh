#!/bin/sh
# Synthetic complete rank-three constraint: at most two moves can be selected, no unknown search.
set -eu
here=$(CDPATH= cd -- "$(dirname "$0")" && pwd);tmp=$(mktemp -d);trap 'rm -r "$tmp"' EXIT
sh "$2/prepare.sh" "$1" "$tmp" "$3";cp "$2/clique.cpp" "$2/flat.inc" "$2/new36.txt" "$tmp/"
(cd "$tmp";sha256sum -c "$here/input.sha256")
sed -i 's/if constexpr(R==2){for(W rem=full;/if constexpr(R==-1){}else if constexpr(R==2){for(W rem=full;/' "$tmp/flat.inc"
python3 - <<'PY' > "$tmp/synth"
from itertools import combinations
print(2)
for n in (19,20):
 es=[sum(1<<i for i in t) for t in combinations(range(n),3)]
 print(0,n,len(es),*es)
PY
g++ -std=c++17 -O1 -fsanitize=undefined -fno-sanitize-recover=all -I"$tmp" "$here/hybrid.cpp" -o "$tmp/go"
"$tmp/go" check < "$tmp/synth"
