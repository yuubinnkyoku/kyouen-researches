#!/usr/bin/env python3
"""Pure CNF (CaDiCaL) encoding: signed kernel support<=S.
P_l,N_l booleans; P0=1,N0=0; P_l+N_l<=1; at each point count(P through p)=count(N through p)
via iterative totalizers with explicit reverse threshold clauses (so thresholds are exact);
both counts <=4; global support sum(P+N)<=S via totalizer."""
import sys,json,time,threading,itertools
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import common
from pysat.card import ITotalizer
from pysat.solvers import Solver
S=int(sys.argv[1]); secs=float(sys.argv[2]); tag=sys.argv[3]
pts,lines,through,_=common.get_geom()
clauses=[]
def add(cs): clauses.extend(cs)
top=800
P=lambda l: l+1
N=lambda l: 400+l+1
for l in range(400):
    add([[-P(l),-N(l)]])
add([[P(0)]]); add([[-N(0)]])
def reverse_thresholds(lits,rhs):
    # rhs[k] (k=0..3) must imply at least k+1 of lits true
    n=len(lits); cs=[]
    for k in range(4):
        r=k+1
        for comb in itertools.combinations(lits,n-r+1):
            cs.append([-rhs[k]]+list(comb))
    return cs
for p in range(400):
    lp=[P(l) for l in through[p]]
    ln=[N(l) for l in through[p]]
    tp=ITotalizer(lits=lp,ubound=8,top_id=top); top=max(top,tp.top_id)
    tn=ITotalizer(lits=ln,ubound=8,top_id=top); top=max(top,tn.top_id)
    add(tp.cnf.clauses); add(tn.cnf.clauses)
    add(reverse_thresholds(lp,tp.rhs)); add(reverse_thresholds(ln,tn.rhs))
    # thresholds >=i, i=1..4: rhs[i-1] equivalent; forbid >=5
    for i in range(1,5):
        add([[-tp.rhs[i-1],tn.rhs[i-1]],[-tn.rhs[i-1],tp.rhs[i-1]]])
    add([[-tp.rhs[4]]]); add([[-tn.rhs[4]]])
tg=ITotalizer(lits=[P(l) for l in range(400)]+[N(l) for l in range(400)],ubound=S,top_id=top); top=max(top,tg.top_id)
add(tg.cnf.clauses)
add([[-tg.rhs[S]]])  # sum <= S (rhs[S] = threshold >= S+1)
print("clauses",len(clauses),"top",top,"build done",flush=True)
t=time.time()
solver=Solver(name="cadical103",bootstrap_with=clauses)
timer=threading.Timer(secs,lambda: solver.interrupt()); timer.start()
try: res=solver.solve_limited(expect_interrupt=True)
finally: timer.cancel()
wall=time.time()-t
rec=dict(S=S,tag=tag,status="SAT" if res is True else ("UNSAT" if res is False else "UNKNOWN"),wall=round(wall,3),nclauses=len(clauses),top=top)
print(json.dumps(rec),flush=True)
if res is True:
    model=solver.get_model(); pos=[];neg=[]
    for l in range(400):
        vp=model[P(l)-1]>0; vn=model[N(l)-1]>0
        if vp: pos.append(l)
        if vn: neg.append(l)
    loads=[sum(1 for l in pos if p in lines[l]) for p in range(400)]
    negloads=[sum(1 for l in neg if p in lines[l]) for p in range(400)]
    from collections import Counter
    rec.update(pos=pos,neg=neg,support=len(pos)+len(neg),possize=len(pos),negsize=len(neg),load_hist=dict(sorted(Counter(loads).items())),partial=all(x<=1 for x in loads),equal_loads=loads==negloads)
    print("SOLUTION support",rec["support"],"pos",len(pos),"neg",len(neg),"load_hist",rec["load_hist"],"partial",rec["partial"],"equal",rec["equal_loads"],flush=True)
    if rec["partial"] and len(pos)<24:
        (HERE/f"FOUND_sat_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
(HERE/f"sat_signed_S{S}_{tag}.json").write_text(json.dumps(rec,indent=1)+"\n")
