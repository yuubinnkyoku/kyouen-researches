import json, os, itertools, collections, time, sys
import numpy as np
from ortools.sat.python import cp_model
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R40=os.path.join(ROOT,'research/experiments/w37-c4-sat-enum-round40-20261227')
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
meta=json.load(open(os.path.join(R40,'cnf_meta.json')))
lines=[set(l) for l in meta['lines']]
cand=list(map(int,meta['cand'])); candset=set(cand); anchors=set(meta['anchor_lines']); dem=list(meta['dem'])
struct=json.load(open(os.path.join(R42,'structure.json')))
pairs=struct['pair_lines']; pvar=[p['var0'] for p in pairs]
# point -> all lines through it (full)
pt_lines=collections.defaultdict(list)
for li,l in enumerate(lines):
    for p in l: pt_lines[p].append(li)
# point -> candidate vars through it
pt_vars=collections.defaultdict(list)
for j,li in enumerate(cand):
    for p in lines[li]: pt_vars[p].append(j)
TARGETS={3:[0,2],5:[0,1,2],14:[0,1,6],15:[0,2,6],32:[0,2,6,7]}

def solve_subsystem(P, interior_points, label, tlim=20.0, workers=1, rand_seed=1, lin=1, verbose=True):
    interior=set(interior_points)
    vars_needed=sorted({j for p in interior for j in pt_vars[p]})
    # fixed pair statuses: selected P =>1, others=>0
    model=cp_model.CpModel()
    x={j:model.NewBoolVar(f'x{j}') for j in vars_needed}
    for q in range(12):
        j=pvar[q]
        if q in P:
            if j not in x:
                print('WARN selected pair var not in subsystem?',q)
                continue
            model.Add(x[j]==1)
        elif j in x:
            model.Add(x[j]==0)
    # constraints at interior points only
    for p in sorted(interior):
        vs=[j for j in pt_vars[p] if j in x]
        rhs=dem[p]
        model.Add(sum(x[j] for j in vs)==rhs)
    solver=cp_model.CpSolver()
    solver.parameters.max_time_in_seconds=tlim
    solver.parameters.num_search_workers=workers
    solver.parameters.random_seed=rand_seed
    solver.parameters.linearization_level=lin
    solver.parameters.cp_model_presolve=True
    t=time.time(); st=solver.Solve(model); dt=time.time()-t
    name=solver.StatusName(st)
    if verbose:
        print(f'{label}: P={P} |V|={len(interior)} vars={len(vars_needed)} fixed1={len(P)} status={name} time={dt:.2f} branches={solver.NumBranches()} conflicts={solver.NumConflicts()}',flush=True)
    return st,name,vars_needed,dt

def closure_points(P, depth):
    """depth=1: points on P lines. depth=2: points on all (full) lines meeting points on P lines. Iteratively expand point set by lines meeting current points."""
    V=set()
    for q in P: V |= lines[cand[pvar[q]]]
    for _ in range(depth-1):
        V2=set(V)
        # all lines meeting V: add all their points
        Ls=set()
        for p in V: Ls.update(pt_lines[p])
        for li in Ls: V2 |= lines[li]
        V=V2
    return V

def solve_ub(P, interior_points, label, tlim=20.0, workers=1, rand_seed=1, lin=1):
    interior=set(interior_points)
    vars_needed=sorted({j for p in interior for j in pt_vars[p]})
    model=cp_model.CpModel(); x={j:model.NewBoolVar(f'x{j}') for j in vars_needed}
    for q in range(12):
        j=pvar[q]
        if j not in x: continue
        model.Add(x[j]==(1 if q in P else 0))
    for p in range(400):
        vs=[j for j in pt_vars[p] if j in x]
        if p in interior:
            model.Add(sum(x[j] for j in vs)==dem[p])
        else:
            model.Add(sum(x[j] for j in vs)<=dem[p])
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=tlim; solver.parameters.num_search_workers=workers; solver.parameters.random_seed=rand_seed; solver.parameters.linearization_level=lin
    t=time.time(); st=solver.Solve(model); dt=time.time()-t
    print(f'{label} UB: P={P} |V|={len(interior)} vars={len(vars_needed)} status={solver.StatusName(st)} time={dt:.2f} branches={solver.NumBranches()} conflicts={solver.NumConflicts()}',flush=True)
    return st

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'layers'
    if mode=='solve_ub':
        idx=int(sys.argv[2]); dep=int(sys.argv[3]); tlim=float(sys.argv[4]) if len(sys.argv)>4 else 20.0; workers=int(sys.argv[5]) if len(sys.argv)>5 else 1
        solve_ub(TARGETS[idx],closure_points(TARGETS[idx],dep),f'idx{idx}_d{dep}',tlim=tlim,workers=workers)
        sys.exit(0)
    if mode=='layers':
        for idx,P in TARGETS.items():
            for dep in [1,2,3]:
                V=closure_points(P,dep)
                # report point class counts
                cnt=collections.Counter(dem[p] for p in V)
                print('idx',idx,'depth',dep,'|V|',len(V),'D counts',dict(cnt))
            print()
    elif mode=='solve':
        idx=int(sys.argv[2]); dep=int(sys.argv[3]); tlim=float(sys.argv[4]) if len(sys.argv)>4 else 20.0
        workers=int(sys.argv[5]) if len(sys.argv)>5 else 1
        lin=int(sys.argv[6]) if len(sys.argv)>6 else 1
        P=TARGETS[idx]
        V=closure_points(P,dep)
        solve_subsystem(P,V,f'idx{idx}_d{dep}',tlim=tlim,workers=workers,lin=lin)
