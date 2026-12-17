#!/usr/bin/env python3
"""1200z fast-lane driver: even-band minM walk Q in {130,138,142,146,154,158,166}
(1115z handover candidate 1) PLUS their odd doubling sources
{65,69,71,73,77,79,83} on the same walk (new minM determinations beyond the
published q0<=64 minq table), PLUS 12 published-minM anchors.

Targets (published caps guarantee completeness: each cap M is admissible for
its target, so the first admissible M <= cap exists and the walk is exact):

  even  Q: cap = winM(Q) from K2575 first-even-table, first = first(Q)
  source L: cap = witnessM(L) from the published first table, first = first(L)
  anchor  : cap = published minM (K2561 lineage / K2577), first, witness

Resumable: --from W --to W; state merges into out-scan.json.
Per-target class analysis for solved targets: admissible classes with
rho/size/types/ncut5, ncut5min, loophole determination, doubling relations.

Output: out-scan.json (deterministic).
"""
import json, sys, time, argparse
from math import isqrt, gcd
sys.path.insert(0, '/home/user/work/minm-even7-1200z/scripts')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, symmetry_types, v2

# q0 -> (cap, published first, published witness, kind, source q0 or None)
TARGETS = {
    # anchors (published minM == cap)
    21:  (929305,    82,  1022125,  'anchor',   None),
    25:  (1623449,   89,  1769377,  'anchor',   None),
    41:  (3788705,   86,  4119025,  'anchor',   None),
    46:  (772850,    36,  791282,   'anchor',   None),
    47:  (5784025,   95,  7193425,  'anchor',   None),
    53:  (10414625,  107, 11153545, 'anchor',   None),
    63:  (45351085,  190, 51642565, 'anchor',   None),
    78:  (16492010,  94,  18632450, 'anchor',   None),
    82:  (7577410,   66,  8238050,  'anchor',   None),
    92:  (25456925,  110, 25456925, 'anchor',   None),
    106: (20829250,  83,  22952210, 'anchor',   None),
    126: (90702170,  124, 114203450, 'anchor',  None),
    # odd doubling sources of the even band (NEW minM determinations)
    65:  (38551193,  160, 38551193, 'source',   None),
    69:  (30363125,  156, 30363125, 'source',   None),
    71:  (28404025,  143, 28404025, 'source',   None),
    73:  (29995225,  147, 29995225, 'source',   None),
    77:  (51323185,  155, 51323185, 'source',   None),
    79:  (28496845,  126, 28496845, 'source',   None),
    83:  (62538325,  166, 62538325, 'source',   None),
    # even band (1115z handover candidate 1)
    130: (87991402,  124, 87991402, 'even',     65),
    138: (60726250,  113, 60726250, 'even',     69),
    142: (53768450,  85,  53768450, 'even',     71),
    146: (59990450,  88,  59990450, 'even',     73),
    154: (102646370, 130, 102646370, 'even',    77),
    158: (56993690,  91,  56993690, 'even',     79),
    166: (104291090, 106, 104291090, 'even',    83),
}
WINDOW = 400000
WALK_END = 104291090  # = max cap (Q=166); every target's cap <= this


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


def class_analysis(M, q0):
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
    return adm, best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='frm', type=int, default=1)
    ap.add_argument('--to', dest='to', type=int, default=WALK_END)
    ap.add_argument('--state', default='out-scan.json')
    args = ap.parse_args()

    t0 = time.time()
    try:
        st = json.load(open(args.state))
    except Exception:
        st = {}
    solved = {int(k): v for k, v in st.get('firstAdmissible', {}).items()}
    pending = {q: t for q, t in TARGETS.items()
               if q not in solved and args.frm <= TARGETS[q][0]}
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

    # ---- per-target class analysis for all solved targets ----
    res = {}
    for q0 in sorted(TARGETS):
        cap, first, wit, kind, src = TARGETS[q0]
        M = solved.get(q0)
        rec = {'kind': kind, 'cap': cap, 'publishedFirst': first,
               'publishedWitness': wit, 'firstAdmissible': M}
        if M is not None:
            adm, best = class_analysis(M, q0)
            rec['admissibleClasses'] = adm
            rec['ncut5min'] = best
            rec['v2'] = v2(M)
            rec['ncut5minEqualsFirst'] = best == first
            rec['loophole'] = best is not None and best > first
            rec['witnessEqualsMinM'] = M == wit
            rec['minMExceedsWitness'] = M > wit  # would contradict admissibility
            rec['anchorOK'] = (kind == 'anchor' and M == cap)
            if kind == 'even' and src is not None and src in solved:
                mL = solved[src]
                rec['sourceMinM'] = mL
                rec['doublingMinimality'] = (M == 2 * mL)
                rec['twoSourceMinM'] = 2 * mL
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
