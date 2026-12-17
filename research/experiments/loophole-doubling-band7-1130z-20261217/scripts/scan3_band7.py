#!/usr/bin/env python3
"""1130z fast-lane driver part 3: even-band Q=102..198 loophole determination
for the 7 remaining values with winM <= 1.05e8, PLUS the minM of their odd
halves {65, 69, 71, 73, 77, 79, 83} (outside the published minq table q0<=64)
on the same walk, giving 7 more doubling-minimality data points.

Targets (kind band: Q=2k even-band value, cap=winM; kind half: odd source,
cap=published witness):
  band: 142, 158, 146, 138, 130, 154, 166   (winM 5.4e7..1.04e8)
  half:  65, 69, 71, 73, 77, 79, 83          (witness 2.8e7..6.25e7)
MAXCAP = 104291090 (max winM). Every target's published witness/winM is
admissible, so firstAdmissible <= cap: the walk is complete per target.

Resumable: --from/--to; state file out-scan3.json; incremental progress
saved to out-scan3.json.progress after every window (timeout-safe).
Output: out-scan3.json (deterministic).

REBUILD NOTE: this file was rebuilt verbatim after an environment reset
(12:01Z) from the session record; the pre-reset run's values are the
expected values for the rebuild re-run (determinism cross-check).
"""
import json, sys, time, argparse
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, symmetry_types, v2, reps_of

# q0 -> (cap, published first, published witness/winM, kind, winMhalf or None)
TARGETS = {
    65:  (38551193,  160, 38551193,  'half', None),
    69:  (30363125,  156, 30363125,  'half', None),
    71:  (28404025,  143, 28404025,  'half', None),
    73:  (29995225,  147, 29995225,  'half', None),
    77:  (51323185,  155, 51323185,  'half', None),
    79:  (28496845,  126, 28496845,  'half', None),
    83:  (62538325,  166, 62538325,  'half', None),
    142: (53768450,  85,  53768450,  'band', 26884225),
    158: (56993690,  91,  56993690,  'band', 28496845),
    146: (59990450,  88,  59990450,  'band', 29995225),
    138: (60726250,  113, 60726250,  'band', 30363125),
    130: (87991402,  124, 87991402,  'band', 43995701),
    154: (102646370, 130, 102646370, 'band', 51323185),
    166: (104291090, 106, 104291090, 'band', 52145545),
}
WINDOW = 400000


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
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='frm', type=int, default=1)
    ap.add_argument('--to', dest='to', type=int, default=104291090)
    ap.add_argument('--state', default='out-scan3.json')
    args = ap.parse_args()

    t0 = time.time()
    try:
        st = json.load(open(args.state))
    except Exception:
        st = {}
    solved = {int(k): v for k, v in st.get('firstAdmissible', {}).items()}
    pending = {q: t for q, t in TARGETS.items()
               if q not in solved and args.frm <= TARGETS[q][0]}

    W = args.frm
    nM = 0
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
                    if not pending:
                        break
        W += WINDOW
        # incremental state save (timeout-safe)
        json.dump({'firstAdmissible': {str(k): v for k, v in sorted(solved.items())},
                   'range': [args.frm, W - 1], 'walkedM_this_run': nM,
                   'unsolved': sorted(pending)},
                  open(args.state + '.progress', 'w'), indent=1, sort_keys=True)
    print(f'range [{args.frm},{args.to}] done: {nM} M walked '
          f'({time.time()-t0:.1f}s); unsolved: {sorted(pending)}', flush=True)

    # ---- per-target class analysis ----
    res = {}
    for q0 in sorted(TARGETS):
        cap, first, wit, kind, winMhalf = TARGETS[q0]
        M = solved.get(q0)
        rec = {'kind': kind, 'cap': cap, 'publishedFirst': first,
               'publishedWitness': wit, 'winMhalf': winMhalf,
               'firstAdmissible': M}
        if M is not None:
            reps = full_reps(pairs_of(M))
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
            rec['ncut5minEqualsFirst'] = best == first
            rec['loophole'] = M < wit
            rec['witnessEqualsMinM'] = M == wit
        res[str(q0)] = rec

    # ---- doubling minimality: band Q=2k vs half k (both machine-derived here) ----
    dbl = {}
    for k, Q in [(65, 130), (69, 138), (71, 142), (73, 146), (77, 154), (79, 158), (83, 166)]:
        a, b = solved.get(k), solved.get(Q)
        dbl[str(Q)] = {'half': k, 'minM_half': a, 'minM_2k': b,
                       'twoTimesHalf': None if a is None else 2 * a,
                       'doublingMinimalityHolds': None if (a is None or b is None) else (b == 2 * a),
                       'witnessIsDoublingImageOfHalfWitness': None if b is None else (TARGETS[Q][2] == 2 * TARGETS[k][2])}

    out = {'firstAdmissible': {str(k): v for k, v in sorted(solved.items())},
           'targets': res, 'doubling': dbl,
           'range': [args.frm, args.to], 'walkedM_this_run': nM,
           'unsolved': sorted(pending)}
    json.dump(out, open(args.state, 'w'), indent=1, sort_keys=True)
    for q0 in sorted(TARGETS):
        r = res[str(q0)]
        print(q0, json.dumps({k: v for k, v in r.items()
                              if k != 'admissibleClasses'}), flush=True)
    for Q in sorted(dbl, key=int):
        print('doubling', Q, json.dumps(dbl[Q]), flush=True)


main()
