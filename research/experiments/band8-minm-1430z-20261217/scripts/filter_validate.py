#!/usr/bin/env python3
"""Filter validation: compare the orbit-lemma-filtered walk against an
UNFILTERED windowed walk (scan3_band7.py logic verbatim, independent of the
filter) for 13 small q0 values, cap 11000000. Both walks must find the same
firstAdmissible for every q0. Plus negative control: M with 5 <= r2 < 20
must have no primitive >=5 class for a probe set of q0.

NOTE (own-bug disclosure): an earlier version of this validator used the
published M* (minimal witness) values for loophole denominators {41,47,53}
as if they were minM; for loopholes M* > minM (e.g. M*(41)=4119025 while
minM(41)=3788705, M*(47)=7193425 while minM(47)=5784025). The unfiltered
walk here is the ground truth; minM(53)=10414625 matches the published
minq-table value (K2577).
"""
import sys
from math import isqrt, gcd
from collections import Counter
sys.path.insert(0, '/home/user/work/band8')
from wv2core import classes_of, primitive, reps_of

QS = [3, 5, 9, 11, 13, 15, 19, 21, 25, 41, 46, 47, 53]
CAP = 11000000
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

def walk(filtered):
    pending = set(QS)
    found = {}
    W = 1
    nM = 0
    while pending and W <= CAP:
        Wlo, Whi = W, min(W + WINDOW - 1, CAP)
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
            if filtered and tot < 20:
                continue
            if tot < 5:
                continue
            reps = full_reps(pairs)
            if len(reps) < 5:
                continue
            for q0 in sorted(pending):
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
                    found[q0] = M
                    pending.discard(q0)
        W += WINDOW
    return found, nM

def main():
    import time
    t0 = time.time()
    un, nMu = walk(False)
    t1 = time.time()
    fl, nMf = walk(True)
    t2 = time.time()
    print(f'unfiltered: {nMu} M walked ({t1-t0:.1f}s)', flush=True)
    print(f'filtered:   {nMf} M walked ({t2-t1:.1f}s)', flush=True)
    ok = True
    for q in QS:
        a, b = un.get(q), fl.get(q)
        m = (a == b and a is not None)
        ok = ok and m
        print(f'q0={q}: unfiltered={a} filtered={b} {"OK" if m else "MISMATCH"}',
              flush=True)
    # negative control
    probe_q0 = [65, 75, 83, 87, 99, 130, 150, 198, 3, 41]
    bad = 0
    tested = 0
    Ms = []
    W = 1
    while len(Ms) < 2000 and W <= 20000000:
        for M in range(W, W + WINDOW, 7):
            reps = reps_of(M)
            if 5 <= len(reps) < 20:
                Ms.append(M)
                if len(Ms) >= 2000:
                    break
        W += WINDOW
    for M in Ms:
        reps = reps_of(M)
        for q0 in probe_q0:
            for rho, rl in classes_of(M, q0, reps).items():
                if len(rl) >= 5 and primitive(rho, q0):
                    bad += 1
                    print(f'NEGATIVE-CONTROL VIOLATION M={M} q0={q0} rho={rho}',
                          flush=True)
        tested += 1
    print(f'negative control: {tested} M with 5<=r2<20 x {len(probe_q0)} q0: '
          f'{bad} violations (expect 0)', flush=True)
    print('ALL OK' if (ok and bad == 0) else 'FAILURE', flush=True)
    sys.exit(0 if (ok and bad == 0) else 1)

main()
