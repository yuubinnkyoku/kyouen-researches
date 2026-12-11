import json, os, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); EXP=os.path.dirname(HERE)
sys.path.insert(0, os.path.join(EXP,"w3q-type-obstruction-20261211"))
import obstruct as O
import connecting as C
src=json.load(open(os.path.join(EXP,"w3q-cone-repair-20261211","output","repair.json")))
g={"coker_tests":0,"coker_ok":0,"rank_tests":0,"rank_ok":0}
fails=[]
for name in O.M91.BOARDS:
    group=O.M91.C82.board_group(name); elements,n=group["elements"],group["n"]
    levels,point_levels=O.M91.M65.board_complexes(name)
    order=len(elements)
    roster=[("G",O.M91.C82.generators_for(elements,n),order)]
    for p in O.M91.PRIMES:
        if order%p: continue
        f=O.M91.T.sylow_subgroup(elements,n,p)
        roster.append(("Sylow%d"%p, O.M91.T.generators_for(f["elements"],n), f["order"]))
    for side,lv in (("delta",levels),("M",point_levels)):
        for label,gens,sub in roster:
            pub={r["subgroup"]:r for r in src["boards"][name]["sides"][side]["rows"]}.get(label)
            if not pub or "degrees" not in pub: continue
            t=time.time(); rec=O.M91.B.blocks(lv,gens); build=time.time()-t
            t=time.time(); rep=C.analyse(rec); run=time.time()-t
            stored={d["degree"]:d for d in pub["degrees"]}
            for row in rep["degrees"]:
                k=row["degree"]; d=stored.get(k)
                if d is None: continue
                if d.get("actual_torsion") is not None:
                    g["coker_tests"]+=1
                    if C.two_part(d["actual_torsion"])>=row["coker_dim"]: g["coker_ok"]+=1
                    else: fails.append((name,side,label,k,"coker",row["coker_dim"],C.two_part(d["actual_torsion"])))
                if d.get("delta_rank") is not None:
                    g["rank_tests"]+=1
                    if d["delta_rank"]==row["rank_delta"]: g["rank_ok"]+=1
                    else: fails.append((name,side,label,k,"rank",row["rank_delta"],d["delta_rank"]))
            print("%-8s %-5s %-7s viol=%d cone2=%d b=%.1f a=%.1f"%(
                name,side,label,rep["containment_violations"],rep["cone_square"],build,run),flush=True)
print(json.dumps(g))
for f in fails[:15]: print("  FAIL",f)
