import json, os, sys, time, collections, itertools
from ortools.sat.python import cp_model

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R40=os.path.join(ROOT,'research/experiments/w37-c4-sat-enum-round40-20261227')
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
meta=json.load(open(os.path.join(R40,'cnf_meta.json')))
lines=[list(map(int,l)) for l in meta['lines']]; cand=list(map(int,meta['cand'])); dem=list(map(int,meta['dem']))
struct=json.load(open(os.path.join(R42,'structure.json')))
pairs=struct['pair_lines']; pvar=[p['var0'] for p in pairs]
D1=[p for p in range(400) if dem[p]==1]; D2=[p for p in range(400) if dem[p]==2]
h1=[[p for p in lines[cand[j]] if dem[p]==1] for j in range(372)]
h2=[[p for p in lines[cand[j]] if dem[p]==2] for j in range(372)]
kvars=[j for j in range(372) if len(h1[j])==2]
svars=[j for j in range(372) if len(h1[j])==1]
nvars=[j for j in range(372) if len(h1[j])==0]
assert kvars==pvar
pair_of_var={pvar[q]:q for q in range(12)}
# pair D2 points and singleton metadata
pair_d2=[set(p['d2_points']) for p in pairs]
assert all(len(s)==6 for s in pair_d2)
# each D2 point on how many pair lines
pd2_owner={}
for q in range(12):
    for p in pair_d2[q]:
        assert p not in pd2_owner
        pd2_owner[p]=q
sing_meta={}
for j in svars:
    u=h1[j][0]; own=[q for q in range(12) if pvar[q] in kvars]  # placeholder
    # owner pair is the pair line through D1 point u
    ownq=[q for q in range(12) if u in pairs[q]['d1_points']]
    assert len(ownq)==1
    t=[q for q in range(12) if set(h2[j])&pair_d2[q]]
    assert len(t)==1
    sing_meta[j]=(ownq[0],u,t[0])
# neutral meet pattern
neut_meet={}
for j in nvars:
    met=tuple(q for q in range(12) if set(h2[j])&pair_d2[q])
    neut_meet[j]=met

TARGETS={3:[0,2],15:[0,2,6],5:[0,1,2],14:[0,1,6],32:[0,2,6,7]}

def build_point_subset(P, which='pairD2', workers=4, tlim=20):
    """Relaxation: pair variables fixed by P; point eqs only for subset of D2 points.
    which='pairD2': all 72 D2 points on pair lines, plus D1 eqs.
    """
    P=set(P); k=len(P)
    model=cp_model.CpModel()
    x={j:model.NewBoolVar(f'x{j}') for j in range(372)}
    for q in range(12):
        model.Add(x[pvar[q]]==(1 if q in P else 0))
    # D1 equations
    for p in D1:
        vs=[j for j in svars if p in h1[j]]
        pairvar=[j for j in kvars if p in h1[j]]
        assert len(pairvar)==1
        model.Add(x[pairvar[0]]+sum(x[j] for j in vs)==1)
    pset=set()
    if which in ('pairD2','allD2'):
        for q in range(12): pset |= pair_d2[q]
    if which=='allD2':
        pset=set(D2)
    for p in sorted(pset):
        vs=[j for j in range(372) if p in h2[j]]
        model.Add(sum(x[j] for j in vs)==2)
    return model,x

def run_subset(idx, which='pairD2', tlim=20, workers=4, seed=1):
    P=TARGETS[idx]
    t0=time.time(); model,x=build_point_subset(P,which,workers,tlim)
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=tlim; solver.parameters.num_search_workers=workers; solver.parameters.random_seed=seed
    st=solver.Solve(model); dt=time.time()-t0
    print(f'idx{idx} P={P} which={which} status={solver.StatusName(st)} time={dt:.2f} branches={solver.NumBranches()} conflicts={solver.NumConflicts()}',flush=True)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        sel=[j for j in range(372) if solver.Value(x[j])]
        loads=[0]*400
        for j in sel:
            for p in lines[cand[j]]: loads[p]+=1
        print(' selected',len(sel),'loads full',collections.Counter(loads),'valid full',all(loads[p]==dem[p] for p in range(400)))
    return solver.StatusName(st),dt,solver

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'relax'
    if mode=='relax':
        which=sys.argv[2] if len(sys.argv)>2 else 'pairD2'
        tlim=float(sys.argv[3]) if len(sys.argv)>3 else 20
        workers=int(sys.argv[4]) if len(sys.argv)>4 else 4
        for idx in [3,15]:
            run_subset(idx,which,tlim,workers)
    elif mode=='stats':
        # verify structural double counts
        print('pairD2',sum(len(s) for s in pair_d2), 'nons',len(pd2_owner))
        for q in range(12):
            pts=sorted(pair_d2[q])
            print('q',q,'pts',pts)
            for p in pts:
                inc=[j for j in nvars if p in h2[j]]
                sng=[j for j in svars if p in h2[j]]
                print(' p',p,'N',[(j,neut_meet[j]) for j in inc],'S',[(j,sing_meta[j]) for j in sng])
