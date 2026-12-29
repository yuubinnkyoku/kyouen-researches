from itertools import combinations, permutations
from math import isqrt
from collections import Counter
import json

Z=(0,0); ONE=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def neg(a):return (-a[0],-a[1])
def sub(a,b):return add(a,neg(b))
def mul(a,b):return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def norm(a):return a[0]*a[0]-2*a[1]*a[1]
def qval(a,t,p):return (a[0]+t*a[1])%p
def sq(a):return mul(a,a)
def dist(p,q):return add(sq(sub(p[0],q[0])),sq(sub(p[1],q[1])))
perms=[(P,(-1)**sum(P[i]>P[j] for i in range(4) for j in range(i+1,4)))
       for P in permutations(range(4))]
def det(points):
    rows=[[add(sq(x),sq(y)),x,y,ONE] for x,y in points]
    d=Z
    for P,sign in perms:
        z=ONE
        for i,j in enumerate(P):z=mul(z,rows[i][j])
        d=add(d,z if sign==1 else neg(z))
    return d
def det_mod(points,p):
    # Independent modular row elimination, rather than permutation sum.
    mat=[[(x*x+y*y)%p,x%p,y%p,1] for x,y in points]
    for j in range(4):
        r=next((i for i in range(j,4) if mat[i][j]%p),None)
        if r is None:return False
        mat[j],mat[r]=mat[r],mat[j]
        for i in range(j+1,4):
            c=mat[i][j]*pow(mat[j][j],-1,p)%p
            mat[i]=[(a-c*b)%p for a,b in zip(mat[i],mat[j])]
    return True
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def ints(P):return [((x,0),(y,0)) for x,y in P]
boards={
    'integer_grid':(ints([(x,y) for x in range(3) for y in range(3)]),False),
    'integer_mixed':(ints([(0,0),(4,0),(4,4),(0,4),(2,0),(2,3),(7,1)]),False),
    'quadratic_mixed':([((0,1),Z),((0,-1),Z),(Z,(0,1)),(Z,(0,-1))]+ints([(1,1),(3,2),(1,0),(0,3)]),True)
}
out={}
for name,(P,quad) in boards.items():
    n=len(P); pairs=list(combinations(range(n),2)); quads=list(combinations(range(n),4))
    ds={ij:dist(*(P[i] for i in ij)) for ij in pairs}
    dd={I:det([P[i] for i in I]) for I in quads}
    assert all(a!=Z and norm(a)!=0 for a in ds.values())
    assert all((a==Z)==(norm(a)==0) for a in dd.values())
    F={I for I,a in dd.items() if a==Z}
    nums=[norm(a) if quad else a[0] for a in ds.values()]+[norm(a) if quad else a[0] for a in dd.values() if a!=Z]
    counts=Counter(); bad_primes=set(); good_primes=set()
    for p in range(3,258,2):
        if not prime(p): continue
        roots=[t for t in range(p) if (t*t-2)%p==0] if quad else [0]
        if not roots:counts['no_root_primes']+=1
        guaranteed=all(a%p for a in nums)
        if roots:
            (good_primes if guaranteed else bad_primes).add(p)
        for t in roots:
            image=[(qval(x,t,p),qval(y,t,p)) for x,y in P]
            ok_pair=all(((image[i][0]-image[j][0])**2+(image[i][1]-image[j][1])**2)%p for i,j in pairs)
            G={I for I in quads if not det_mod([image[i] for i in I],p)}
            ok=bool(ok_pair and F==G)
            if guaranteed:assert ok,(name,p,t)
            counts['guaranteed_specializations' if guaranteed else 'nonguaranteed_specializations']+=1
            counts['valid_specializations' if ok else 'invalid_specializations']+=1
            if not guaranteed and ok:counts['valid_nonguaranteed']+=1
    out[name]={'points':n,'pair_count':len(pairs),'quadruple_count':len(quads),
               'forbidden_count':len(F),'guaranteed_primes':len(good_primes),
               'exceptional_primes_with_root':sorted(bad_primes),**counts}
# Schur witness: for several finite prime lists P, g(x)=1-2x^2
# is coprime to all P and has a fresh prime factor with a root of T^2-2.
from math import prod
witnesses=[]
for P in [(2,),(2,3,5),(3,5,7),(2,7,17),(2,3,5,7)]:
    x=prod(P); z=abs(1-2*x*x)
    assert z>1 and all(z%p for p in P)
    q=next((d for d in range(2,isqrt(z)+1) if z%d==0),z)
    assert prime(q) and q not in P and ((-2*x)**2-2)%q==0
    witnesses.append({'excluded':list(P),'new_prime':q,'root':(-2*x)%q})
print(json.dumps({'boards':out,'Schur_examples':witnesses,'prime_limit':257,'status':'PASS'},indent=2))
