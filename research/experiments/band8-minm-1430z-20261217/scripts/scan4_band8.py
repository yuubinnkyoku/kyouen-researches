#!/usr/bin/env python3
"""1430z fast-lane driver: even-band Q=102..198 loophole determination for the
remaining 10 values, PLUS the minM of their odd halves {75,81,85,87,89,91,93,
95,97,99} on the same walk (completing the minq table through q0=99), PLUS the
14 K2579 targets re-derived on the same walk as anchors (a mismatch is a KILL).

ORBIT-LEMMA FILTER (theorem, hand-proved; machine-checked in the battery):
  For q0 >= 3, if M has a primitive class of size m >= 5 mod q0, then
  r2(M) >= 4m >= 20. Proof: the Gaussian units {1, i, -1, -i} act on reps of M
  (N(u*w) = N(w) = M) and map the class rho bijectively onto the classes
  u*rho, all of size m; for primitive rho and q0 >= 3 the four classes
  {rho, -rho, i*rho, -i*rho} are pairwise distinct (rho = -rho or rho = i*rho
  forces 2x = 2y = 0 mod q0, which for odd q0 gives rho = (0,0) and for even
  q0 >= 4 gives x, y in {0, q0/2}, in both cases gcd(x, y, q0) > 1:
  non-primitive). Hence 4 distinct classes of size m each, r2 >= 4m >= 20.
  All TARGETS have q0 >= 65 >= 3, so walked M with r2(M) < 20 are skipped.

DOUBLING CLASS BIJECTION (theorem, hand-proved; machine-checked by the
Node xcheck full-parity walk agreeing on all 17 even targets):
  For M' odd and k odd: reps of 2M' are exactly {(1+i)w : w rep of M'}
  (a^2+b^2 = 2M' with M' odd forces a, b both odd; w = (1+i)u with
  N(u) = M'), and the map C -> D = (1+i)C is a bijection between classes of
  M' mod k and classes of 2M' mod 2k, preserving size and primitivity
  (parity: a-b, a+b odd; odd p | k dividing a-b and a+b would divide a, b;
  conversely p | a, b gives p | a-b, a+b). For v2(M) >= 2 all reps of M are
  even, so no primitive class mod even q0 exists (K2560 4|M lemma).
  COROLLARY: for even Q = 2k (k odd), the admissible M are exactly
    {odd M with a primitive >=5 class mod 2k} U {2*M' : M' admissible mod k},
  hence minM(2k) = min(2*minM(k), oddHit(2k)) with oddHit(2k) >= minM(k).
  The walk below counts classes for even targets ONLY on odd M and derives
  the even candidate 2*minM(k) from the odd source; the Node xcheck does the
  FULL-parity count, so agreement validates the corollary on all 17 even
  targets (7 anchors + 10 new).

Targets (kind band: Q=2k even-band value, cap=winM; kind half: odd source,
cap=published witness; kind anchor: K2579 value re-derived, cap as published):
  band:  150,162,170,174,178,182,186,190,194,198  (winM 1.31e8..4.90e8)
  half:  75,81,85,87,89,91,93,95,97,99            (witness 6.5e7..2.45e8)
  anchor: 65,69,71,73,77,79,83 + 130,138,142,146,154,158,166
MAXCAP = 490149010 (winM of 198). Every target's published witness/winM is
admissible, so firstAdmissible <= cap: the walk is complete per target.

Resumable: --from/--to (default auto-resume from progress); state file
out-scan4.json loaded if present; incremental progress saved to
out-scan4.json.progress after every window (timeout-safe).
Output: out-scan4.json (deterministic).
"""
import json, sys, time, argparse
from math import isqrt, gcd
from collections import Counter
sys.path.insert(0, '/home/user/work/band8')
from wv2core import classes_of, class_points, _min_span5_exact, primitive, symmetry_types, v2, reps_of

