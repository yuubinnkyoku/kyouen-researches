#!/usr/bin/env python3
"""Independent verifier for a claimed complete k-cap in AG(2,q) (q prime).
Index convention: i = y*q + x  =>  (x,y) = (i%q, i//q).
Checks: size/distinct, cap (no line with >=3 points; exact mod-q line census
over all q(q+1) affine lines), closed formulas (secants C(k,2), tangents
k(q+2-k), external q(q+1)-...), completeness (every non-cap point attacked),
direction coverage."""
import json, sys
from math import comb
def verify(q,k,S):
    assert len(S)==k and len(set(S))==k, "size/distinct fail"
    P=[(i%q,i//q) for i in S]
    lines=[('v',x) for x in range(q)]+[('s',m,b) for m in range(q) for b in range(q)]
    assert len(lines)==q*(q+1)
    def on(l,p):
        return p[0]==l[1] if l[0]=='v' else (l[1]*p[0]+l[2])%q==p[1]
    cnt=[sum(1 for p in P if on(l,p)) for l in lines]
    assert max(cnt)<=2, "NOT A CAP"
    sec=sum(1 for c in cnt if c==2); tan=sum(1 for c in cnt if c==1); ext=sum(1 for c in cnt if c==0)
    assert sec==comb(k,2), f"sec {sec}"
    assert tan==k*(q+2-k), f"tan {tan}"
    assert ext==q*(q+1)-sec-tan, f"ext {ext}"
    att=set()
    for i in range(k):
        for j in range(i+1,k):
            x1,y1=P[i]; x2,y2=P[j]
            dx=(x2-x1)%q
            if dx==0:
                for y in range(q):
                    if (x1,y) not in (P[i],P[j]): att.add((x1,y))
            else:
                m=(y2-y1)*pow(dx,q-2,q)%q
                b=(y1-m*x1)%q
                for x in range(q):
                    p=(x,(m*x+b)%q)
                    if p not in (P[i],P[j]): att.add(p)
    allpts={(x,y) for x in range(q) for y in range(q)}
    unatt=allpts-att-set(P)
    assert not unatt, f"NOT COMPLETE: {len(unatt)} unattacked e.g. {sorted(unatt)[:3]}"
    dirs=set()
    for i in range(k):
        for j in range(i+1,k):
            x1,y1=P[i]; x2,y2=P[j]
            dx=(x2-x1)%q
            dirs.add('v' if dx==0 else (y2-y1)*pow(dx,q-2,q)%q)
    return dict(k=k,sec=sec,tan=tan,ext=ext,dirs_covered=len(dirs),all_dirs=(len(dirs)==q+1),complete=True,cap=True)
if __name__=="__main__":
    q=int(sys.argv[1]);k=int(sys.argv[2]);S=json.loads(sys.argv[3])
    print(json.dumps(verify(q,k,S)))
