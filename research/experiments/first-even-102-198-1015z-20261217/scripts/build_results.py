#!/usr/bin/env python3
"""Build results.json (winner circle + subset per target) from the merged
main-run outputs in outputs/main/Q*.json. The winning subset is taken from
the configs array (circle with g == minSpan5Circle.g and minSpan5 equal to
the global min)."""
import json, glob, sys

outdir = sys.argv[1] if len(sys.argv) > 1 else 'outputs/main'
res = []
for f in sorted(glob.glob(outdir + '/Q*.json'), key=lambda p: int(p.split('Q')[1].split('.')[0])):
    d = json.load(open(f))
    Q = d['q0']
    ms = d['minSpan5OverCircles']; mc = d['minSpan5Circle']
    sub = None
    for c in d['configs']:
        if c['minSpan5'] == ms and c['g'] == mc['g']:
            sub = c['subset']; break
    assert sub is not None, Q
    res.append({'Q': Q, 's': d['s'], 'minSpan5': ms, 'first': ms + 1,
                'g': mc['g'], 'M': mc['M'], 'subset': sub})
json.dump(res, open('results.json', 'w'), indent=1)
print('targets:', len(res))
