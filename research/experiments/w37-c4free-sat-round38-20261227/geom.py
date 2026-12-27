#!/usr/bin/env python3
"""Clean-room W(3,7) line-side geometry for c4free-sat-round38.

Writes ONLY under scratch/c4free-sat-round38.  Points are canonical projective
vectors in PG(3,7); B(x,y)=x0*y2-x2*y0+x1*y3-x3*y1; lines are totally isotropic
2-spaces.  Line order sorted by sorted point-index tuple.
"""
import itertools, json, hashlib, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
Q = 7

def canon(v,q=Q):
    v = [int(c)%q for c in v]
    for c in v:
        if c:
            inv = pow(c,-1,q)
            return tuple((x*inv)%q for x in v)
    return None

def symp(x,y,q=Q):
    return (x[0]*y[2]-x[2]*y[0]+x[1]*y[3]-x[3]*y[1])%q

def build(q=Q):
    pts = sorted({canon(v,q) for v in itertools.product(range(q),repeat=4)}-{None})
    n=len(pts); assert n==400
    pidx={p:i for i,p in enumerate(pts)}
    for p in pts: assert symp(p,p,q)==0
    perp=[[j for j,y in enumerate(pts) if symp(pts[i],y,q)==0] for i in range(n)]
    assert all(len(p)==57 for p in perp)
    assert all((j in perp[i])==(i in perp[j]) for i in range(n) for j in range(n))
    line_sets=set()
    for i in range(n):
        xi=pts[i]
        for j in perp[i]:
            if j<=i: continue
            xj=pts[j]; L=set()
            for s in range(q):
                for t in range(q):
                    if s==0 and t==0: continue
                    L.add(pidx[canon([(s*a+t*b)%q for a,b in zip(xi,xj)],q)])
            for a in L:
                for b in L: assert symp(pts[a],pts[b],q)==0
            assert len(L)==8
            line_sets.add(frozenset(L))
    lines=sorted((tuple(sorted(L)) for L in line_sets),key=lambda t:list(t))
    assert len(lines)==400 and len(set(lines))==400
    through=[[] for _ in range(n)]
    for li,L in enumerate(lines):
        for p in L: through[p].append(li)
    assert all(len(t)==8 for t in through)
    for p in range(n):
        covered=set()
        for li in through[p]:
            others=set(lines[li])-{p}; assert not (covered&others); covered|=others
        assert covered==set(perp[p])-{p}
    for a in range(400):
        for b in range(a+1,400):
            assert len(set(lines[a])&set(lines[b]))<=1
    return dict(pts=pts,lines=lines,through=through,perp=perp)

def adjacency(through):
    adj=[0]*400
    for p in range(400):
        th=through[p]
        for l in th:
            adj[l] |= sum(1<<q for q in th if q!=l)
    return adj

def main():
    t0=time.time(); geo=build(); through=geo['through']; lines=geo['lines']
    adj=adjacency(through)
    A=np.zeros((400,7),dtype='<u8')
    for i in range(400):
        for w in range(7): A[i,w]=(adj[i]>>(64*w))&((1<<64)-1)
    A.tofile(HERE/'adj_400x7.u64')
    # independent checks
    for i in range(400):
        assert (adj[i]>>i)&1==0
        assert adj[i].bit_count()==56
        for j in range(400): assert ((adj[i]>>j)&1)==((adj[j]>>i)&1)
    # triangle census: every triangle must be a concurrent pencil (3 lines through one point)
    tris=0; nonconc=0
    for a in range(400):
        nb=[b for b in range(a+1,400) if (adj[a]>>b)&1]
        for ii,b in enumerate(nb):
            common=adj[a]&adj[b]
            for c in nb[ii+1:]:
                if (common>>c)&1:
                    tris+=1
                    if not (set(lines[a])&set(lines[b])&set(lines[c])): nonconc+=1
    assert tris==22400 and nonconc==0,(tris,nonconc)
    # compare adjacency bitwise with tracked round37 export if present
    tr=HERE.parents[1]/'research/experiments/w37-cycle-anchor-round37-20261227/adj_400x7.u64'
    tracked_equal=None
    if tr.exists():
        tracked_equal=bool(np.array_equal(np.fromfile(tr,dtype='<u8'),A.ravel()))
    # geometry hash
    h=hashlib.sha256(json.dumps({'lines':[list(L) for L in lines],'through':through}).encode()).hexdigest()
    ah=hashlib.sha256(A.tobytes()).hexdigest()
    out=dict(geometry_sha256=h,adj_sha256=ah,adj_shape=[400,7],degree=sorted({a.bit_count() for a in adj}),
             edges=sum(a.bit_count() for a in adj)//2,triangles=tris,triangles_nonconcurrent=nonconc,
             tracked_adj_bitwise_equal=tracked_equal,elapsed_s=round(time.time()-t0,3))
    (HERE/'geom_result.json').write_text(json.dumps(out,indent=2)+'\n')
    np.save(HERE/'lines400.npy',np.array(lines,dtype=np.int16))
    print(json.dumps(out,indent=2))

if __name__=='__main__': main()
