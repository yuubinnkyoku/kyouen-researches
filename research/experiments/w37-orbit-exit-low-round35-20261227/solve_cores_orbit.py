#!/usr/bin/env python3
"""Exact residual third-completion CP-SAT for high-overlap orbit/literal cores.
Adapted from tracked round32 scripts/solve_cores.py. Scratch only.
"""
from __future__ import annotations
import argparse, json, sys, time, os
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
from ortools.sat.python import cp_model

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-quotient-exact-20261206'))
sys.path.insert(0, str(EXP / 'w37-drat-a20-round29-20261227'))
import common

G = {}

def init_assets():
    pts, lines, through, pop = common.get_geom()
    A = np.zeros((400, 400), dtype=np.uint8)
    for li, L in enumerate(lines):
        for p in L:
            A[p, li] = 1
    assert int(A.sum()) == 3200
    orbit_masks = []
    orbit_oids = []
    with (HERE / 'orbit_distinct_map.tsv').open() as f:
        hdr = f.readline()
        for ln in f:
            idx, oid, h = ln.rstrip('\n').split('\t')
            orbit_masks.append(int(h, 16)); orbit_oids.append(int(oid))
    assert len(orbit_masks) == 38996
    oc = json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
    known = [int(h, 16) for h in oc['mask_hex']]
    assert len(known) == 10080 and len(set(known)) == 10080
    assert all(m.bit_count() == 100 for m in orbit_masks + known)
    G.update(A=A, lines=lines, orbit=orbit_masks, oids=orbit_oids,
             orbit_set=set(orbit_masks), known=known, known_set=set(known))
    return G

def mask_lines(m):
    return [l for l in range(400) if (m >> l) & 1]

def load_pairs(source, min_ov, max_ov, only_nonliteral=True, max_pairs=None):
    pairs = []
    # Full exact scan dumps include every pair with overlap >=48.
    if source == 'OO':
        for ln in (HERE / 'scan_OO_ge48.tsv').read_text().splitlines()[1:]:
            ov, i, j, oidi, oidj = ln.split('\t')
            ov, i, j = int(ov), int(i), int(j)
            if min_ov <= ov <= max_ov:
                pairs.append(dict(source='OO', overlap=ov, i=i, j=j, a_kind='orbit', b_kind='orbit', a_id=i, b_id=j))
    else:
        for ln in (HERE / 'scan_OK_ge48.tsv').read_text().splitlines()[1:]:
            ov, i, kj, oidi = ln.split('\t')
            ov, i, kj = int(ov), int(i), int(kj)
            if not (min_ov <= ov <= max_ov) or ov == 100:
                continue
            oi = G['orbit'][i]
            k = G['known'][kj]
            if only_nonliteral and oi in G['known_set'] and k in G['known_set']:
                continue
            pairs.append(dict(source='OK', overlap=ov, i=i, j=kj, a_kind='orbit', b_kind='literal', a_id=i, b_id=kj))
    pairs.sort(key=lambda p: (-p['overlap'], p['source'], p['i'], p['j']))
    for rank, p in enumerate(pairs, 1):
        p['rank'] = rank
    if max_pairs: pairs = pairs[:max_pairs]
    return pairs

class Collector(cp_model.CpSolverSolutionCallback):
    def __init__(self, xs, cand, r, start, max_solutions):
        super().__init__()
        self.xs=xs; self.cand=cand; self.r=r; self.start=start; self.max_solutions=max_solutions
        self.sols=[]; self.times=[]; self.limit_hit=False
    def on_solution_callback(self):
        t=time.time()-self.start
        sel=sorted(self.cand[j] for j,v in enumerate(self.xs) if self.Value(v))
        assert len(sel)==self.r,(len(sel),self.r)
        self.sols.append(sel); self.times.append(round(t,3))
        if self.max_solutions is not None and len(self.sols)>=self.max_solutions:
            self.limit_hit=True
            self.StopSearch()

