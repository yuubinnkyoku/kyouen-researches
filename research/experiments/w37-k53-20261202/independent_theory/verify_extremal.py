"""S1/S2/S3 verification + the f=q extremal construction."""
from __future__ import annotations
import json, sys
from gq import Board

OUT = {}
def run(q):
    B = Board(q); inv = lambda a: pow(a, -1, q)
    x = B.idx[(1,0,0,0)]; y = B.idx[(0,0,1,0)]
    Px, Py = B.plane_pts(x), B.plane_pts(y)
    L = Px & Py; U, W = Px-L, Py-L; D = Px|Py
    Z = [p for p in range(B.np) if p not in D]; P = L-{x,y}
    def cu(p): v=B.pts[p]; return (v[0]*inv(v[3]))%q
    def cw(p): v=B.pts[p]; return (v[2]*inv(v[1]))%q
    Ut = {t:{p for p in U if cu(p)==t} for t in range(q)}
    Wt = {t:{p for p in W if cw(p)==t} for t in range(q)}
    assert set().union(*Ut.values())==U and set().union(*Wt.values())==W
    R = {"q":q,"n_Z":len(Z),"n_P":len(P),"U_sizes":sorted({len(Ut[t]) for t in range(q)})}
    pz, Rz, at = {}, {}, {}
    for z in Z:
        Rz[z] = frozenset(B.plane_pts(z) & Px)
        pz[z] = next(iter(Rz[z] & L)); at[z] = {t: next(iter(Rz[z]&Ut[t])) for t in range(q)}
    R["R_z_is_line"] = all(len(Rz[z])==q+1 for z in Z)
    R["R_z_meets_L_in_p(z)_only"] = all(len(Rz[z]&L)==1 and pz[z] in P for z in Z)
    byR = {}
    for z in Z: byR.setdefault(Rz[z],[]).append(z)
    R["S1_class_sizes"] = sorted({len(v) for v in byR.values()})
    R["S1_star_pairwise_noncollinear"] = all(B.B(B.pts[v[i]],B.pts[v[j]])!=0
        for v in byR.values() for i in range(len(v)) for j in range(i+1,len(v)))
    oneper = True
    for R_,zs in byR.items():
        p = next(iter(R_&L))
        for li in B.through[p]:
            M = set(B.lines[li])
            if M & L == {p} and len(M & set(zs)) != 1: oneper=False
    R["S1_one_point_per_line_through_p"] = oneper
    R["S1_fibres_size_q_squared"] = sorted({sum(1 for z in Z if pz[z]==p) for p in P})
    s2 = True
    for z in Z:
        for z2 in Z:
            if z2<=z: continue
            if (all(at[z][t]==at[z2][t] for t in range(q))) != (Rz[z]==Rz[z2]): s2=False
    R["S2_same_a_vector_iff_same_R"] = s2
    R["S2_naive_distinct_fibres_is_FALSE"] = any(Rz[z]==Rz[z2] and pz[z]==pz[z2]
        for z in Z for z2 in Z if z2>z)
    best=None; ok=True; tried=0
    for R_,zs in byR.items():
        p = next(iter(R_&L)); a = {t:next(iter(R_&Ut[t])) for t in range(q)}
        C = {y}|(P-{p})|(U-set(a.values()))|set(zs); tried+=1
        good = B.blocks(C); size=len(C); f=len(set(C)&set(Z))
        if (not good) or size != q*q+q-1 or f != q:
            ok=False; R.setdefault("S3_failures",[]).append({"p":p,"size":size,"f":f,"blocks":good})
        if best is None: best={"p":p,"R":sorted(R_),"size":size,"f":f,"blocks":good,
                               "set":sorted(C),"hist":B.hist(C)}
    R["S3_tried"]=tried; R["S3_all_ok"]=ok; R["S3_size_formula"]=q*q+q-1
    R["S3_example"]=best
    # lower-bound check: does any C with f=q and |C|<=q^2+q-2 block?  (ILP does this
    # exactly; here only the predicted counting obstruction is recorded)
    return R

qs=[3,5]+([7] if "--q7" in sys.argv else [])
for q in qs:
    print(f"=== q = {q} ===", flush=True)
    R = run(q); OUT[f"q{q}"]=R
    for k,v in R.items():
        if k=="S3_example":
            print(f"  {k}: size={v['size']} f={v['f']} blocks={v['blocks']} hist={v['hist']} p={v['p']}")
        else:
            print(f"  {k}: {json.dumps(v,default=str)[:300]}")
    print(flush=True)
json.dump(OUT, open("verify_extremal.json","w",encoding="utf-8"), indent=1)
print("wrote verify_extremal.json")
