import time, sys, os, argparse
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze, R40, load_masks
from pysat.formula import CNF
from pysat.solvers import Solver

def get_rows():
    rows = []
    with open(os.path.join(os.path.dirname(__file__), 'root_pair_orbits.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(parts[0]), k=int(parts[1]), mask=int(parts[2]), pairs=parts[3],
                             orbit_size=int(parts[4]), known=int(parts[5]), count=int(parts[6])))
    return rows

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('idx', type=int)
    ap.add_argument('--budget', type=int, default=20000)
    ap.add_argument('--solver', default='cadical195')
    ap.add_argument('--phases', default='none')
    ap.add_argument('--repeat', type=int, default=1)
    args = ap.parse_args()
    A = analyze()
    pvs = [j + 1 for j, l in A['pair_vars']]
    rows = get_rows()
    r = rows[args.idx]
    cnf = CNF(from_file=os.path.join(R40, 'residual.cnf'))
    units = [pv if (r['mask'] >> i) & 1 else -pv for i, pv in enumerate(pvs)]
    print('orbit', r, 'pvs', pvs, flush=True)
    t0 = time.time()
    with Solver(name=args.solver, bootstrap_with=cnf.clauses) as s:
        s.append_formula([[u] for u in units])
        print('build', round(time.time() - t0, 3), 'nof_clauses', s.nof_clauses(), flush=True)
        if args.phases != 'none':
            # use a known mask matching this subset if available; set phases only for singleton/neutral/pairs
            masks = load_masks()
            cand = A['cand']
            want = r['mask']
            for lab, m in masks:
                full = int(A['meta']['y0_full_mask_hex'], 16)
                pm = 0
                for i, pv in enumerate(pvs):
                    # cand index = pv-1
                    if (m >> cand[pv - 1]) & 1:
                        pm |= 1 << i
                if pm == want:
                    lits = [j + 1 if ((m >> cand[j]) & 1) else -(j + 1) for j in range(372)]
                    s.set_phases(lits)
                    print('set phases from mask', flush=True)
                    break
            else:
                print('no known mask for phases', flush=True)
        for rep in range(args.repeat):
            t = time.time()
            s.conf_budget(args.budget)
            res = s.solve_limited()
            dt = time.time() - t
            st = s.accum_stats()
            print('rep', rep, 'res', res, 'status', s.get_status(), 'dt', round(dt, 3), 'stats', st, 'wall', round(time.time() - t0, 3), flush=True)
            if res is True:
                model = s.get_model()
                sel = [l for l in model if l > 0]
                print('model len', len(sel), 'pair vars true', [pvs[i] for i in range(12) if pvs[i] in sel], flush=True)
                break