def solve_pair(pair, time_limit, enumerate_all, seed, max_solutions, exclude_known=True):
    A = G['A']; lines = G['lines']
    if pair['source'] == 'OO':
        s = G['orbit'][pair['i']]; t = G['orbit'][pair['j']]
    else:
        s = G['orbit'][pair['i']]; t = G['known'][pair['j']]
    c = pair['overlap']
    C = s & t
    assert C.bit_count() == c == pair['overlap'], (C.bit_count(), c)
    Cl = mask_lines(C)
    incC = A[:, Cl].sum(axis=1).astype(int)
    d = 2 - incC
    assert int(d.min()) >= 0 and int(d.max()) <= 2
    r = 100 - c
    assert int(incC.sum()) == 8*c and int(d.sum()) == 8*r
    sat = d == 0
    bad = A[sat].sum(axis=0) > 0
    cand = [l for l in range(400) if not ((C >> l) & 1) and not bad[l]]
    cs = set(cand)
    R_s = mask_lines(s & ~C)  # s\C
    R_t = mask_lines(t & ~C)  # t\C
    assert len(R_s) == len(R_t) == r and set(R_s) <= cs and set(R_t) <= cs
    assert not (set(R_s) & set(R_t))
    model = cp_model.CpModel()
    xs = [model.NewBoolVar(f'x_{l}') for l in cand]
    for p in range(400):
        if d[p] > 0:
            vs = [xs[j] for j, l in enumerate(cand) if A[p, l]]
            assert len(vs) >= int(d[p])
            model.Add(sum(vs) == int(d[p]))
    model.Add(sum(xs) == r)
    if exclude_known:
        sRs = set(R_s); sRt = set(R_t)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in sRs) <= r - 1)
        model.Add(sum(xs[j] for j, l in enumerate(cand) if l in sRt) <= r - 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = float(time_limit)
    solver.parameters.num_search_workers = 1 if enumerate_all else 8
    solver.parameters.random_seed = int(seed)
    solver.parameters.enumerate_all_solutions = bool(enumerate_all)
    start = time.time()
    col = Collector(xs, cand, r, start, max_solutions if enumerate_all else None)
    status = solver.Solve(model, col)
    elapsed = time.time() - start
    st = solver.StatusName(status)
    # classify each solution
    sols_info = []
    for X in col.sols:
        Xmask = 0
        for l in X: Xmask |= 1 << l
        U = C | Xmask
        # validation via incidence matrix + manual geometry tuples
        ls = mask_lines(U)
        manual_ok = (len(ls) == len(set(ls)) == 100)
        loads = [0]*400
        if manual_ok:
            for l in ls:
                for p in lines[l]: loads[p] += 1
        manual_ok = manual_ok and len(loads) == 400 and min(loads) == max(loads) == 2
        matrix_ok = bool(np.array_equal(A[:, ls].sum(axis=1).astype(int), np.full(400, 2)))
        res_ok = bool(np.array_equal(A[:, sorted(X)].sum(axis=1).astype(int), d))
        in_known = U in G['known_set']; in_orbit = U in G['orbit_set']
        if in_known: cls = 'literal_known10080'
        elif in_orbit: cls = 'orbit39000_nonliteral'
        else: cls = 'OUTSIDE_sampled_orbit_and_literal'
        sols_info.append(dict(X=X, U_hex=f'{U:0100x}', U_mask=str(U), in_known10080=in_known,
                              in_orbit39000=in_orbit, classification=cls,
                              manual_load_ok=manual_ok, matrix_load_ok=matrix_ok, residual_load_ok=res_ok))
    out = dict(source=pair['source'], pair=[pair['i'], pair['j']], a_kind=pair['a_kind'], b_kind=pair['b_kind'],
               a_id=pair['a_id'], b_id=pair['b_id'], overlap=c, r=r,
               candidates=len(cand), known_residuals=[R_s, R_t],
               status=st, elapsed_s=round(elapsed,3), wall_s=round(solver.WallTime(),3),
               branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
               solutions=sols_info, solution_times=col.times, limit_hit=col.limit_hit,
               max_solutions=max_solutions,
               enumeration_complete=(status == cp_model.OPTIMAL and not col.limit_hit),
               exclude_known=exclude_known,
               solver_params=dict(max_time_in_seconds=time_limit, num_search_workers=1 if enumerate_all else 8, seed=seed, enumerate_all_solutions=enumerate_all))
    return out

def worker(args):
    pair, time_limit, enumerate_all, seed, max_solutions, exclude_known = args
    try:
        return solve_pair(pair, time_limit, enumerate_all, seed, max_solutions, exclude_known)
    except Exception as e:
        import traceback
        return dict(source=pair['source'], pair=[pair['i'], pair['j']], a_id=pair['a_id'], b_id=pair['b_id'],
                    overlap=pair['overlap'], error=repr(e), traceback=traceback.format_exc())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--source', choices=['OO','OK','BOTH'], default='BOTH')
    ap.add_argument('--min-overlap', type=int, default=61)
    ap.add_argument('--max-overlap', type=int, default=99)
    ap.add_argument('--time', type=float, default=10.0)
    ap.add_argument('--workers', type=int, default=16)
    ap.add_argument('--seed', type=int, default=20261228)
    ap.add_argument('--max-solutions', type=int, default=50)
    ap.add_argument('--out', required=True)
    ap.add_argument('--no-enumerate', action='store_true')
    ap.add_argument('--include-known', action='store_true')
    ap.add_argument('--allow-literal-literal', action='store_true')
    ap.add_argument('--max-pairs', type=int, default=None)
    ap.add_argument('--shard-k', type=int, default=0)
    ap.add_argument('--shard-n', type=int, default=1)
    args = ap.parse_args()
    init_assets()
    pairs = []
    sources = ['OO','OK'] if args.source == 'BOTH' else [args.source]
    for s in sources:
        pairs += load_pairs(s, args.min_overlap, args.max_overlap, only_nonliteral=not args.allow_literal_literal)
    if args.max_pairs: pairs = pairs[:args.max_pairs]
    if args.shard_n > 1:
        pairs = [p for idx, p in enumerate(pairs) if idx % args.shard_n == args.shard_k]
    print(f'pairs={len(pairs)} source={args.source} overlap={args.min_overlap}..{args.max_overlap} time={args.time} workers={args.workers} enumerate={not args.no_enumerate} only_nonliteral={not args.allow_literal_literal}', flush=True)
    results = []
    outpath = Path(args.out); outpath.parent.mkdir(parents=True, exist_ok=True)
    start = time.time()
    if args.workers <= 1:
        for idx, p in enumerate(pairs):
            r = worker((p, args.time, not args.no_enumerate, args.seed, args.max_solutions, not args.include_known))
            results.append(r)
            print(f"[{idx+1}/{len(pairs)}] {r.get('source')} c={r.get('overlap')} pair={r.get('pair')} status={r.get('status', r.get('error'))} elapsed={r.get('elapsed_s')} sols={len(r.get('solutions', []))} classes={[s['classification'] for s in r.get('solutions', [])]}", flush=True)
            outpath.write_text(json.dumps(dict(arguments=vars(args), results=results), indent=1) + '\n')
    else:
        with ProcessPoolExecutor(max_workers=args.workers, initializer=init_assets) as ex:
            futs = {}
            for p in pairs:
                f = ex.submit(worker, (p, args.time, not args.no_enumerate, args.seed, args.max_solutions, not args.include_known))
                futs[f] = p
            done = 0
            for f in as_completed(futs):
                r = f.result(); results.append(r); done += 1
                print(f"[{done}/{len(pairs)}] {r.get('source')} c={r.get('overlap')} pair={r.get('pair')} status={r.get('status', r.get('error'))} elapsed={r.get('elapsed_s')} sols={len(r.get('solutions', []))} classes={[s['classification'] for s in r.get('solutions', [])]}", flush=True)
        results.sort(key=lambda r: (r.get('source',''), -r.get('overlap',0), r.get('pair',[0,0])))
    outpath.write_text(json.dumps(dict(arguments=vars(args), results=results), indent=1) + '\n')
    print(f'all done in {time.time()-start:.1f}s results={len(results)} out={outpath}', flush=True)

if __name__ == '__main__':
    main()
