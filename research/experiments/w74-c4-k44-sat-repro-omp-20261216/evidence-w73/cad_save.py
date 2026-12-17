import sys, json, time
from pathlib import Path
from pysat.solvers import Cadical195
k=int(sys.argv[1]); d=int(sys.argv[2]); cnf=Path(sys.argv[3]); out=Path(sys.argv[4])
clauses=[]
with cnf.open() as f:
    for line in f:
        if line.startswith(('p','c')): continue
        lits=[int(x) for x in line.split()]
        if lits:
            assert lits[-1]==0
            clauses.append(lits[:-1])
t0=time.time(); s=Cadical195(bootstrap_with=clauses); s.conf_budget(1000000)
res=s.solve_limited(); secs=round(time.time()-t0,3); conf=s.accum_stats().get('conflicts')
status={True:'SAT',False:'SOLVER_UNSAT',None:'UNKNOWN'}[res]
print(json.dumps({'k':k,'d':d,'solver':'cadical195','status':status,'conflicts':conf,'seconds':secs}),flush=True)
if res:
    model=s.get_model(); pos={x for x in model if x>0}
    p=2207; h=1103
    chosen={0}
    for i in range(1,h+1):
        if 4*i-4+1 in pos: chosen.update({i,p-i})
        elif 4*i-4+3 in pos: chosen.add(i)
        elif 4*i-4+4 in pos: chosen.add(p-i)
    pts=sorted(chosen)
    print('size',len(pts),'contains_0',0 in pts,flush=True)
    # check clauses only on defined vars via simple full model? check model satisfies all clauses directly
    bad=sum(1 for c in clauses if not any((l>0)==(abs(l) in pos) for l in c))
    print('clauses_unsatisfied',bad,flush=True)
    # edges
    edges=[tuple(map(int,line.split())) for line in Path('/home/hatch/workspace/kyouen-omp/full/research/experiments/w64-c4-encoding-independence-omp-20261213/edges_2207.txt').read_text().splitlines()]
    cs=set(pts); hits=sum(1 for q in edges if set(q)<=cs)
    both=[i for i in range(1,h+1) if i in cs and p-i in cs]
    neither=[i for i in range(1,h+1) if i not in cs and p-i not in cs]
    print('forbidden_quadruples',hits,'both',both,'neither',neither,flush=True)
    rec={'k':k,'d':d,'solver':'cadical195','status':status,'conflicts':conf,'seconds':secs,
         'witness_size':len(pts),'contains_0':0 in pts,'complete_pairs':both,'empty_pairs':neither,
         'forbidden_quadruples':hits,'clauses_unsatisfied':bad,'points':pts}
    out.write_text(json.dumps(rec,indent=1)+'\n',encoding='utf-8')
s.delete()
