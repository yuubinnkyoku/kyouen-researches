#!/usr/bin/env python3
"""1130z fast-lane driver part 2: loophole doubling-inheritance classification.

Walk minM for the doubling images of loopholes that have published witnesses:
  92  = 2*46 (witness 25456925, odd, 4|92)
  106 = 2*53 (witness 22952210 = 2*11476105, is2xWitnessM=false)
  126 = 2*63 (witness 114203450 = 2*57101725, is2xWitnessM=false)
plus their loophole sources 53 (cap 11476105: winner-source class is admissible)
and 63 (cap 57101725), plus 7 published-minM anchors re-derived on the same walk
(21, 25, 41, 46, 47, 78, 82).

Resumable: --from W --to W (window range); merges into out-scan2.json.
The walk is exact: for each target the FIRST admissible M in range is recorded;
since each target's published witness is admissible, a target unfound at its
witness means the walk range was insufficient (reported, never silently dropped).

Output: out-scan2.json (deterministic).
"""
import json, sys, time, argparse
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/minm-pending4')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, symmetry_types, v2, reps_of

# q0 -> (cap=expected upper bound, published first, published witness, kind)
TARGETS = {
    21:  (929305,    82,  1022125,  'anchor'),
    25:  (1623449,   89,  1769377,  'anchor'),
    41:  (3788705,   86,  4119025,  'anchor'),
    46:  (772850,    36,  791282,   'anchor'),
    47:  (5784025,   95, 7193425,  'anchor'),
    78:  (16492010,  94,  18632450, 'anchor'),
    82:  (7577410,   66,  8238050,  'anchor'),
    53:  (11476105,  107, 11153545, 'source'),
    63:  (57101725,  190, 51642565, 'source'),
    92:  (25456925,  110, 25456925, 'image'),
    106: (22952210,  83,  22952210, 'image'),
    126: (114203450, 124, 114203450, 'image'),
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='frm', type=int, default=1)
    ap.add_argument('--to', dest='to', type=int, default=114203450)
    ap.add_argument('--state', default='out-scan2.json')
    args = ap.parse_args()

    t0 = time.time()
    try:
        st = json.load(open(args.state))
    except Exception:
        st = {}
    solved = {int(k): v for k, v in st.get('firstAdmissible', {}).items()}
    pending = {q: t for q, t in TARGETS.items()
               if q not in solved and args.frm <= TARGETS[q][0]}
    # targets already solved in an earlier range are skipped;
    # targets whose cap < frm are skipped (range insufficient -> reported)
    skipped_insufficient = [q for q, t in TARGETS.items()
                            if q not in solved and args.frm > t[0]]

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
    print(f'range [{args.frm},{args.to}] done: {nM} M walked '
          f'({time.time()-t0:.1f}s); unsolved: {sorted(pending)}; '
          f'insufficient-range: {sorted(skipped_insufficient)}', flush=True)

    # ---- per-target class analysis for newly solved targets ----
    res = {}
    for q0 in sorted(TARGETS):
        cap, first, wit, kind = TARGETS[q0]
        M = solved.get(q0)
        rec = {'kind': kind, 'cap': cap, 'publishedFirst': first,
               'publishedWitness': wit, 'firstAdmissible': M}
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
            rec['minMExceedsWitness'] = M > wit  # would contradict admissibility of witness
        res[str(q0)] = rec

    out = {'firstAdmissible': {str(k): v for k, v in sorted(solved.items())},
           'targets': res,
           'range': [args.frm, args.to],
           'walkedM_this_run': nM,
           'unsolved': sorted(pending),
           'insufficientRange': sorted(skipped_insufficient)}
    json.dump(out, open(args.state, 'w'), indent=1, sort_keys=True)
    for q0 in sorted(TARGETS):
        r = res[str(q0)]
        print(q0, json.dumps({k: v for k, v in r.items()
                              if k != 'admissibleClasses'}), flush=True)


main()
