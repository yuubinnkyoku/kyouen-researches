"""LNS CP-SAT around repaired nearest seed for a24 trade extension.

Variables are only lines freed from a starting cover C0 (size 200 or 201):
  old_free: selected movable lines (not in forced target); z_i=1 means kept
  new_free: unselected allowed lines (not in forbidden side); y_j=1 means added
All other lines are fixed. Forced side target lines are fixed 1; forbidden side fixed 0.
Point residual equality constraints automatically enforce final size 200.
"""
import argparse, json, os, sys, time, random, itertools
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane

ap = argparse.ArgumentParser()
ap.add_argument('--orient', choices=['A', 'R'], default='A')
ap.add_argument('--kold', type=int, default=69)
ap.add_argument('--knew', type=int, default=66)
ap.add_argument('--trials', type=int, default=20)
ap.add_argument('--time', type=float, default=15.0)
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--seed0', type=int, default=1)
ap.add_argument('--restarts_per_trial', type=int, default=1)
ap.add_argument('--out', default=None)
ap.add_argument('--log', default=None)
args = ap.parse_args()

def log(msg):
    line = f'{time.strftime("%H:%M:%S")} {msg}'
    print(line, flush=True)
    if args.log:
        with open(args.log, 'a') as f:
            f.write(line + '\n')

W = wplane.build(7)
lines = [sorted(L) for L in W['iso_lines']]
ptr = W['lines_through']
D = json.load(open(os.path.join(HERE, 'setup_data.json')))
if args.orient == 'A':
    target = set(D['A']); forbid = set(D['R']); C0 = sorted(D['C0_A'])
else:
    target = set(D['R']); forbid = set(D['A']); C0 = sorted(D['C0_R'])
C0 = set(C0)
assert not (C0 & forbid)
assert target <= C0, (len(target - C0))

def loads(C):
    L = [0]*400
    for li in C:
        for p in lines[li]:
            L[p] += 1
    return L

def hist(L):
    h = {}
    for x in L:
        h[x] = h.get(x, 0) + 1
    return h

L0 = loads(C0)
hi = [p for p in range(400) if L0[p] > 4]
lo = [p for p in range(400) if L0[p] < 4]
old_all = sorted(C0 - target)          # movable selected
new_all = sorted(set(range(400)) - C0 - forbid)  # movable unselected allowed
assert len(old_all) + len(target) == len(C0)
log(f'orient {args.orient}: |C0|={len(C0)} target={len(target)} forbid={len(forbid)} old_all={len(old_all)} new_all={len(new_all)} hist={hist(L0)} hi={len(hi)} lo={len(lo)}')
old_touch_hi = [li for li in old_all if any(L0[p] == 5 for p in lines[li])]
new_touch_lo = [li for li in new_all if any(L0[p] == 3 for p in lines[li])]
# more general: touching any defect point
old_touch = [li for li in old_all if any(L0[p] != 4 for p in lines[li])]
new_touch = [li for li in new_all if any(L0[p] != 4 for p in lines[li])]
log(f'old touching hi {len(old_touch_hi)}, touching any defect {len(old_touch)}; new touching lo {len(new_touch_lo)}, any defect {len(new_touch)}')

def make_neighborhood(rng, kold, knew):
    old_free = set()
    # cover every high point with at least one selected movable line
    for p in hi:
        cand = [li for li in ptr[p] if li in old_all]
        assert cand, ('no movable old through hi', p)
        old_free.add(rng.choice(cand))
    # fill old_free: prefer remaining lines touching hi, then touching any defect, then others
    for pool in (old_touch_hi, old_touch, old_all):
        rest = [li for li in pool if li not in old_free]
        rng.shuffle(rest)
        for li in rest:
            if len(old_free) >= kold:
                break
            old_free.add(li)
        if len(old_free) >= kold:
            break
    if len(old_free) > kold:
        # need to keep minimum cover of hi; trim only redundant lines
        pass
    new_free = set()
    for p in lo:
        cand = [li for li in ptr[p] if li in new_all]
        assert cand, ('no movable new through lo', p)
        new_free.add(rng.choice(cand))
    for pool in (new_touch_lo, new_touch, new_all):
        rest = [li for li in pool if li not in new_free]
        rng.shuffle(rest)
        for li in rest:
            if len(new_free) >= knew:
                break
            new_free.add(li)
        if len(new_free) >= knew:
            break
    return sorted(old_free), sorted(new_free)

