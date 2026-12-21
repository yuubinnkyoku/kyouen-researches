#!/usr/bin/env python3
"""compare_orig58.py — cross-check the complete thin-arc enumeration against
the published 0120z fat-band scan (K2606 kit outputs/scan-case2.json, byte
copy in data/scan-case2-original.json).

Verifies: every published hit (q0, M, m, k) appears in the new scan with
t = k - q0/2 and band 'fat'; reports the extra fat hits (m beyond the
original 30000/q0 cutoff, M <= 9e8) and the thin-arc totals.
Writes outputs/orig58-comparison.json.
"""
import json, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)

def main():
    orig = json.load(open(os.path.join(KIT, 'data', 'scan-case2-original.json')))
    mine = json.load(open(os.path.join(KIT, 'outputs', 'scan-case2-thin.json')))
    oh = orig['hits']
    def okey(h): return (h['q0'], h['M'], h['m'], h['k'] - h['q0'] // 2)
    def mkey(h): return (h['q0'], h['M'], h['m'], h['t'])
    oset = set(map(okey, oh))
    hits = mine['hits']
    fat = [h for h in hits if h['band'] == 'fat']
    thin = [h for h in hits if h['band'] == 'THIN']
    fset = set(map(mkey, fat))
    extra = sorted(fset - oset, key=lambda k: k[1])
    out = {
        'original58Reproduced': oset <= fset,
        'original58': len(oset),
        'fatTotal': len(fat),
        'fatExtraBeyondOriginalMRange': len(extra),
        'fatExtra': [{'q0': k[0], 'm': k[2], 't': k[3], 'M': k[1],
                      'origMMax': 30000 // k[0],
                      'note': 'm > 30000/q0 (original m-range cutoff), M <= 9e8'} for k in extra],
        'thinTotal': len(thin),
        'total': len(hits),
        'parity': {'v2': sum(1 for h in hits if h['v2'] == 1), 'odd': sum(1 for h in hits if h['v2'] == 0)},
        'thinParity': {'v2': sum(1 for h in thin if h['v2'] == 1), 'odd': sum(1 for h in thin if h['v2'] == 0)},
        'byQ0': dict(sorted(Counter(h['q0'] for h in hits).items())),
        'maxQ0WithHit': max(h['q0'] for h in hits),
        'minimal': {
            'overall': min(hits, key=lambda h: h['M']),
            'oddM': min((h for h in hits if h['v2'] == 0), key=lambda h: h['M']),
            'v2': min((h for h in hits if h['v2'] == 1), key=lambda h: h['M']),
        },
        'publishedMins': {'oddM': 86138405, 'v2': 85988890},
        'nearHits': len(mine['nearHits']),
        'scope': 'M <= 9e8, all even q0 4..26832 (max with candidates), all t != 0',
    }
    with open(os.path.join(KIT, 'outputs', 'orig58-comparison.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(json.dumps({'original58Reproduced': out['original58Reproduced'],
                      'fatExtra': out['fatExtraBeyondOriginalMRange'],
                      'thinTotal': out['thinTotal'], 'total': out['total']}))

main()
