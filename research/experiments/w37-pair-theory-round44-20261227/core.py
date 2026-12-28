import json, os, itertools, collections, time, sys
from ortools.sat.python import cp_model
sys.path.insert(0, os.path.dirname(__file__))
from ball import TARGETS, lines, cand, candset, anchors, dem, pvar, pt_vars

def solve_pts(P, S, tlim=2.0, workers=8, seed=1, lin=1):
    S=set(S)
    vars_needed=sorted({j for p in S for j in pt_vars[p]})
    model=cp_model.CpModel(); x={j:model.NewBoolVar(f'x{j}') for j in vars_needed}
    for q in range(12):
        j=pvar[q]
        if j in x: model.Add(x[j]==(1 if q in P else 0))
    for p in sorted(S):
        model.Add(sum(x[j] for j in pt_vars[p] if j in x)==dem[p])
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=tlim; solver.parameters.num_search_workers=workers; solver.parameters.random_seed=seed; solver.parameters.linearization_level=lin
    t=time.time(); st=solver.Solve(model); dt=time.time()-t
    return st,solver.StatusName(st),len(vars_needed),dt,solver

def greedy(idx, per=1.0, workers=8, maxtime=120.0):
    P=TARGETS[idx]
    V0=set()
    for q in P: V0 |= lines[cand[pvar[q]]]
    S=set(V0)
    t0=time.time(); hist=[]
    while True:
        st,name,nv,dt,solver=solve_pts(P,S,tlim=per,workers=workers)
        hist.append((len(S),nv,name,round(dt,2),solver.NumBranches(),solver.NumConflicts()))
        print(f'idx{idx} |S|={len(S)} vars={nv} {name} t={dt:.2f} br={solver.NumBranches()} cf={solver.NumConflicts()}',flush=True)
        if st==cp_model.INFEASIBLE:
            print('UNSAT at |S|',len(S),'S=',sorted(S)); return S,hist
        if time.time()-t0>maxtime:
            print('TIME LIMIT'); return None,hist
        if len(S)==400: print('ALL SAT?'); return S,hist
        # choose point outside S minimizing number of new variables, tie-degree, then index
        # compute current varset once
        vset={j for q in S for j in pt_vars[q]}
        best=None
        for pt in range(400):
            if pt in S: continue
            newv=sum(1 for j in pt_vars[pt] if j not in vset)
            key=(newv,len(pt_vars[pt]),pt)
            if best is None or key<best[0]: best=(key,pt,newv)
        key,pick,newv=best
        # print(' add',pick,'dem',dem[pick],'deg',len(pt_vars[pick]),'newvars',newv)
        S.add(pick)

if __name__=='__main__':
    idx=int(sys.argv[1]); per=float(sys.argv[2]) if len(sys.argv)>2 else 1.0; maxtime=float(sys.argv[3]) if len(sys.argv)>3 else 120.0; workers=int(sys.argv[4]) if len(sys.argv)>4 else 8
    S,hist=greedy(idx,per=per,workers=workers,maxtime=maxtime)
    if S is not None:
        json.dump({'idx':idx,'P':TARGETS[idx],'S':sorted(S),'hist':hist},open(os.path.join(os.path.dirname(__file__),f'core_idx{idx}.json'),'w'))