def presolve_check(old_free, new_free):
    """Return (ok, residual) trivial feasibility tests."""
    ofs = set(old_free); nfs = set(new_free)
    fixed = C0 - ofs
    Lf = loads(fixed)
    resid = [4 - Lf[p] for p in range(400)]
    bad = []
    for p in range(400):
        r = sum(1 for li in ptr[p] if li in ofs)
        s = sum(1 for li in ptr[p] if li in nfs)
        d = resid[p]
        if d < 0 or d > r + s:
            bad.append((p, d, r, s, L0[p]))
        # if d==0 then chosen z,y through p all zero is forced only if sum=0 possible yes
    return len(bad) == 0, resid, bad

def solve_one(old_free, new_free, tlim, seed, hints=None):
    model = cp_model.CpModel()
    z = {li: model.NewBoolVar(f'z_{li}') for li in old_free}
    y = {li: model.NewBoolVar(f'y_{li}') for li in new_free}
    ofs = set(old_free); nfs = set(new_free)
    fixed = C0 - ofs
    Lf = loads(fixed)
    for p in range(400):
        vars_p = [z[li] for li in ptr[p] if li in ofs] + [y[li] for li in ptr[p] if li in nfs]
        d = 4 - Lf[p]
        if not vars_p:
            if d != 0:
                return 'PRESOLVE_INFEAS', None, None
            continue
        if d < 0 or d > len(vars_p):
            return 'PRESOLVE_INFEAS', None, None
        model.Add(sum(vars_p) == d)
    # optional hints
    if hints:
        zset, yset = hints
        for li, v in z.items():
            model.AddHint(v, 1 if li in zset else 0)
        for li, v in y.items():
            model.AddHint(v, 1 if li in yset else 0)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = tlim
    solver.parameters.num_search_workers = args.workers
    solver.parameters.random_seed = seed
    # solver.parameters.log_search_progress = True
    status = solver.Solve(model)
    st = solver.StatusName(status)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = [li for li, v in z.items() if solver.Value(v) == 1]
        added = [li for li, v in y.items() if solver.Value(v) == 1]
        C = sorted((fixed | set(chosen)) | set(added))
        return st, C, solver.WallTime()
    return st, None, solver.WallTime()

def verify(C):
    C = sorted(set(C))
    if len(C) != 200:
        return False, f'len {len(C)}'
    L = loads(C)
    h = hist(L)
    if h != {4: 400}:
        return False, f'hist {h}'
    if not target <= set(C):
        return False, 'target missing'
    if set(C) & forbid:
        return False, 'forbid present'
    return True, 'OK loads{4:400}'

def switch(C):
    """C' = (C - target) union forbid (opposite orientation cover)."""
    return sorted((set(C) - target) | forbid)

if __name__ == '__main__':
    rng = random.Random(args.seed0)
    os.makedirs(HERE, exist_ok=True)
    results = []
    t_start = time.time()
    for trial in range(args.trials):
        old_free, new_free = make_neighborhood(rng, args.kold, args.knew)
        ok, resid, bad = presolve_check(old_free, new_free)
        if not ok:
            log(f'trial {trial}: presolve infeasible kold={len(old_free)} knew={len(new_free)} bad={bad[:3]}')
            results.append({'trial': trial, 'status': 'PRESOLVE_INFEAS', 'kold': len(old_free), 'knew': len(new_free), 'bad': bad[:5]})
            continue
        t1 = time.time()
        st, C, wt = solve_one(old_free, new_free, args.time, rng.randrange(1 << 30))
        dt = time.time() - t1
        if C is not None:
            okv, msg = verify(C)
            sw = switch(C)
            oksw, msgsw = verify(sw)
            log(f'trial {trial}: {st} wall={wt:.2f} kold={len(old_free)} knew={len(new_free)} verify={msg} switch_verify={msgsw} |C|={len(C)}')
            rec = {'trial': trial, 'status': st, 'wall': wt, 'kold': len(old_free), 'knew': len(new_free),
                   'C': C, 'switch': sw, 'verify': msg, 'switch_verify': msgsw, 'old_free': old_free, 'new_free': new_free}
            results.append(rec)
            out = args.out or os.path.join(HERE, f'lns_{args.orient}_solution.json')
            json.dump(rec, open(out, 'w'), indent=1)
            log(f'SOLUTION SAVED {out}')
            break
        else:
            log(f'trial {trial}: {st} wall={wt:.2f} kold={len(old_free)} knew={len(new_free)}')
            results.append({'trial': trial, 'status': st, 'wall': wt, 'kold': len(old_free), 'knew': len(new_free)})
    log(f'done total wall {time.time()-t_start:.1f}s trials={len(results)}')
    json.dump({'args': vars(args), 'results': results}, open(args.out + '.runs.json', 'w'), indent=1)
