"""Exact H-orbit ALLSAT for anchored-C4 residual solutions.

Encoding: 372 Boolean vars; each of 396 residual points has exact demand 1 or 2.
Every found model x is a valid residual solution. Block its complete H-orbit
(<=144 distinct full assignments) with one clause per distinct orbit member.
Repeat until UNSAT. Sound and complete: each iteration removes exactly one
H-orbit of solutions from the remaining model set; UNSAT iff no orbit remains.
Total raw solutions = sum of orbit sizes (verified separately via stabilizers).
"""
import sys, time, json, collections, argparse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import load, masks_from_tsv
import numpy as np
from pysat.solvers import Solver

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--solver', default='cadical195')
    ap.add_argument('--out', default=os.path.join(HERE, 'orbit_solutions.jsonl'))
    ap.add_argument('--max-orbits', type=int, default=0)
    ap.add_argument('--max-seconds', type=float, default=0)
    ap.add_argument('--block-baseline', action='store_true')
    ap.add_argument('--phases', default='')
    ap.add_argument('--log', default=os.path.join(HERE, 'orbit_sat.log'))
    args = ap.parse_args()
    M = load(); pm = M['pmask']; d = M['d']; N = M['N']; Hc = M['Hcand']
    # variable j -> literal j+1 (positive), negative literal -(j+1)
    cnf = []
    for p in range(400):
        js = [j for j in range(N) if pm[p, j]]
        r = int(d[p])
        if not js:
            assert r == 0
            continue
        a = len(js)
        if r == 0:
            cnf += [[-(j + 1)] for j in js]; continue
        # at most r: no r+1 all true
        from itertools import combinations
        for sub in combinations(js, r + 1):
            cnf.append([-(j + 1) for j in sub])
        # at least r: every subset of size a-r+1 must contain a true var
        for sub in combinations(js, a - r + 1):
            cnf.append([j + 1 for j in sub])
    print('base clauses', len(cnf), 'vars', N, flush=True)
    s = Solver(name=args.solver, bootstrap_with=cnf)
    if args.phases:
        # phases file: hex mask or tsv rows; set each known solution's phases as first, then latest
        ph = []
        for line in open(args.phases):
            tok = line.strip()
            if not tok: continue
            m = int(tok, 16) if len(tok) == 100 and all(c in '0123456789abcdef' for c in tok) else None
            if m is None:
                parts = tok.split('\t')
                m = int(parts[1], 16) if len(parts) > 1 else None
            if m is not None:
                ph.append(m)
        if ph:
            # last full-line-mask solution phases, mapped to residual candidates
            m = ph[-1]
            lits = [j + 1 if (m >> M['candLine'][j]) & 1 else -(j + 1) for j in range(N)]
            s.set_phases(lits)
            print('phases from full mask', f'{m:0100x}', flush=True)
    # block baseline orbits optionally
    raw = open(args.log, 'a')
    def log(msg):
        print(msg, flush=True); raw.write(msg + '\n'); raw.flush()
    total_weight = 0; n_orbits = 0; seen_orbits = set()
    if args.block_baseline:
        base = masks_from_tsv(os.path.join(HERE, 'base_out.tsv'))
        cand = M['candLine']
        for idx, mask, r in base:
            x = np.array([(mask >> cand[j]) & 1 for j in range(N)], dtype=np.uint8)
            seen = {}
            for h in range(144):
                y = x[Hc[h]]
                seen[y.tobytes()] = y
            # canonical key
            ck = min(seen.keys())
            if ck in seen_orbits: continue
            seen_orbits.add(ck)
            for key, y in seen.items():
                clause = [j + 1 if y[j] == 0 else -(j + 1) for j in range(N)]
                s.add_clause(clause)
            n_orbits += 1; total_weight += len(seen)
        log(f'baseline blocks: orbits={n_orbits} weight={total_weight} clauses={len(cnf)+sum(len(v) for v in [])} t={time.time()}')
        print('added baseline orbit blocks', n_orbits, 'weight', total_weight, flush=True)
    t0 = time.time()
    out = open(args.out, 'a')
    stats = collections.Counter()
    while True:
        if args.max_seconds and time.time() - t0 > args.max_seconds:
            log(f'STOP time budget orbits={n_orbits} weight={total_weight} elapsed={time.time()-t0:.2f}'); break
        t = time.time()
        ok = s.solve()
        dt = time.time() - t
        if not ok:
            log(f'UNSAT elapsed={time.time()-t0:.2f} orbits={n_orbits} raw_total={total_weight} FINAL'); break
        model = s.get_model()
        x = np.array([1 if model[j] > 0 else 0 for j in range(N)], dtype=np.uint8)
        # validate exact demands
        loads = pm @ x
        assert np.array_equal(loads, d), 'invalid model'
        # orbit under H
        seen = {}
        stab = 0
        for h in range(144):
            y = x[Hc[h]]
            seen[y.tobytes()] = y
            if np.array_equal(y, x): stab += 1
        assert 144 % len(seen) == 0 and len(seen) * stab == 144
        ck = min(seen.keys())
        osize = len(seen)
        n_orbits += 1; total_weight += osize
        stats[osize] += 1
        # full 400-bit line mask
        full = 0
        for k in M['C4']: full |= 1 << k
        for j in range(N):
            if x[j]: full |= 1 << M['candLine'][j]
        rec = dict(idx=n_orbits - 1, hex=f'{full:0100x}', residual=''.join(str(int(v)) for v in x),
                   orbit_size=osize, stab=stab, solve_s=round(dt, 4), orbit_found_elapsed=round(time.time()-t0, 3))
        out.write(json.dumps(rec) + '\n'); out.flush()
        # block every distinct member of orbit
        for key, y in seen.items():
            clause = [j + 1 if y[j] == 0 else -(j + 1) for j in range(N)]
            s.add_clause(clause)
        log(f'ORBIT {n_orbits-1} size={osize} stab={stab} elapsed={time.time()-t0:.2f} solve_s={dt:.3f} weight={total_weight} hist={dict(stats)}')
        if args.max_orbits and n_orbits >= args.max_orbits:
            log(f'STOP maxorbits orbits={n_orbits} weight={total_weight} elapsed={time.time()-t0:.2f}'); break
    s.delete()
    json.dump(dict(orbits=n_orbits, raw_total=total_weight, size_hist={str(k): v for k, v in stats.items()},
                   elapsed_s=round(time.time()-t0, 3), solver=args.solver,
                   baseline_blocked=bool(args.block_baseline)), open(os.path.join(HERE, 'orbit_partial.json'), 'w'), indent=2)

if __name__ == '__main__':
    main()
