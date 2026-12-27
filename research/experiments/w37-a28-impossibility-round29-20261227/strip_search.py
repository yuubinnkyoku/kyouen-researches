#!/usr/bin/env python3
"""After line-structure theorem: all four classes A_s are parallel affine lines in direction d0.
Quotient F49/F7 d0 = F7 via pi(u)=Tr(c u), c annihilating d0. Then rows reduce to
{ y_s + s z : s in B } = Y (set of 4 distinct) for every z in Z=pi(mu8).
Enumerate directions/centers."""
import itertools
P=7
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+3*b*d)%P,(a*d+b*c)%P)
F=[(a,b) for a in range(P) for b in range(P)]
FN=[x for x in F if x!=(0,0)]
def pw(x,e):
    r=(1,0)
    for _ in range(e): r=mul(r,x)
    return r
MU8=[x for x in FN if pw(x,8)==(1,0)]
def tr(x): return (2*x[0])%P
def add(x,y): return ((x[0]+y[0])%P,(x[1]+y[1])%P)
def scale(k,x): return ((k*x[0])%P,(k*x[1])%P)
D_reps=[(1,1),(1,2),(1,5),(1,6)]
for c in D_reps:
    Z=sorted(set(tr(mul(c,u)) for u in MU8))
    print("c",c,"Z=pi(mu8)",Z,"size",len(Z))

solutions=[]
for c in D_reps:
    Z=sorted(set(tr(mul(c,u)) for u in MU8))
    for B in itertools.combinations(range(1,7),4):
        # B tuple of s values
        # enumerate y tuple in F7^4 with Y_s(u) distinct for all z in Z
        for y in itertools.product(range(P), repeat=4):
            Y0=None
            ok=True
            for z in Z:
                vals=[(y[i]+B[i]*z)%P for i in range(4)]
                if len(set(vals))<4:
                    ok=False; break
                if Y0 is None:
                    Y0=frozenset(vals)
                elif frozenset(vals)!=Y0:
                    ok=False; break
            if ok:
                solutions.append((c,B,y,sorted(Y0)))
print("total strip solutions (c,B,y):",len(solutions))
for s in solutions[:100]:
    print(s)
# Dedup up to scaling c? Each actual direction d0 corresponds to c unique projective, reps chosen. fine.
