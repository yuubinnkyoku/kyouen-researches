import json, os, collections, itertools, time, sys
from ortools.sat.python import cp_model
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R40=os.path.join(ROOT,'research/experiments/w37-c4-sat-enum-round40-20261227')
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
meta=json.load(open(os.path.join(R40,'cnf_meta.json')))
lines=[list(map(int,l)) for l in meta['lines']]; cand=list(map(int,meta['cand'])); dem=meta['dem']
struct=json.load(open(os.path.join(R42,'structure.json')))
pairs=struct['pair_lines']; pvar=[p['var0'] for p in pairs]
D1=[p for p in range(400) if dem[p]==1]; D2=[p for p in range(400) if dem[p]==2]
h1=[[p for p in lines[cand[j]] if dem[p]==1] for j in range(372)]
h2=[[p for p in lines[cand[j]] if dem[p]==2] for j in range(372)]
kvars=set(j for j in range(372) if len(h1[j])==2)
svars=set(j for j in range(372) if len(h1[j])==1)
nvars=set(j for j in range(372) if len(h1[j])==0)
XA={0,3,5}; YA={1,2,4}; XB={6,8,11}; YB={7,9,10}; A=set(range(6)); B=set(range(6,12))
O6={tuple(sorted(x)) for x in [(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)]}
Ecross={tuple(sorted((a,b))) for X,Y in [(XA,YA),(XB,YB)] for a in X for b in Y}
M=set()
for S in [XA,YA,XB,YB]:
    for a,b in itertools.combinations(sorted(S),2): M.add(tuple(sorted((a,b))))
Mpairs=sorted(M)
d1idx={p:i for i,p in enumerate(D1)}
# endpoint map (keyed by d1 index)
endpoint_pair={}
for p in pairs:
    for e in p['d1_endpoints']: endpoint_pair[e]=p['pair_idx']
# singleton var metadata
sing_meta={}
for j in svars:
    u=h1[j][0]; own=endpoint_pair[d1idx[u]]; t=[q for q in range(12) if set(h2[j])&set(pairs[q]['d2_points'])][0]
    sing_meta[j]=(own,u,t)
# neutral meet set metadata
neut_meet={}
for j in nvars:
    pts=set(h2[j]); met=tuple(q for q in range(12) if pts & set(pairs[q]['d2_points']))
    neut_meet[j]=met
E_var={}
for j in nvars:
    met=neut_meet[j]
    if len(met)==2:
        key=tuple(sorted(met)); E_var.setdefault(key,[]).append(j)
assert all(len(v)==6 for v in E_var.values())
# MM neutrals mapping pair of M pairs (A,B) -> var
MM_var={}
for j in nvars:
    met=neut_meet[j]
    if len(met)==4:
        a=tuple(sorted(q for q in met if q<6)); b=tuple(sorted(q for q in met if q>=6)); MM_var[(a,b)]=j
assert len(E_var)==18 and len(MM_var)==36
ZVars=sorted(j for j in nvars if len(neut_meet[j])==0)
assert len(ZVars)==72

