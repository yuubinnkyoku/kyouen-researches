"""Hierarchical incremental SAT enumeration: block assignments first, then neutral completions per assignment."""
import os, sys, time, json, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model import load_instance, read_census_table, load_known_masks, ROOT, R40
from pysat.solvers import Solver

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--idx', type=int, required=True)
    ap.add_argument('--tlim', type=float, default=60)
    ap.add_argument('--solver', default='cadical195')
    ap.add_argument('--out', default='')
    ap.add_argument('--hint-line', type=int, default=0)
    args = ap.parse_args()
    I = load_instance(); rows = {r['idx']: r for r in read_census_table()}
    r = rows[args.idx]; pm = r['rep_mask']
    raw = open(os.path.join(R40, 'residual.cnf')).read()
    clauses = []
    for line in raw.splitlines():
        if line.startswith('p ') or not line.strip(): continue
        clauses.append([int(x) for x in line.split()[:-1]])
    pvs = I['pair_vars']; svs = set(I['sing_vars']); nvs = set(I['neut_vars'])
    for i, v in enumerate(pvs):
        clauses.append([(v+1) if ((pm>>i)&1) else -(v+1)])
    masks = load_known_masks()
    hints = []
    for lab, full in masks:
        sel = [j for j in range(372) if (full >> I['cand'][j]) & 1]
        m = 0
        for i, j in enumerate(pvs):
            if j in sel: m |= 1<<i
        if m == pm:
            hints.append(sel)
    assert hints
    hint = hints[min(args.hint_line, len(hints)-1)]
    t0 = time.time()
    s = Solver(name=args.solver, bootstrap_with=clauses)
    try: s.set_phases([v+1 for v in hint])
    except Exception as e: print('set_phases failed', e, flush=True)
    block_counts = {}
    total = 0; calls = 0; seen_models = set(); timedout=False
    def check_model(model):
        nonlocal total
        sel = frozenset(j for j in range(372) if model[j] > 0)
        loads = [0]*400
        for j in sel:
            for p in I['vp'][j]: loads[p] += 1
        assert len(sel)==96 and all(loads[p]==I['dem'][p] for p in range(400)), 'bad model'
        # pair vars fixed
        for i,v in enumerate(pvs):
            assert (v in sel) == bool((pm>>i)&1), 'pair mismatch'
        assert sel not in seen_models, 'duplicate model'
        seen_models.add(sel)
        total += 1
        return sel
    while True:
        if time.time()-t0 > args.tlim:
            timedout=True; break
        sat = s.solve()
        calls += 1
        if not sat: break
        sel = check_model(s.get_model())
        block = tuple(sorted(j for j in sel if j in svs))
        neut = tuple(sorted(j for j in sel if j in nvs))
        if block not in block_counts:
            block_counts[block] = 0
            print(f'[{time.time()-t0:.2f}s] NEW BLOCK #{len(block_counts)} models_total={total} calls={calls}', flush=True)
        else:
            print(f'[{time.time()-t0:.2f}s] sibling block#{list(block_counts).index(block)+1} models_total={total}', flush=True)
        block_counts[block] += 1
        # block neutral completions first (small clause)
        s.add_clause([-(j+1) for j in neut])
        # If we know all completions for this block? cannot know before UNSAT; so neutral clause only.
        # To avoid unbounded sibling search before moving on, no.
    # after SAT exhausted or timeout
    # determine if all blocks found: SAT UNSAT means complete; timedout otherwise
    elapsed = time.time()-t0
    res = dict(idx=args.idx, k=r['k'], solver=args.solver, total_found=total, expected=r['count'],
               blocks_found=len(block_counts), block_mult_hist={str(v):sum(1 for x in block_counts.values() if x==v) for v in sorted(set(block_counts.values()))},
               complete=(not timedout), timedout=timedout, wall=elapsed, tlim=args.tlim, calls=calls)
    print('RESULT '+json.dumps(res), flush=True)
    if args.out: json.dump(res, open(args.out,'w'), indent=1)
    try: s.delete()
    except Exception: pass
if __name__ == '__main__':
    main()
