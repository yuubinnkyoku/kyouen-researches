import json, os, collections, itertools, time
from ortools.sat.python import cp_model
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
R42=os.path.join(ROOT,'research/experiments/w37-pair-decomposition-round42-20261227')
struct=json.load(open(os.path.join(R42,'structure.json')))
pairs=struct['pair_lines']; pvar=[p['var0'] for p in pairs]
# endpoints: d1 index -> pair index
ep={}
for p in pairs:
    for e in p['d1_endpoints']: ep[e]=p['pair_idx']
XA={0,3,5}; YA={1,2,4}; XB={6,8,11}; YB={7,9,10}
A=set(range(6)); B=set(range(6,12))
O6={tuple(sorted(x)) for x in [(0,1),(2,5),(3,4),(6,9),(7,8),(10,11)]}
Ecross=set()
for X,Y in [(XA,YA),(XB,YB)]:
    for a in X:
        for b in Y: Ecross.add(tuple(sorted((a,b))))
Eother=Ecross-O6
M=set()
for S in [XA,YA,XB,YB]:
    for a,b in itertools.combinations(sorted(S),2): M.add(tuple(sorted((a,b))))
Mpairs=sorted(M)
print('Mpairs',Mpairs)
def target_pairs(own): return sorted(B if own<6 else A)

def build(P, include_Z=True, extra=None):
    P=set(P)
    model=cp_model.CpModel()
    y={}; e={}; m={}; z={}
    for own in range(12):
        for eidx in [x for x in ep if ep[x]==own]:
            for r in target_pairs(own):
                y[(own,eidx,r)]=model.NewBoolVar(f'y_{own}_{eidx}_{r}')
            model.Add(sum(y[(own,eidx,r)] for r in target_pairs(own))==(0 if own in P else 1))
    for q,r in sorted(Ecross):
        e[(q,r)]=model.NewIntVar(0,6,f'e_{q}_{r}')
    for a in Mpairs:
        for b in Mpairs:
            if a[0]<6 and b[0]>=6:
                m[(a,b)]=model.NewBoolVar(f'm_{a}_{b}')
    # Z lines: for aggregate only Z integer
    Z=model.NewIntVar(0,72,'Z')
    # N_q and S_q
    eqs=[]
    for q in range(12):
        S=sum(y[(own,eidx,q)] for own in range(12) if (own<6)!=(q<6) for eidx in ep if ep[eidx]==own)
        # E partners
        Ep=[tuple(sorted((q,r))) for r in (YA if q in XA else XA if q in YA else YB if q in XB else XB) ]
        # above only if in A/B; fix
        if q in A:
            others=(YA if q in XA else XA)
        else:
            others=(YB if q in XB else XB)
        N=sum(e[tuple(sorted((q,r)))] for r in others)
        # M partners: same colour in same block
        if q in A:
            Mp=[tuple(sorted((q,r))) for r in (XA if q in XA else YA) if r!=q]
        else:
            Mp=[tuple(sorted((q,r))) for r in (XB if q in XB else YB) if r!=q]
        for a in Mp:
            for b in Mpairs:
                if a[0]<6 and b[0]>=6: N+=m[(a,b)]
                elif b[0]<6 and a[0]>=6: N+=m[(b,a)]
        eq=model.Add(6*(1 if q in P else 0)+S+N==12)
        eqs.append((q,S,N))
    # global Z equation: Z = 72+k - sum e - sum m
    k=len(P)
    model.Add(Z + sum(e.values()) + sum(m.values()) == 72+k)
    # perhaps Z bounds <=72 etc
    return model,dict(y=y,e=e,m=m,Z=Z,eqs=eqs)

if __name__=='__main__':
    TARGETS={3:[0,2],5:[0,1,2],14:[0,1,6],15:[0,2,6],32:[0,2,6,7],0:[],1:[0],2:[0,1],4:[1,2],13:[0,6],16:[1,2,6],57:[0,1,7,8],999:[0,2,6,7,8]}
    for idx,P in TARGETS.items():
        model,info=build(P)
        solver=cp_model.CpSolver(); solver.parameters.max_time_in_seconds=10; solver.parameters.num_search_workers=8; solver.parameters.random_seed=1
        st=solver.Solve(model)
        print('idx',idx,'P',P,'aggregate status',solver.StatusName(st),'time',round(solver.WallTime(),3))
        if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
            ec={k:solver.Value(v) for k,v in info['e'].items() if solver.Value(v)>0}
            mc=[(k,solver.Value(v)) for k,v in info['m'].items()]
            yv={(k):solver.Value(v) for k,v in info['y'].items() if solver.Value(v)>0}
            print('  Z',solver.Value(info['Z']),'e',ec,'msum',sum(solver.Value(v) for v in info['m'].values()),'y',len(yv))
