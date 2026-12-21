#!/bin/bash
# runs one (q,m,cap) and saves JSON; skips if already present
q=$1; m=$2; cap=$3
out=results/q${q}_m${m}_cap${cap}.json
if [ -f "$out" ]; then echo "skip $out"; exit 0; fi
node enum_mu3m.js $q $m $cap --collect 2>/dev/null > "$out" || { echo "FAIL q=$q m=$m"; rm -f "$out"; exit 1; }
python3 -c "
import json
d = json.load(open('$out'))
print('q=$q m=$m cap=$cap circles', d['circles'], 'nodes', d['nodes'], 'wall_ms', d['wallMs'], 'maximal', d['maximalSizes'], 'mu', d.get('mu'), 'nwit', len(d.get('minWitnesses',[])))"
