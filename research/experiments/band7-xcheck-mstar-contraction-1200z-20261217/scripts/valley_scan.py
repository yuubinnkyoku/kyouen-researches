#!/usr/bin/env python3
"""1200z part 2: valley scan — determine M*(q0) (minimal M achieving first)
for the three NEW loopholes 71, 83 (odd sources) and 130 (even).

For loophole q0, minM(q0) does not achieve first; the published witness does
(verified in out-verify.json W2/W1). M* = min{M : ncut5min(M) == first(q0)}.
Scan ALL representable M in (minM, witness] ascending (no FIRSTHIT restriction
— independently re-checks K2560's theorem as a byproduct: the achiever must
land in the FIRSTHIT family 2^s*m, s in {0,1}, m odd with all prime factors
1 mod 4).

Resumable with --from/--to; state merges into out-valley.json.
"""
import json, sys, time, argparse
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/minm-even7-1200z/scripts')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, v2

# q0 -> (minM from out-scan, published first, published witness)
TARGETS = {
    71:  (26884225, 143, 28404025),
    83:  (52145545, 166, 62538325),
    130: (77102386, 124, 87991402),
}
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


def pairs_of(M):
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


def firsthit(M):
    """K2560 FIRSTHIT family: M = 2^s * m, s in {0,1}, m's prime factors all 1 mod 4."""
    if M % 2 == 0:
        M //= 2
        if M % 2 == 0:
            return False
    n = M
    p = 3
    while p * p <= n:
        if n % p == 0:
            if p % 4 != 1:
                return False
            while n % p == 0:
                n //= p
        p += 2
    return n == 1 or n % 4 == 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='frm', type=int, default=1)
    ap.add_argument('--to', dest='to', type=int, default=87991402)
    ap.add_argument('--state', default='out-valley.json')
    args = ap.parse_args()

    t0 = time.time()
    try:
        st = json.load(open(args.state))
    except Exception:
        st = {}
    solved = {int(k): v for k, v in st.get('mstar', {}).items()}
    pending = {q: t for q, t in TARGETS.items()
               if q not in solved and args.frm <= t[2]}

    W = args.frm
    nM = 0
    nAdm = 0
    while pending and W <= args.to:
        Wlo, Whi = W, min(W + WINDOW - 1, args.to)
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
            reps = full_reps(pairs)
            if len(reps) < 5:
                continue
            for q0 in list(pending):
                minM, first, wit = TARGETS[q0]
                if M <= minM:
                    continue
                d = {}
                for w in reps:
                    rho = (w[0] % q0, w[1] % q0)
                    rl = d.get(rho)
                    if rl is None:
                        d[rho] = [w]
                    else:
                        rl.append(w)
                best = None
                hitAny = False
                for rho, rl in d.items():
                    if len(rl) >= 5 and gcd(gcd(rho[0], rho[1]), q0) == 1:
                        hitAny = True
                        pts = class_points(rl, q0)
                        s = _min_span5_exact(pts)
                        if s is not None:
                            n = s + 1
                            if best is None or n < best:
                                best = n
                if hitAny:
                    nAdm += 1
                if best is not None and best <= first:
                    # M achieves first (best == first; < first impossible)
                    solved[q0] = M
                    del pending[q0]
                    print(f'  q0={q0}: M* = {M} (ncut5min {best} == first {first}) '
                          f'({time.time()-t0:.1f}s) FIRSTHIT={firsthit(M)}', flush=True)
                    if not pending:
                        break
        W += WINDOW
    print(f'range [{args.frm},{args.to}] done: {nM} M walked ({nAdm} with admissible '
          f'classes) ({time.time()-t0:.1f}s); unsolved: {sorted(pending)}', flush=True)

    res = {}
    for q0 in sorted(TARGETS):
        minM, first, wit = TARGETS[q0]
        M = solved.get(q0)
        rec = {'minM': minM, 'first': first, 'publishedWitness': wit, 'mstar': M}
        if M is not None:
            reps = full_reps(pairs_of(M))
            adm = []
            for rho, rl in classes_of(M, q0, reps).items():
                if len(rl) >= 5 and primitive(rho, q0):
                    pts = class_points(rl, q0)
                    s = _min_span5_exact(pts)
                    adm.append({'rho': list(rho), 'size': len(rl),
                                'ncut5': None if s is None else s + 1})
            adm.sort(key=lambda r: r['rho'])
            rec['admissibleClasses'] = adm
            rec['ncut5min'] = min((c['ncut5'] for c in adm if c['ncut5'] is not None), default=None)
            rec['witnessIsMinimal'] = (M == wit)
            rec['firsthit'] = firsthit(M)
            rec['v2'] = v2(M)
        res[str(q0)] = rec
    out = {'mstar': {str(k): v for k, v in sorted(solved.items())},
           'targets': res, 'range': [args.frm, args.to],
           'walkedM_this_run': nM, 'unsolved': sorted(pending)}
    json.dump(out, open(args.state, 'w'), indent=1, sort_keys=True)
    for q0 in sorted(TARGETS):
        print(q0, json.dumps({k: v for k, v in res[str(q0)].items()
                              if k != 'admissibleClasses'}), flush=True)


main()
