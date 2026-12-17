#!/usr/bin/env python3
"""1030z driver part F: complete the 2||q0<=98 loophole classification
(70, 86, 90, 98) and determine even-band (Q=102..198, K2575) loophole status
for the Q whose published winM is within walk budget (<= 4.3e7).

For each target, walk M = a^2+b^2 ascending up to its cap (cap = published
witness / winM, which is admissible, so minM <= cap is guaranteed);
firstAdmissible M (primitive class of size >= 5 mod q0) is minM(q0).
Then classify:
  - minM == witness/winM  -> non-loophole (minM achieves first)
  - minM <  witness/winM  -> compute ncut5 over ALL primitive >=5 classes of
    minM: if == first -> minM-level exception (non-loophole, smaller winner
    than published); else -> loophole.
Output: work/outF-completion.json (written incrementally to outF-progress.jsonl).
"""
import json, sys, time
from math import isqrt, gcd

sys.path.insert(0, '/home/user/work')
from wv2core import reps_of, classes_of, class_points, _min_span5_exact, primitive, v2

# q0 -> (cap, published winner M, first, doubling pred 2*minM(k) or None)
TARGETS = {
    # 2||q0 <= 98 pending four (caps = 2*minM(k), doubling images)
    70:  (10277962,  10277962,  90,   10277962),
    86:  (8192210,   8192210,   62,   8192210),
    90:  (31195034,  31195034,  122,  31195034),
    98:  (12510002,  12510002,  61,   12510002),
    # even band Q=102..198 within budget (caps = published winM)
    102: (34198250,  34198250,  102,  None),
    106: (22952210,  22952210,  83,   None),
    110: (37369778,  37369778,  102,  None),
    114: (29170810,  29170810,  95,   None),
    118: (27636050,  27636050,  79,   None),
    122: (35832770,  35832770,  90,   None),
    134: (42752450,  42752450,  84,   None),
}

first_of = {q: t[2] for q, t in TARGETS.items() if t[2] is not None}

WINDOW = 400000

def first_admissible_walk(pending, caps, t0):
    """Walk M ascending; return {q0: firstAdmissibleM} for all pending."""
    solved = {}
    maxcap = max(caps[q] for q in pending)
    W = 1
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
                if M > caps[q0]:
                    continue
                d = {}
                for w in reps:
                    rho = (w[0] % q0, w[1] % q0)
                    d.setdefault(rho, []).append(w)
                for rho, rl in d.items():
                    if len(rl) >= 5 and gcd(gcd(rho[0], rho[1]), q0) == 1:
                        solved[q0] = M
                        pending.discard(q0)
                        with open('outF-solves.jsonl', 'a') as sf:
                            sf.write(json.dumps({'q0': q0, 'minM': M, 't': round(time.time()-t0,1)}) + '\n')
                        print(f'  q0={q0}: firstAdmissible M = {M} ({time.time()-t0:.1f}s)', flush=True)
                        break
                if q0 not in pending:
                    break
        W += WINDOW
    return solved

def classify(q0, minM, first, published):
    """ncut5 over all primitive >=5 classes of minM; decide loophole status."""
    reps = reps_of(minM)
    best = None
    achievers = 0
    for rho, rl in classes_of(minM, q0, reps).items():
        if len(rl) >= 5 and primitive(rho, q0):
            pts = class_points(rl, q0)
            s = _min_span5_exact(pts)
            if s is None:
                continue
            n = s + 1
            if best is None or n < best:
                best = n
            if first is not None and n == first:
                achievers += 1
    rec = {
        'minM': minM,
        'publishedWinner': published,
        'first': first,
        'ncut5minAtMinM': best,
        'achieverClassesAtFirst': achievers,
    }
    if minM == published:
        rec['status'] = 'non-loophole (minM == published winner)'
        rec['doublingMinimality'] = 'n/a'  # will fill outside
    elif first is not None and best == first:
        rec['status'] = 'non-loophole BUT smaller winner than published (minM achieves first)'
    else:
        rec['status'] = 'LOOPHOLE: minM does not achieve first' if first is not None \
            else 'loophole (minM < published witness; ncut5 vs first unknown)'
    return rec

STAGE = sys.argv[1] if len(sys.argv) > 1 else 'all'

def main():
    t0 = time.time()
    sel = dict(TARGETS)
    if STAGE == 'small':
        sel = {q: t for q, t in TARGETS.items() if q <= 99}
    elif STAGE == 'band':
        sel = {q: t for q, t in TARGETS.items() if q >= 100}
    caps = {q: t[0] for q, t in sel.items()}
    published = {q: t[1] for q, t in sel.items()}
    pending = set(sel)
    solved = first_admissible_walk(pending, caps, t0)
    out = {}
    prog = open('outF-progress.jsonl', 'w')
    for q0 in sorted(sel):
        cap, pub, first, pred = TARGETS[q0]
        minM = solved.get(q0)
        if minM is None:
            out[str(q0)] = {'error': 'no admissible M <= cap (UNEXPECTED)', 'cap': cap}
            continue
        rec = classify(q0, minM, first, pub)
        if pred is not None:
            rec['doublingPredicted'] = pred
            rec['doublingMinimalityHolds'] = (minM == pred)
        out[str(q0)] = rec
        prog.write(json.dumps({'q0': q0, **rec}) + '\n')
        prog.flush()
    out['meta'] = {'stage': STAGE, 'walkedTo': max(caps.values()), 'elapsed_s': round(time.time() - t0, 1)}
    json.dump(out, open(f'outF-completion-{STAGE}.json', 'w'), indent=1, sort_keys=True)
    prog.close()
    print(json.dumps(out, indent=1))

main()
