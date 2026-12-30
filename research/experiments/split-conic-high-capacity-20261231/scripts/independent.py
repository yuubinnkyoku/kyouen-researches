"""Pure finite affine incidences, independent of producer's determinant and pencil."""
from itertools import product,combinations
from functools import lru_cache
from collections import Counter
import random,json

def projective(dim,p):
    # Normalize last nonzero coefficient to 1.
    for j in range(dim):
        for pre in product(range(p),repeat=j):
            yield pre+(1,)+(0,)*(dim-j-1)

def sections(points,p):
    out=set()
    for a,b,c in projective(3,p):
        buckets=[0]*p
        for j,(u,v) in enumerate(points):
            buckets[(a*u+b*v+c*u*v)%p] |= 1<<j
        out.update(m for m in buckets if m.bit_count()>=4)
    return sorted(out,key=int.bit_count,reverse=True)

def locus(f,p):
    a,b,c,d,e,h=f
    return [(u,v) for u in range(p) for v in range(p) if (a*u*u+b*u*v+c*v*v+d*u+e*v+h)%p==0]

def small():
    p=5
    plane=list(product(range(p),repeat=2))
    blocks=sections(plane,p)
    @lru_cache(None)
    def capacity(m):
        for b in blocks:
            viol=m&b
            if viol.bit_count()>=4:
                xs=[]
                for _ in range(4):
                    x=viol&-viol; xs.append(x); viol ^= x
                return max(capacity(m^x) for x in xs)
        return m.bit_count()
    hist=Counter()
    for f in projective(6,p):
        m=sum(1<<(u*p+v) for u,v in locus(f,p))
        hist[capacity(m)]+=1
    assert hist=={0:61,1:250,3:285,4:2120,5:1190}
    return {'histogram':dict(sorted(hist.items())), 'planes_with_at_least_4_points':len(blocks),'memo_subsets':capacity.cache_info().currsize}

def big():
    p=17; rng=random.Random(826217); groups={}
    infinity=[(1,t) for t in range(p)]+[(0,1)]
    while len(groups)<6 or any(len(g)<10 for g in groups.values()):
        f=tuple(rng.randrange(p) for _ in range(6)); a,b,c,d,e,h=f
        # Singular iff there is a projective common zero of all 3 homogeneous derivatives.
        if any((2*a*x+b*y+d*z)%p==(b*x+2*c*y+e*z)%p==(d*x+e*y+2*h*z)%p==0 for x,y,z in projective(3,p)):continue
        inf=[(x,y) for x,y in infinity if (a*x*x+b*x*y+c*y*y)%p==0]
        k=(len(inf),sum(x*y==0 for x,y in inf))
        # 6 actual types: oval, ordinary/isotropic tangent, hyperbola with 0/1/2 isotropic directions.
        g=groups.setdefault(k,set())
        if len(g)<10:
            scale=pow(next(q for q in reversed(f) if q),-1,p)
            g.add(tuple(x*scale%p for x in f))
    ret={}
    for k,fs in sorted(groups.items()):
        counts=Counter();gap_candidates=0
        for f in sorted(fs):
            pts=locus(f,p); n=len(pts); full=(1<<n)-1; blocks=sections(pts,p)
            assert n==p+1-k[0]
            def valid(size):
                nonlocal gap_candidates
                nums=0
                for omit in combinations(range(n),n-size):
                    subset=full ^ sum(1<<j for j in omit)
                    if size==13:gap_candidates+=1
                    if all((subset&block).bit_count()<4 for block in blocks):nums+=1
                return nums
            for sz in range(16,n+1):counts[sz]+=valid(sz)
            if k[1]==0: assert valid(13)==0 # no set above claimed uniform ceiling 12
        pos={i:v for i,v in sorted(counts.items()) if v}
        assert pos==({16:170,17:10} if k==(1,1) else {16:10} if k==(2,1) else {})
        ret[str(k)]={'conics':len(fs),'certified_sizes_16_up':pos,'size13_gap_candidates':gap_candidates}
    return ret

if __name__=='__main__':
    print(json.dumps({'p5':small(),'p17':big()},indent=2))
