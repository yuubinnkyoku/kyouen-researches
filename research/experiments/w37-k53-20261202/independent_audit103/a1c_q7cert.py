import sys, json, os
sys.path.insert(0,".")
from w3q import W3Q
import glob
W=W3Q(7)
cands=["../independent_k3_push/seed100_2ovoid.json","../independent_k3_push/wit_2ovoid_found.json",
       "../independent_segre/w35_m2_q3.json"]
def getpts(d):
    for k in ("points","S","set","witness"):
        if isinstance(d.get(k),list): return d[k]
    for k,v in d.items():
        if isinstance(v,list) and len(v)>50 and all(isinstance(x,int) for x in v): return v
    return None
res={}
for rel in cands:
    p=os.path.join(os.path.dirname(os.path.abspath("a1_polar.py")),rel) if False else rel
    if not os.path.exists(p): print("missing",rel); continue
    d=json.load(open(p)); S=getpts(d)
    if S is None: print("nopts",rel); continue
    ok=W.is_movoid(S,2)
    print(rel,"size",len(S),"is 2-ovoid:",ok)
    if not ok: continue
    Ss=set(S)
    viol=0; fixed=0
    for L in W.noniso_lines:
        Lp=W.polar_line(L)
        if Lp==L: fixed+=1
        if len(Ss&set(L))+len(Ss&set(Lp))!=4: viol+=1
    hist=W.hist(W.noniso_vec(Ss))
    res[rel]=dict(size=len(S),viol=viol,fixed_noniso=fixed,hist=hist,
                  sum_nj=sum(hist.values()),sum_j=sum(j*c for j,c in hist.items()),
                  pred_sum_j=2*49*50,sum_Cj2=sum(j*(j-1)//2*c for j,c in hist.items()),
                  pred_Cj2=2*7*50*(2*6+1)//2)
    print(rel,json.dumps(res[rel]))
json.dump(res,open("a1_polar_q7_from_cert.json","w"),indent=1)
