#!/usr/bin/env python3
"""1030z driver part B: doubling-minimality scan for 2||q0 denominators and
odd-side minimality verification (windowed enumeration, memory-light).

For each target q0, walk M = a^2+b^2 ascending; the FIRST admissible M
(primitive class mod q0, class size >= 5) is minM(q0). Compare with:
  - 2||q0 targets: predicted minM = 2*minM(q0/2) (doubling image is always
    admissible, so minM(q0) <= 2*minM(q0/2); equality = doubling-minimality)
  - odd targets <= 64: predicted = recorded witness (non-loophole, K2561) or
    published minM (loophole denominators 41/47)
Targets q0 > 64 are OUTSIDE K2561's loophole census: loophole status newly
determined here (loophole := firstAdmissible < publishedWitnessM, i.e. the
minimal admissible M is not the recorded minimal witness).

Output: work/outB-doubling.json
"""
import json, sys, time
from math import isqrt, gcd

CAP = 16500000
WINDOW = 400000

# even 2||q0: q0 -> (2*minM(q0/2), published witness, q0/2)
EVEN = {
    30:  (2 * 571909,  811801,   15),
    38:  (2 * 160225,  None,     19),
    42:  (2 * 929305,  1858610,  21),   # 21 loophole: minM=929305 (published)
    46:  (2 * 386425,  791282,   23),  # 46 loophole (K2561): winner M*=791282, first table has witnessM=None
    50:  (2 * 1623449, 3246898,  25),   # 25 loophole: minM=1623449
    54:  (2 * 1147925, 2295850,  27),
    58:  (2 * 1022125, 2044250,  29),
    66:  (2 * 2166905, 4333810,  33),
    74:  (2 * 2401165, 4802330,  37),
    78:  (2 * 8246005, 18632450, 39),
    82:  (2 * 3788705, 8238050,  41),   # 41 loophole: minM=3788705 (NOT witness 4119025)
    94:  (2 * 5784025, 11568050, 47),   # 47 loophole: minM=5784025 (NOT witness 7193425)
}
# odd minimality verification: expected first admissible M
ODD = {
    23: 386425, 27: 1147925, 29: 1022125, 31: 1050625, 33: 2166905,
    35: 5138981, 37: 2401165, 39: 8246005, 45: 15597517, 47: 5784025,
    49: 6255001,
}


def main():
    t0 = time.time()
    caps = {}
    for q0, (pred, wit, half) in EVEN.items():
        caps[q0] = max(pred, wit) if wit else pred
    for q0, exp in ODD.items():
        caps[q0] = exp
    maxcap = max(caps.values())
    print('targets:', sorted(caps), 'CAP walk to', maxcap)

    solved = {}
    pending = dict(caps)

    W = 1
    nM = 0
    while pending and W <= maxcap:
        Wlo, Whi = W, min(W + WINDOW - 1, maxcap)
        local = {}
        amax = isqrt(Whi // 2)
        for a in range(0, amax + 1):
            a2 = a * a
            rem_lo = Wlo - a2
            bmin = a if rem_lo <= a2 else isqrt(rem_lo - 1) + 1
            if bmin * bmin < a2:
                bmin = a
            bmax = isqrt(Whi - a2)
            for b in range(bmin, bmax + 1):
                M = a2 + b * b
                if M < Wlo:
                    continue
                local.setdefault(M, []).append((a, b))
        for M in sorted(local):
            nM += 1
            pairs = local[M]
            tot = 0
            for (a, b) in pairs:
                if a == 0 or b == 0 or a == b:
                    tot += 4
                else:
                    tot += 8
            if tot < 5:
                continue
            reps = set()
            for (a, b) in pairs:
                sa = (a,) if a == 0 else (a, -a)
                sb = (b,) if b == 0 else (b, -b)
                for x in sa:
                    for y in sb:
                        reps.add((x, y))
                        if a != b:
                            reps.add((y, x))
            reps = sorted(reps)
            if len(reps) < 5:
                continue
            for q0 in list(pending):
                if M > pending[q0]:
                    del pending[q0]
                    solved[q0] = None  # none <= cap (unexpected)
                    print(f'  q0={q0}: NO admissible M <= {caps[q0]} (UNEXPECTED)')
                    continue
                d = {}
                for w in reps:
                    rho = (w[0] % q0, w[1] % q0)
                    d.setdefault(rho, []).append(w)
                hit = False
                for rho, rl in d.items():
                    if len(rl) >= 5 and gcd(gcd(rho[0], rho[1]), q0) == 1:
                        hit = True
                        break
                if hit:
                    solved[q0] = M
                    del pending[q0]
                    print(f'  q0={q0}: first admissible M = {M} ({time.time()-t0:.1f}s)')
        W += WINDOW
    for q0 in pending:
        solved[q0] = None

    out = {'even': {}, 'odd': {}, 'walkedM': nM, 'CAP': CAP,
           'elapsed_s': round(time.time() - t0, 1)}
    for q0, (pred, wit, half) in sorted(EVEN.items()):
        got = solved[q0]
        rec = {'predicted2xMinM': pred, 'publishedWitness': wit, 'half': half,
               'firstAdmissible': got,
               'doublingMinimalityHolds': got == pred if got is not None else None}
        if wit is not None and got is not None:
            rec['witnessExceedsMinAdmissible'] = wit > got
        out['even'][str(q0)] = rec
    for q0, exp in sorted(ODD.items()):
        got = solved[q0]
        out['odd'][str(q0)] = {'expectedMinM': exp, 'firstAdmissible': got,
                               'match': got == exp}
    ok = all(r['match'] for r in out['odd'].values()) and \
         all(r['doublingMinimalityHolds'] for r in out['even'].values() if r['doublingMinimalityHolds'] is not None)
    out['allOddMatch'] = all(r['match'] for r in out['odd'].values())
    json.dump(out, open('outB-doubling.json', 'w'), indent=1, sort_keys=True)
    print(json.dumps(out['even'], indent=1))
    print(json.dumps(out['odd'], indent=1))
    print('elapsed', out['elapsed_s'], 's; walkedM', nM)

main()
