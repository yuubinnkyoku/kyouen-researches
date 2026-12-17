#!/usr/bin/env python3
"""valley5.py — M* (minimal witness) determination for the loopholes determined
by the band8 scan, by full valley walk [minM, witnessM].

For a loophole q0, minM is the smallest admissible M (primitive >=5 class)
but its classes fail first(q0); the published witness W achieves first.
M*(q0) = the smallest admissible M whose ncut5min == first(q0).
Since any achiever is admissible and W is an achiever,
M* in [minM, W]; walking the whole valley determines M* exactly and
enumerates every intermediate carrier (admissible M with ncut5min > first).

Anchors: 71, 83, 130 re-derived on the same walk (expected M* values from
K2580: 28404025, 62538325, 87991402; a mismatch is a KILL).
New: 81, 89, 162, 178, 194 (minM/witness/first from out-scan4.json +
published tables).

Full parity (all M, direct class computation mod q0) — independent of the
doubling bijection used by scan4 for even targets.
Output: out-valley5.json (deterministic).
"""
import json, sys, time
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/band8')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, v2

# q0 -> (minM, witnessM, first, expectedM* or None)
VAL = {
    71:  (26884225, 28404025, 143, 28404025),
    83:  (52145545, 62538325, 166, 62538325),
    130: (77102386, 87991402, 124, 87991402),
    81:  (88039625, 102253385, 204, None),
    89:  (62840245, 65605465, 172, None),
    162: (176079250, 178623250, 139, None),
    178: (125680490, 131210930, 108, None),
    194: (154136450, 184512050, 113, None),
}
WINDOW = 400000

def pairs_in(lo, hi):
    """unordered pairs (a,b), a<=b, lo <= a^2+b^2 <= hi"""
    local = {}
    amax = isqrt(hi // 2)
    for a in range(0, amax + 1):
        a2 = a * a
        rem_lo = lo - a2
        bmin = a if rem_lo <= a2 else isqrt(rem_lo - 1) + 1
        if bmin * bmin < a2:
            bmin = a
        bmax = isqrt(hi - a2)
        for b in range(bmin, bmax + 1):
            M = a2 + b * b
            if M < lo:
                continue
            local.setdefault(M, []).append((a, b))
    return local

def full_reps(pairs):
    out = set()
    for (a, b) in pairs:
        sa = (a,) if a == 0 else (a, -a)
        sb = (b,) if b == 0 else (b, -b)
        for x in sa:
            for y in sb:
                out.add((x, y))
                if a != b:
                    out.add((y, x))
    return sorted(out)

def main():
    t0 = time.time()
    res = {}
    for q0 in sorted(VAL):
        minM, wit, first, exp = VAL[q0]
        carriers = []
        achievers = []
        Mstar = None
        walked = 0
        adm = 0
        lo = minM
        while lo <= wit:
            hi = min(lo + WINDOW - 1, wit)
            local = pairs_in(lo, hi)
            for M in sorted(local):
                walked += 1
                if M < minM or M > wit:
                    continue
                pairs = local[M]
                tot = 0
                for (a, b) in pairs:
                    if a == 0 or b == 0 or a == b:
                        tot += 4
                    else:
                        tot += 8
                if tot < 20:
                    continue  # orbit-lemma filter (theorem, q0 >= 3)
                reps = full_reps(pairs)
                if len(reps) != tot:
                    raise SystemExit(f'rep mismatch M={M}')
                best = None
                bestRho = None
                isAdm = False
                for rho, rl in classes_of(M, q0, reps).items():
                    if len(rl) >= 5 and primitive(rho, q0):
                        isAdm = True
                        s = _min_span5_exact(class_points(rl, q0))
                        n = None if s is None else s + 1
                        if n is not None and (best is None or n < best):
                            best = n
                            bestRho = list(rho)
                if not isAdm:
                    continue
                adm += 1
                if best == first:
                    achievers.append({'M': M, 'ncut5min': best, 'rho': bestRho})
                    if Mstar is None:
                        Mstar = M
                else:
                    carriers.append({'M': M, 'ncut5min': best, 'v2': v2(M)})
            lo = hi + 1
        rec = {'minM': minM, 'witness': wit, 'first': first,
               'Mstar': Mstar, 'expectedMstar': exp,
               'anchorMatch': None if exp is None else (Mstar == exp),
               'walkedM': walked, 'admissibleM': adm,
               'nCarriers': len(carriers), 'carriers': carriers,
               'nAchievers': len(achievers),
               'witnessAchieves': any(a['M'] == wit for a in achievers),
               'achievers': achievers}
        res[str(q0)] = rec
        print(f'q0={q0}: M*={Mstar} (expected {exp}), carriers={len(carriers)}, '
              f'achievers={len(achievers)}, walkedM={walked}, adm={adm} '
              f'({time.time()-t0:.1f}s)', flush=True)
    json.dump(res, open('out-valley5.json', 'w'), indent=1, sort_keys=True)
    print('done', flush=True)

main()
