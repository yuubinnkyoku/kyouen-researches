"""Independent exact mex checks for k=z+n-5, n=3,z=0 (R=sum(X)-2).

No dependencies on repository solver. The mathematical proof is in report.md;
all checks here are finite, and not claimed as proof of unbounded ranges.
"""
from functools import cache
from itertools import combinations_with_replacement, product
from collections import defaultdict

def mex(vals):
    vals=set(vals)
    v=0
    while v in vals: v+=1
    return v

@cache
def H(R, X, z):
    if R<=0:return 0
    values=[]
    for i,t in enumerate(X):
        if i and X[i-1]==t: continue
        Y=X[:i]+X[i+1:]
        values.append(H(R-1, tuple(sorted(Y+(t-1,))), z) if t>1 else H(R-1,Y,z+1))
    if z: values.append(1 ^ H(R-1,X,z-1))
    return mex(values)

@cache
def H_ordered(R, X, z):
    # Independent state representation, ordered labeled tuple, no orbit reduction.
    if not R: return 0
    flags=0
    for i in range(len(X)):
        t=X[i]
        if t:
            child=list(X)
            child[i]-=1
            v=H_ordered(R-1,tuple(child),z+(t==1))
            flags |= 1<<v
    if z: flags |= 1<<(H_ordered(R-1,X,z-1)^1)
    v=0
    while flags & (1<<v): v+=1
    return v

def candidate(a,b,c):
    assert a>=b>=c>=1
    d=a-b
    e=d-c
    if c>=2:
        if (a,b,c)==(2,2,2):return 0
        if e<=-2:return 1-e%2
        if e==-1:return 2
        return e%2
    if d==0:return 1 if b==1 else 2 if b==2 else 0
    if d==1:return int(b>1)
    if d==2:return 2
    return (d-1)%2

def B_claim(a,b):
    """H(a+b-2;(a,b);1) is a slice of K0832 z=1 formula."""
    d=a-b
    if d==0:return int(b>=2)
    if d==1:return 2 if b==1 else 0
    if d==2:return 1
    if d==3:return 2
    return d%2

def verify():
    # Check proof's inductive mex identity using the displayed candidate, not H.
    ids=0
    for c,b,a in combinations_with_replacement(range(1,61),3):
        X=(c,b,a)
        V=[]
        for i,t in enumerate(X):
            Y=X[:i]+X[i+1:]
            if t==1:V.append(B_claim(max(Y),min(Y)))
            else:V.append(candidate(*sorted(Y+(t-1,),reverse=True)))
        assert mex(V)==candidate(a,b,c),(a,b,c,V)
        ids+=1
    print("candidate_inductive_mex",ids,"PASS")
    canon_count=0
    for c,b,a in combinations_with_replacement(range(1,81),3):
        g=H(a+b+c-2,(c,b,a),0)
        assert g==candidate(a,b,c),(a,b,c,g)
        canon_count+=1
    print("canonical_exact_recurrence",canon_count,"PASS")
    H.cache_clear()
    lab_count=0
    for a,b,c in product(range(1,25),repeat=3):
        assert H_ordered(a+b+c-2,(a,b,c),0)==candidate(*sorted((a,b,c),reverse=True))
        lab_count+=1
    print("labeled_exact_recurrence",lab_count,"PASS")
    H_ordered.cache_clear()
    b_count=0
    for b,a in combinations_with_replacement(range(1,81),2):
        assert H(a+b-2,(b,a),1)==B_claim(a,b)
        b_count+=1
    print("K0832_z1_child_boundary",b_count,"PASS")
    for a in range(3,81):
        assert H(2*a-1,(1,a,a),0)==0
        assert H(2*a-1,(2,a-1,a),0)==2
    for a in range(4,81):
        assert H(2*a-2,(1,a-1,a),0)==1
        assert H(2*a-2,(2,a-2,a),0)==0
    print("collision_families",78+77,"PASS")
    # Minimal same n,S,max,z collision within n=3, z=0.
    first={}
    for S in range(3,8):
        for a in range(1,S-1):
            for b in range(1,a+1):
                c=S-a-b
                if not 1<=c<=b:continue
                g=candidate(a,b,c)
                ck=(S,a)
                if ck in first and first[ck][0]!=g:
                    print("first_collision",ck,first[ck],(g,(a,b,c)))
                    assert S==7 and a==3
                    return
                first[ck]=(g,(a,b,c))
    raise AssertionError("collision missing")

if __name__=='__main__':verify()
