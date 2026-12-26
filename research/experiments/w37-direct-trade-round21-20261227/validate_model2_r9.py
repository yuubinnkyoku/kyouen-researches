import sys,json,time
sys.path.insert(0,"scratch/trade-round9")
from pattern_trade import get_geom,verify
from ortools.sat.python import cp_model
import k2_trade
pts,lines,through=get_geom()
h=json.load(open("research/experiments/w37-trades25-20261226/output/a24_normalized_hint.json")); A=set(h["A"]); R=set(h["R"])
def run(a,n,partial):
    # build model manually mirroring k2_trade with all hints for aux vars
    m,P,N=k2_trade.build(a,n,lines,through,partial=partial)
    # recover k from equality: k_q = inc_A(q)
    k=[sum(1 for l in through[q] if l in A) for q in range(400)]
    for l in range(400):
        m.AddHint(P[l],1 if l in A else 0); m.AddHint(N[l],1 if l in R else 0)
    # hints for aux not accessible; rebuild would be needed. Instead check solution from solver with decision strategy? skip aux hints
    s=cp_model.CpSolver(); s.parameters.num_search_workers=8; s.parameters.max_time_in_seconds=8; s.parameters.log_search_progress=False
    st=s.Solve(m); print("a",a,"n2",n,"partial",partial,"status",s.StatusName(st),"wall",round(s.WallTime(),3))
run(24,0,True); run(24,16,False)
