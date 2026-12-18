#!/usr/bin/env python3
# analyze_winners.py — winner analysis for merged main enumerations.
# Winners = configs achieving the global minSpan5. Reports: winner count,
# winner M values (factorization + square test), a representative witness
# (smallest M, then lexicographic g), whether every winner has ncut5=first,
# and the D4-orbit structure of winner centers g (orbits under the 8-element
# dihedral group acting on the plane; an orbit is "closed" if all 8 D4 images
# of g appear among the winners).
# Usage: python3 analyze_winners.py merged1.json [merged2.json ...] [--json out]
import json, sys
from math import isqrt

def factor(n):
    f = {}
    m = n
    p = 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f

def d4_images(gx, gy):
    return [(gx, gy), (-gx, gy), (gx, -gy), (-gx, -gy),
            (gy, gx), (-gy, gx), (gy, -gx), (-gy, -gx)]

def canon(gx, gy):
    return min(tuple(t) for t in d4_images(gx, gy))

def main():
    args = sys.argv[1:]
    outpath = None
    files = []
    i = 0
    while i < len(args):
        if args[i] == '--json':
            outpath = args[i + 1]; i += 2
        else:
            files.append(args[i]); i += 1
    result = {}
    for f in files:
        d = json.load(open(f))
        q0, s = d['q0'], d['s']
        configs = d['configs']
        gmin = min(c['minSpan5'] for c in configs)
        winners = [c for c in configs if c['minSpan5'] == gmin]
        first = gmin + 1
        mvals = {}
        for c in winners:
            fac = factor(c['M'])
            sq = all(e % 2 == 0 for e in fac.values())
            mvals.setdefault(str(c['M']), {'fac': fac, 'square': sq, 'count': 0})
            mvals[str(c['M'])]['count'] += 1
        rep = sorted(winners, key=lambda c: (c['M'], c['g'][0], c['g'][1]))[0]
        rfac = factor(rep['M'])
        orbits = {}
        for c in winners:
            orbits.setdefault(canon(c['g'][0], c['g'][1]), []).append(c['g'])
        orbit_sizes = sorted(len(v) for v in orbits.values())
        orbits_closed = all(len(v) == 8 for v in orbits.values())
        result[f] = {
            'q0': q0, 's': s, 'verdict': d.get('verdict'),
            'configsFound': len(configs),
            'circlesWith5Plus': d.get('circlesWith5Plus'),
            'minSpan5': gmin, 'first': first,
            'nWinnerConfigs': len(winners),
            'winnerMValues': mvals,
            'nD4Orbits': len(orbits),
            'orbitSizes': orbit_sizes,
            'orbitsClosed': orbits_closed,
            'rep': {
                'g': rep['g'], 'M': rep['M'], 'fac': rfac,
                'square': all(e % 2 == 0 for e in rfac.values()),
                'minSpan5': rep['minSpan5'], 'nPoints': rep['nPoints'],
                'points': rep['points'], 'subset': rep['subset'],
            },
            'allWinnersNcut5EqFirst': all(c['minSpan5'] + 1 == first for c in winners),
        }
    print(json.dumps(result, indent=1))
    if outpath:
        with open(outpath, 'w') as fh:
            json.dump(result, fh, indent=1)
            fh.write('\n')

if __name__ == '__main__':
    main()