def build(P, cuts=True, workers=1, seed=1, lin=1, presolve=True):
    P=set(P); k=len(P)
    model=cp_model.CpModel(); x={j:model.NewBoolVar(f'x{j}') for j in range(372)}
    # exact point equations
    for p in D1+D2:
        vs=[j for j in range(372) if p in h2[j] or p in h1[j]]
        model.Add(sum(x[j] for j in vs)==dem[p])
    for q in range(12):
        model.Add(x[pvar[q]]==(1 if q in P else 0))
    if not cuts: return model,x
    # aggregate definitions
    S={q:model.NewIntVar(0,12,f'S{q}') for q in range(12)}
    E={pr:model.NewIntVar(0,6,f'e{pr[0]}_{pr[1]}') for pr in sorted(Ecross)}
    MM={ab:model.NewBoolVar(f'm{ab[0][0]}{ab[0][1]}_{ab[1][0]}{ab[1][1]}') for ab in sorted(MM_var)}
    Z=model.NewIntVar(0,72,'Z')
    for q in range(12):
        # S_q sums singleton vars targeting q
        sv=[j for j,(own,u,t) in sing_meta.items() if t==q]
        model.Add(S[q]==sum(x[j] for j in sv))
        # N_q defs
        if q in A: others=YA if q in XA else XA
        else: others=YB if q in XB else XB
        Nterms=[E[tuple(sorted((q,r)))] for r in others]
        if q in A: Mp=[tuple(sorted((q,r))) for r in (XA if q in XA else YA) if r!=q]
        else: Mp=[tuple(sorted((q,r))) for r in (XB if q in XB else YB) if r!=q]
        if q in A:
            for a in Mp:
                for b in Mpairs:
                    if b[0]>=6: Nterms.append(MM[(a,b)])
        else:
            for b in Mp:
                for a in Mpairs:
                    if a[0]<6: Nterms.append(MM[(a,b)])
        model.Add(6*(1 if q in P else 0)+S[q]+sum(Nterms)==12)
    for pr,js in E_var.items(): model.Add(E[pr]==sum(x[j] for j in js))
    for ab,j in MM_var.items(): model.Add(MM[ab]==x[j])
    model.Add(Z==sum(x[j] for j in ZVars))
    # global aggregates
    EA=sum(E[pr] for pr in E if pr[0]<6); EB=sum(E[pr] for pr in E if pr[0]>=6); MMs=sum(MM.values())
    kA=len(P&A); kB=len(P&B)
    model.Add(EA+MMs==30-3*kA+kB)
    model.Add(EB+MMs==30-3*kB+kA)
    model.Add(Z+EA+EB+MMs==72+k)
    # parity / integer even cuts
    ea2=model.NewIntVar(0,27,'ea2'); model.Add(EA==2*ea2)
    eb2=model.NewIntVar(0,27,'eb2'); model.Add(EB==2*eb2)
    z2=model.NewIntVar(0,36,'z2'); model.Add(Z==2*z2)
    mm2=model.NewIntVar(0,18,'mm2'); model.Add(MMs==2*mm2+(k%2))
    # colour equations per block
    for blk,X,Y in [('A',XA,YA),('B',XB,YB)]:
        SX=sum(S[q] for q in X); SY=sum(S[q] for q in Y)
        if blk=='A':
            MMXX=sum(MM[(a,b)] for a in sorted(M) if a[0] in X for b in Mpairs if b[0]>=6)
            MMYY=sum(MM[(a,b)] for a in sorted(M) if a[0] in Y for b in Mpairs if b[0]>=6)
        else:
            MMXX=sum(MM[(a,b)] for b in sorted(M) if b[0] in X for a in Mpairs if a[0]<6)
            MMYY=sum(MM[(a,b)] for b in sorted(M) if b[0] in Y for a in Mpairs if a[0]<6)
        EB_blk=sum(E[pr] for pr in E if pr[0] in (X|Y))
        xa=len(P&X); ya=len(P&Y)
        model.Add(SX+EB_blk+2*MMXX==36-6*xa)
        model.Add(SY+EB_blk+2*MMYY==36-6*ya)
    return model,x

def run(P, tlim, workers=1, seed=1, lin=1, cuts=True, presolve=True, tag=''):
    t0=time.time(); model,x=build(P,cuts=cuts,workers=workers,seed=seed,lin=lin,presolve=presolve)
    solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=tlim; solver.parameters.num_search_workers=workers; solver.parameters.random_seed=seed; solver.parameters.linearization_level=lin; solver.parameters.cp_model_presolve=presolve
    st=solver.Solve(model); dt=time.time()-t0
    name=solver.StatusName(st)
    print(f'{tag}P={P} cuts={cuts} workers={workers} seed={seed} lin={lin} status={name} time={dt:.2f} branches={solver.NumBranches()} conflicts={solver.NumConflicts()}',flush=True)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        sel=[j for j in range(372) if solver.Value(x[j])]
        # verify raw
        loads=[0]*400
        for j in sel:
            for p in lines[cand[j]]: loads[p]+=1
        ok=all(loads[p]==dem[p] for p in range(400))
        print(' model selected',len(sel),'valid',ok,'pair vars',[q for q in range(12) if x[pvar[q]] in sel or solver.Value(x[pvar[q]])])
    return name,dt,solver

if __name__=='__main__':
    mode=sys.argv[1] if len(sys.argv)>1 else 'controls'
    TARGETS={3:[0,2],5:[0,1,2],14:[0,1,6],15:[0,2,6],32:[0,2,6,7]}
    if mode=='controls':
        for P in [[0,1],[1,2],[0,6],[1,2,6]]:
            run(P,10,workers=1,seed=1,lin=1,cuts=True,tag='control ')
    elif mode=='target':
        idx=int(sys.argv[2]); tlim=float(sys.argv[3]); workers=int(sys.argv[4]) if len(sys.argv)>4 else 1; seed=int(sys.argv[5]) if len(sys.argv)>5 else 1
        run(TARGETS[idx],tlim,workers=workers,seed=seed,lin=1,cuts=True,tag=f'idx{idx} ')
