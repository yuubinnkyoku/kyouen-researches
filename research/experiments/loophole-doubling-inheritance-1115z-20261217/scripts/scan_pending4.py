#!/usr/bin/env python3
"""1130z fast-lane driver: complete the 2||q0<=98 loophole classification by
walking minM for the 4 PENDING denominators {70, 86, 90, 98} (K2576) plus
6 anchor denominators {15, 23, 35, 43, 45, 49} re-derived on the same walk.

Definitions (published framework K2554/K2561/K2576):
  - admissible(M, q0): exists residue class rho mod q0 with >=5 reps of M and
    gcd(rho_x, rho_y, q0) == 1
  - minM(q0): smallest admissible M
  - witness M*(q0): smallest M whose admissible classes achieve first(q0)
  - loophole: minM(q0) < M*(q0)  (minM's classes do not achieve first)
  - doubling minimality: minM(2k) == 2*minM(k) for k odd (2||q0)

Walk: windowed ascending enumeration of M = a^2+b^2 (a<=b), exact, memory-light.
MAXCAP = max published witness = 31195034 (q0=90). Since the witness of each
target is admissible, firstAdmissible <= witness <= MAXCAP: the walk is complete
for every target.

Output: out-scan.json (deterministic, sort_keys) + stdout progress.
"""
import json, sys, time
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, symmetry_types, v2

# q0 -> (expected/published minM or witness, published first or None, kind)
TARGETS = {
    15: (571909,   None, 'anchor'),
    23: (386425,   None, 'anchor'),
    35: (5138981,  None, 'anchor'),
    43: (4096105,  None, 'anchor'),
    45: (15597517, None, 'anchor'),
    49: (6255001,  None, 'anchor'),
    70: (10277962, 90,   'pending'),
    86: (8192210,  62,   'pending'),
    90: (31195034, 122,  'pending'),
    98: (12510002, 61,   'pending'),
}
MAXCAP = 31195034
WINDOW = 400000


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
    solved = {}
    pending = dict(TARGETS)
    W = 1
    nM = 0
    nRep5 = 0
    while pending and W <= MAXCAP:
        Wlo, Whi = W, min(W + WINDOW - 1, MAXCAP)
        local = {}
        amax = isqrt(Whi // 2)
        for a in range(0, amax + 1):
            a2 = a * a
            rem_lo = Wlo - a2
            bmin = a if rem_lo <= a2 else isqrt(rem_lo - 1) + 1
            if bmin * bmin < a2:
                bmin = a
            bmax = isqrt(Whi - a2)
            base = local.setdefault
            for b in range(bmin, bmax + 1):
                M = a2 + b * b
                if M < Wlo:
                    continue
                l = base(M, None)
                if l is None:
                    local[M] = [(a, b)]
                else:
                    l.append((a, b))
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
            nRep5 += 1
            reps = full_reps(pairs)
            if len(reps) < 5:
                continue
            for q0 in list(pending):
                d = {}
                for w in reps:
                    rho = (w[0] % q0, w[1] % q0)
                    rl = d.get(rho)
                    if rl is None:
                        d[rho] = [w]
                    else:
                        rl.append(w)
                hit = False
                for rho, rl in d.items():
                    if len(rl) >= 5 and gcd(gcd(rho[0], rho[1]), q0) == 1:
                        hit = True
                        break
                if hit:
                    solved[q0] = M
                    del pending[q0]
                    print(f'  q0={q0}: first admissible M = {M} '
                          f'({time.time()-t0:.1f}s)', flush=True)
        W += WINDOW
    for q0 in pending:
        solved[q0] = None
    print(f'walk done: {nM} sums-of-two-squares M walked, {nRep5} with >=5 reps '
          f'({time.time()-t0:.1f}s)', flush=True)

    # ---- per-target class analysis at the found minM ----
    res = {}
    for q0 in sorted(TARGETS):
        exp, first, kind = TARGETS[q0]
        M = solved[q0]
        rec = {'kind': kind, 'expected': exp, 'publishedFirst': first,
               'firstAdmissible': M, 'matchExpected': M == exp}
        if M is not None:
            reps = full_reps(full_reps_pairs_of(M))
            adm = []
            best = None
            for rho, rl in classes_of(M, q0, reps).items():
                if len(rl) >= 5 and primitive(rho, q0):
                    pts = class_points(rl, q0)
                    s = _min_span5_exact(pts)
                    n = None if s is None else s + 1
                    adm.append({'rho': list(rho), 'size': len(rl),
                                'types': symmetry_types(rho, q0), 'ncut5': n})
                    if n is not None and (best is None or n < best):
                        best = n
            adm.sort(key=lambda r: (r['rho']))
            rec['admissibleClasses'] = adm
            rec['ncut5min'] = best
            rec['v2'] = v2(M)
            if first is not None:
                rec['ncut5minEqualsFirst'] = best == first
                rec['loophole'] = M < exp  # firstAdmissible < published witness
                rec['witnessEqualsMinM'] = M == exp
        res[str(q0)] = rec
        print(q0, json.dumps({k: v for k, v in rec.items()
                              if k != 'admissibleClasses'}), flush=True)

    # ---- doubling minimality from machine-derived values on this walk ----
    dbl = {}
    for k, q0 in [(35, 70), (43, 86), (45, 90), (49, 98)]:
        a, b = solved[k], solved[q0]
        dbl[str(q0)] = {'half': k, 'minM_half': a, 'minM_2k': b,
                        'twoTimesHalf': 2 * a,
                        'doublingMinimalityHolds': b == 2 * a}
        print('doubling', q0, dbl[str(q0)], flush=True)

    out = {'targets': res, 'doubling': dbl, 'maxcap': MAXCAP,
           'walkedM': nM, 'walkedM_ge5reps': nRep5}
    json.dump(out, open('out-scan.json', 'w'), indent=1, sort_keys=True)
    ok = all(r['matchExpected'] for r in res.values() if r['firstAdmissible'] is not None)
    print('ALL EXPECTED MATCH' if ok else 'MISMATCH PRESENT', flush=True)


def full_reps_pairs_of(M):
    """Re-enumerate unordered pairs (a,b), a<=b, a^2+b^2=M (independent of walk)."""
    pairs = []
    r = isqrt(M // 2)
    for a in range(0, r + 1):
        b2 = M - a * a
        if b2 < a * a:
            break
        b = isqrt(b2)
        if b * b == b2:
            pairs.append((a, b))
    return pairs


main()