# q0 -> (cap, published first, published witness/winM, kind, winMhalf or None,
#         expected firstAdmissible for anchors or None)
TARGETS = {
    # ---- anchors (K2579 published values, re-derived on this walk) ----
    65:  (38551193,  160, 38551193,  'anchor', None, 38551193),
    69:  (30363125,  156, 30363125,  'anchor', None, 30363125),
    71:  (28404025,  143, 28404025,  'anchor', None, 26884225),
    73:  (29995225,  147, 29995225,  'anchor', None, 29995225),
    77:  (51323185,  155, 51323185,  'anchor', None, 51323185),
    79:  (28496845,  126, 28496845,  'anchor', None, 28496845),
    83:  (62538325,  166, 62538325,  'anchor', None, 52145545),
    130: (87991402,  124, 87991402,  'anchor', 43995701, 77102386),
    138: (60726250,  113, 60726250,  'anchor', 30363125, 60726250),
    142: (53768450,   85, 53768450,  'anchor', 26884225, 53768450),
    146: (59990450,   88, 59990450,  'anchor', 29995225, 59990450),
    154: (102646370, 130, 102646370, 'anchor', 51323185, 102646370),
    158: (56993690,   91, 56993690,  'anchor', 28496845, 56993690),
    166: (104291090, 106, 104291090, 'anchor', 52145545, 104291090),
    # ---- new odd halves (cap = published witness, first from K2554/K2557) ----
    75:  (82108501,  226, 82108501,  'half', None, None),
    81:  (102253385, 204, 102253385, 'half', None, None),
    85:  (65269129,  171, 65269129,  'half', None, None),
    87:  (86452805,  212, 86452805,  'half', None, None),
    89:  (65605465,  172, 65605465,  'half', None, None),
    91:  (86567605,  192, 86567605,  'half', None, None),
    93:  (124532525, 230, 124532525, 'half', None, None),
    95:  (99624529,  191, 99624529,  'half', None, None),
    97:  (77068225,  162, 77068225,  'half', None, None),
    99:  (245074505, 305, 245074505, 'half', None, None),
    # ---- new even band (cap = winM from K2575, first from K2575) ----
    150: (164217002, 158, 164217002, 'band', 82108501, None),
    162: (178623250, 139, 178623250, 'band', 102253385, None),
    170: (130538258, 128, 130538258, 'band', 65269129, None),
    174: (172905610, 150, 172905610, 'band', 86452805, None),
    178: (131210930, 108, 131210930, 'band', 65605465, None),
    182: (173135210, 142, 173135210, 'band', 86567605, None),
    186: (249065050, 162, 249065050, 'band', 124532525, None),
    190: (199249058, 140, 199249058, 'band', 99624529, None),
    194: (184512050, 113, 184512050, 'band', 92256025, None),
    198: (490149010, 202, 490149010, 'band', 245074505, None),
}
MAXCAP = 490149010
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
    ap.add_argument('--from', dest='frm', type=int, default=None,
                    help='start of range; default: auto-resume from progress')
    ap.add_argument('--to', dest='to', type=int, default=MAXCAP)
    ap.add_argument('--state', default='out-scan4.json')
    args = ap.parse_args()

    t0 = time.time()
    solved = {}
    prog = {}
    try:
        st = json.load(open(args.state))
        for k, v in st.get('firstAdmissible', {}).items():
            solved[int(k)] = v
    except Exception:
        st = {}
    try:
        prog = json.load(open(args.state + '.progress'))
        for k, v in prog.get('firstAdmissible', {}).items():
            solved[int(k)] = v
    except Exception:
        prog = {}
    walked_total = int(prog.get('walkedM_total', 0))
    cand_total = int(prog.get('candidates_total', 0))
    if args.frm is None:
        # auto-resume just past the last completed window
        rng = prog.get('range') or [1, 0]
        args.frm = max(1, int(rng[1]) + 1)
    pending = {q: t for q, t in TARGETS.items()
               if q not in solved and args.frm <= TARGETS[q][0]}
    plist = sorted(pending)

    W = args.frm
    nM = 0
    nCand = 0
    # even targets: track the smallest ODD admissible M (oddHit); the even
    # candidate 2*minM(k) is derived from the odd half (doubling class
    # bijection). Even targets resolve when the walk passes 2*minM(k)-1.
    oddHit = {}
    for k, v in (prog.get('oddHit') or {}).items():
        oddHit[int(k)] = v
    for q0, t in TARGETS.items():
        if q0 % 2 == 0:
            v = solved.get(q0)
            if v is not None and v % 2 == 1:
                oddHit[q0] = v
    EVEN = {q0: q0 // 2 for q0 in TARGETS if q0 % 2 == 0}

    def resolve_even():
        """Resolve even targets whose half is solved and whose bound
        2*minM(k) is behind the walk front (or beaten by an odd hit)."""
        for Q, k in EVEN.items():
            if Q in pending and k in solved:
                bound = 2 * solved[k]
                if W - 1 >= bound - 1 or oddHit.get(Q, float('inf')) < bound:
                    if oddHit.get(Q, float('inf')) < bound:
                        solved[Q] = oddHit[Q]
                    else:
                        solved[Q] = bound
                    del pending[Q]
                    print(f'  q0={Q}: resolved firstAdmissible = {solved[Q]} '
                          f'(oddHit={oddHit.get(Q)}, 2*minM({k})={bound}, '
                          f'{time.time()-t0:.1f}s)', flush=True)

    resolve_even()  # handle resumed oddHit-not-yet-resolved cases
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
            # ORBIT-LEMMA FILTER (theorem, q0 >= 3): primitive >=5 class
            # requires r2(M) = tot >= 4*5 = 20. Skip otherwise.
            if tot < 20:
                continue
            nCand += 1
            reps = full_reps(pairs)
            if len(reps) < 20:
                # r2 bookkeeping safety: len(reps) == tot by construction
                if len(reps) != tot:
                    raise SystemExit(f'rep count mismatch at M={M}: '
                                     f'{len(reps)} vs {tot}')
                continue
            Modd = (M % 2 == 1)
            for q0 in plist:
                if q0 not in pending:
                    continue
                if q0 % 2 == 0 and not Modd:
                    continue  # doubling bijection: even M handled via half
                c = Counter((x % q0) * q0 + (y % q0) for (x, y) in reps)
                hit = False
                for k, v in c.items():
                    if v >= 5:
                        rx, ry = divmod(k, q0)
                        if gcd(gcd(rx, ry), q0) == 1:
                            hit = True
                            break
                if hit:
                    if q0 % 2 == 0:
                        # record odd hit; target resolves via resolve_even
                        oddHit[q0] = M
                        del pending[q0]
                        print(f'  q0={q0}: odd admissible M = {M} '
                              f'({time.time()-t0:.1f}s)', flush=True)
                    else:
                        solved[q0] = M
                        del pending[q0]
                        print(f'  q0={q0}: first admissible M = {M} '
                              f'({time.time()-t0:.1f}s)', flush=True)
                    if not pending:
                        break
        W += WINDOW
        resolve_even()
        if not pending:
            break
        # incremental state save (timeout-safe)
        json.dump({'firstAdmissible': {str(k): v for k, v in sorted(solved.items())},
                   'oddHit': {str(k): v for k, v in sorted(oddHit.items())},
                   'range': [args.frm, W - 1], 'walkedM_this_run': nM,
                   'candidates_this_run': nCand,
                   'walkedM_total': walked_total + nM,
                   'candidates_total': cand_total + nCand,
                   'unsolved': sorted(pending)},
                  open(args.state + '.progress', 'w'), indent=1, sort_keys=True)
    print(f'range [{args.frm},{args.to}] done: {nM} M walked ({nCand} candidates, '
          f'{time.time()-t0:.1f}s); unsolved: {sorted(pending)}', flush=True)

    # ---- per-target class analysis ----
    res = {}
    for q0 in sorted(TARGETS):
        cap, first, wit, kind, winMhalf, exp = TARGETS[q0]
        M = solved.get(q0)
        rec = {'kind': kind, 'cap': cap, 'publishedFirst': first,
               'publishedWitness': wit, 'winMhalf': winMhalf,
               'firstAdmissible': M}
        if exp is not None:
            rec['expectedFirstAdmissible'] = exp
            rec['anchorMatch'] = (M == exp)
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
            rec['loophole'] = (best is not None and best > first)
            rec['witnessEqualsMinM'] = M == wit
        res[str(q0)] = rec

    # ---- doubling minimality: band Q=2k vs half k (both machine-derived here) ----
    dbl = {}
    for k, Q in [(65, 130), (69, 138), (71, 142), (73, 146), (77, 154),
                 (79, 158), (83, 166), (75, 150), (81, 162), (85, 170),
                 (87, 174), (89, 178), (91, 182), (93, 186), (95, 190),
                 (97, 194), (99, 198)]:
        a, b = solved.get(k), solved.get(Q)
        dbl[str(Q)] = {'half': k, 'minM_half': a, 'minM_2k': b,
                       'twoTimesHalf': None if a is None else 2 * a,
                       'doublingMinimalityHolds': None if (a is None or b is None) else (b == 2 * a),
                       'witnessIsDoublingImageOfHalfWitness': None if b is None else (TARGETS[Q][2] == 2 * TARGETS[k][2])}

    out = {'firstAdmissible': {str(k): v for k, v in sorted(solved.items())},
           'oddHit': {str(k): v for k, v in sorted(oddHit.items())},
           'targets': res, 'doubling': dbl,
           'range': [args.frm, args.to], 'walkedM_this_run': nM,
           'candidates_this_run': nCand,
           'walkedM_total': walked_total + nM,
           'candidates_total': cand_total + nCand,
           'unsolved': sorted(pending)}
    json.dump(out, open(args.state, 'w'), indent=1, sort_keys=True)
    for q0 in sorted(TARGETS):
        r = res[str(q0)]
        print(q0, json.dumps({k: v for k, v in r.items()
                              if k != 'admissibleClasses'}), flush=True)
    for Q in sorted(dbl, key=int):
        print('doubling', Q, json.dumps(dbl[Q]), flush=True)

main()
