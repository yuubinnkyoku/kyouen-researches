import sys, json; sys.path.insert(0,'.')
from w63_recompute import *
rows=[]
for p in (2531,2647,3251):
    h=h_of(p); base=base_clauses(p,load_edges(EDGES[p]))
    for k in range(41,45):
        d=h-k; full=set(cnf_for_d(base,d))
        r=solve(full,want_proof=True,budget=50_000_000)
        rec={"p":p,"k":k,"clauses":len(full),"status":r["status"]}
        if r["status"]=="UNSAT":
            rec["drat"]=drat_verify(full,r["proof"])
        rows.append(rec); print(json.dumps(rec),flush=True)
with open('output/full_drat.json','w') as f:
    json.dump(rows,f,indent=1)
