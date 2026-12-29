"""Standalone exact certificate checker; no NumPy/SciPy/LP/SAT."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil,floor
from pathlib import Path
import json,sys

def bits(m):
    while m:
        b=m&-m;m-=b;yield b

def check_rows(N,E,rows):
    full=(1<<N)-1
    for sign,m,b,kind,v in rows:
        assert m and m&full==m and sign in (-1,1)
        if kind=="box":assert m.bit_count()==1 and b==(1 if sign==1 else 0)
        elif kind=="safety":assert sign==1 and m in E and b==m.bit_count()-1
        elif kind=="capacity":
            assert sign==1 and 0<=b<m.bit_count()
            assert all(any(e&sum(q)==e for e in E) for q in combinations(bits(m),b+1))
        elif kind=="mandatory":
            assert sign==-1 and b==-1 and m>>v&1
            assert all(e&(m&~(1<<v)) for e in E if e>>v&1)
        elif kind=="mandatory_clique":
            assert sign==-1 and b==1-m.bit_count()
            pair_rows={u for s,u,d,k,w in rows if s==-1 and d==-1 and k=="mandatory" and u.bit_count()==2}
            assert all(sum(q) in pair_rows for q in combinations(bits(m),2))
        else:raise AssertionError(kind)
def check_certificate(N,E,rows,C):
    check_rows(N,E,rows)
    if N==0:assert C["lower"]==C["upper"]==C["parity"]==0;return
    def check_dual(z,target):
        v=[(j,F(w)) for j,w in z];assert all(w>=0 for j,w in v)
        assert all(sum(w*rows[j][0]*int(rows[j][1]>>i&1) for j,w in v)==target[i] for i in range(N))
        return sum(w*rows[j][2] for j,w in v)
    if C["dual_lower"] is not None:assert C["lower"]==ceil(-check_dual(C["dual_lower"],[-1]*N))
    else:assert C["lower"]==0
    if C["dual_upper"] is not None:assert C["upper"]==floor(check_dual(C["dual_upper"],[1]*N))
    else:assert C["upper"]==N
    T=C["tight"]
    if T:
        target=[-sum(rows[j][0]*int(rows[j][1]>>i&1) for j in T) for i in range(N)]
        assert check_dual(C["dual_tight"],target)==-sum(rows[j][2] for j in T)
    if C["parity"] is not None:
        m=v=0
        for j in C["parity_combination"]:
            assert j in T;m^=rows[j][1];v^=rows[j][2]%2
        assert m==(1<<N)-1 and v==C["parity"]

def main(path):
    if not __debug__:raise RuntimeError("assertions required; do not use -O")
    d=json.load(open(path));N=d["N"];E=d["edges"]
    assert all(type(e)==int and 0<e<(1<<N) for e in E)
    if "occupied" in d:
        # Reconstruct geometry independently of the LP solver and row generator.
        from reference import geometry
        full=(1<<121)-1;S=sum(1<<i for i in d["occupied"])
        G=geometry(11);assert len(G)==95670
        assert all(e&S!=e for e in G)
        blocked=0
        for e in G:
            if (e&S).bit_count()==3:blocked|=e&~S
        avail=full&~(S|blocked)
        ids=[i for i in range(121) if avail>>i&1]
        assert ids==d["remaining_ids"] and len(ids)==N
        R=[]
        for e in G:
            t=e&~S
            if t&avail==t:R.append(sum(1<<j for j,i in enumerate(ids) if t>>i&1))
        minimal=[]
        for e in sorted(set(R),key=lambda x:(x.bit_count(),x)):
            if not any(f&e==f for f in minimal):minimal.append(e)
        assert minimal==E
    check_certificate(N,E,d["rows"],d["certificate"])
    C=d["certificate"]
    print(json.dumps(dict(status="PASS",N=N,geometry_reconstructed="occupied" in d,
          lower=C["lower"],upper=C["upper"],parity=C["parity"],tight_rows=len(C["tight"])),indent=2))
if __name__=="__main__":main(sys.argv[1])
