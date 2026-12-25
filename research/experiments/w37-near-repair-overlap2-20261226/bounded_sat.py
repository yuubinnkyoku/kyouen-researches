"""Bounded edit-distance SAT around the overlap-2 (or overlap-3) symplectic image seed.

Encoding (exact, no heuristic assumptions):
  Variables x_l for each of the 300 free lines l (not in Y0): x_l=1 iff l is in Z'.
  * For every point p, exactly 2 of the 6 free lines through p are selected.
    (Y0 already contributes 2 lines through every point; Z' must be disjoint
    from Y0, so these 6 are exactly the remaining available lines.)
  * For l in Zfree: literal ~x_l is true iff l is removed (l in R).
    For l in U = free \\ Zfree: literal x_l is true iff l is added (l in A).
    Sum of these 300 edit literals is <= K, encoded by a pysat totalizer.
  Then |Z'|=100, Z' disjoint Y0, and edits |R|+|A| = |Z' symmetric-difference Zfree| <= K.
  Conversely every valid disjoint 2-cover Z' at edit distance <= K from Zfree
  extends to a satisfying assignment, so UNSAT is an exact no-repair result.

Usage:
  python bounded_sat.py K [solver] [--seed o2|o3] [--proof FILE.drat] [--dump-cnf FILE.cnf] [--save-json FILE.json]
"""
import os, sys, json, time, argparse
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from geom import build_geometry, analyze_seed, M_O2, M_O3
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType


def make_instance(seed='o2'):
    pts, lines, y0, lset, lop, pindex = build_geometry()
    M = M_O2 if seed == 'o2' else M_O3
    s = analyze_seed(seed, M, pts, lines, y0, lset, lop, pindex)
    Zfree, U = s['Zfree'], s['U']
    free = sorted(set(Zfree) | set(U))
    assert len(free) == 300
    if seed == 'o2':
        assert len(Zfree) == 98 and len(U) == 202
    else:
        assert len(Zfree) == 97 and len(U) == 203
    return pts, lines, y0, lset, lop, Zfree, U, free, s


def build_cnf(K, seed='o2', verbose=True):
    pts, lines, y0, lset, lop, Zfree, U, free, s = make_instance(seed)
    vid = {l: i + 1 for i, l in enumerate(free)}
    cnf = CNF()
    for p in range(400):
        lits = [vid[l] for l in free if p in lset[l]]
        assert len(lits) == 6, (p, lits)
        # at most 2: forbid every triple
        for i in range(6):
            for j in range(i + 1, 6):
                for k in range(j + 1, 6):
                    cnf.append([-lits[i], -lits[j], -lits[k]])
        # at least 2: every 5-subset OR-clause
        for omit in range(6):
            cnf.append([lits[i] for i in range(6) if i != omit])
    n_point = len(cnf.clauses)
    edit = [-vid[l] for l in Zfree] + [vid[l] for l in U]
    assert len(edit) == 300
    vpool = IDPool(start_from=len(free) + 1)
    card = CardEnc.atmost(lits=edit, bound=K, vpool=vpool, encoding=EncType.totalizer)
    for cl in card.clauses:
        cnf.append(cl)
    if verbose:
        nv = max(max(abs(x) for x in cl) for cl in cnf.clauses)
        print('seed=%s K=%d point_clauses=%d totalizer_clauses=%d total_clauses=%d vars=%d' % (
            seed, K, n_point, len(card.clauses), len(cnf.clauses), nv), flush=True)
    return cnf, vid, Zfree, U, lines, y0, lset, s


def verify_lines(Zp, lines, y0, lset, verbose=True):
    Yset = set(y0)
    loads_p = [0] * 400
    for l in Zp:
        for p in lset[l]:
            loads_p[p] += 1
    Yloads = [0] * 400
    for l in y0:
        for p in lset[l]:
            Yloads[p] += 1
    checks = {
        'size_100_distinct': len(Zp) == 100 and len(set(Zp)) == 100,
        'all_indices_in_0..399': all(0 <= l < 400 for l in Zp),
        'disjoint_from_Y0': len(set(Zp) & Yset) == 0,
        'Z_prime_point_loads_all_2': all(x == 2 for x in loads_p),
        'Y0_point_loads_all_2': all(x == 2 for x in Yloads),
    }
    union = list(y0) + list(Zp)
    covers = [0] * 400
    for l in set(union):
        for p in lset[l]:
            covers[p] += 1
    checks['Y0_union_Z_size_200_distinct'] = len(set(union)) == 200
    checks['Y0_union_Z_point_loads_all_4'] = all(x == 4 for x in covers)
    total_ok = all(checks.values())
    if verbose:
        print('verify:', checks, 'ALL_OK=', total_ok, 'load_hist=', dict(Counter(loads_p)))
    return total_ok, checks, loads_p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('K', type=int)
    ap.add_argument('solver', nargs='?', default='cadical195')
    ap.add_argument('--seed', default='o2', choices=['o2', 'o3'])
    ap.add_argument('--proof', default=None, help='write CaDiCaL DRUP/DRAT proof here (only for UNSAT)')
    ap.add_argument('--dump-cnf', default=None)
    ap.add_argument('--save-json', default=None, help='write witness JSON only if SAT and verified')
    args = ap.parse_args()
    t0 = time.time()
    cnf, vid, Zfree, U, lines, y0, lset, s = build_cnf(args.K, args.seed)
    build_s = time.time() - t0
    if args.dump_cnf:
        cnf.to_file(args.dump_cnf)
        print('dumped', args.dump_cnf)
    from pysat.solvers import Solver
    kw = {'with_proof': True} if args.proof else {}
    t = time.time()
    with Solver(name=args.solver, bootstrap_with=cnf.clauses, **kw) as solver:
        res = solver.solve()
        dt = time.time() - t
        try:
            stats = solver.accum_stats()
        except Exception as e:
            stats = {'err': str(e)}
        rec = {'seed': args.seed, 'K': args.K, 'solver': args.solver,
               'build_s': round(build_s, 3), 'solve_s': round(dt, 3),
               'vars': cnf.nv, 'clauses': len(cnf.clauses), 'sat': bool(res), 'stats': stats}
        if res:
            model = solver.get_model()
            pos = set(v for v in model if v > 0)
            Zp = sorted(l for l in vid if vid[l] in pos)
            ok, checks, loads_p = verify_lines(Zp, lines, y0, lset)
            rec['verify'] = checks
            rec['solution'] = Zp
            rec['edits'] = len(set(Zp) ^ set(Zfree))
            rec['removed'] = sorted(set(Zfree) - set(Zp))
            rec['added'] = sorted(set(Zp) - set(Zfree))
            rec['Y0'] = y0
            if ok and args.save_json:
                with open(args.save_json, 'w') as f:
                    json.dump(rec, f, indent=1)
                print('saved witness', args.save_json)
        if args.proof and not res:
            try:
                proof = solver.get_proof()
                with open(args.proof, 'w') as f:
                    for line in proof:
                        f.write(line + '\n')
                rec['proof_lines'] = len(proof)
            except Exception as e:
                rec['proof_err'] = repr(e)
        print(json.dumps(rec, indent=1), flush=True)


if __name__ == '__main__':
    main()
