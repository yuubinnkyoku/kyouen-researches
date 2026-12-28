#!/usr/bin/env python3
"""K0143: independent exact checks of coordinatewise sign-folding obstruction."""
import itertools
import json
from collections import Counter, defaultdict
from math import isqrt
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2,isqrt(n)+1))


def fold(x,p):
    x %= p
    return min(x,p-x)


def expected_columns(p,beta,alpha=1):
    A = -2*beta*pow(alpha,-1,p)%p
    Q = {t*t%p for t in range(1,p)}
    if A==0:
        return (p-1)//4
    z = p-1-4*(A in Q)-4*(A*pow(2,-1,p)%p in Q)
    assert z%8==0
    return z//8


def det(q):
    """Translated 3x3 lifted integer determinant, with no modular arithmetic."""
    x,y = q[0]
    (a,b),(c,d),(e,f) = [(u-x,v-y) for u,v in q[1:]]
    return (a*a+b*b)*(c*f-d*e)-(c*c+d*d)*(a*f-b*e)+(e*e+f*f)*(a*d-b*c)


def forbidden(S):
    for axis in (0,1):
        cols=defaultdict(list)
        for q in S:
            cols[q[axis]].append(q)
        for col in cols.values():
            if len(col)>=4:
                return 'parallel-line',tuple(col[:4])
    for q in itertools.combinations(sorted(S),4):
        if det(q)==0:
            return 'integer-lifted-det',q
    return None


def verify_counts():
    stats={}
    checked=0
    for p in range(5,502,4):
        if not prime(p):
            continue
        # Exhaust all constant terms; multiplying X by any nonzero alpha merely
        # permutes the nonzero sign-pair classes, and shifting t is a bijection.
        hist=Counter()
        for beta in range(p):
            fibers=Counter(fold(t*t+beta,p) for t in range(p))
            oracle=sum(v==4 for v in fibers.values())
            assert oracle==expected_columns(p,beta),(p,beta,oracle)
            hist[oracle]+=1
            checked+=1
        stats[str(p)]=dict(sorted(hist.items()))
    return {'quadratic_constant_cases':checked,'histogram_by_prime':stats}


def verify_all_translations(p,full_safety=True):
    a=next(a for a in range(p) if a*a%p==p-1)
    h=pow(2,-1,p)
    hist=Counter(); safe_examples=[]; collisions_max=0; lb4=100000
    for c,d in itertools.product(range(p),repeat=2):
        pts=[(fold(t*t+t+c,p),fold(a*(t*t-t)+d,p)) for t in range(p)]
        S=set(pts)
        fibers=Counter(pts)
        coll=sum(v*(v-1)//2 for v in fibers.values())
        assert coll<=3,(p,c,d,coll)
        collisions_max=max(collisions_max,coll)
        rawx=Counter(x for x,y in pts)
        xs=Counter(x for x,y in S)
        C=expected_columns(p,(c-h*h)%p)
        assert C==sum(v==4 for v in rawx.values())
        assert sum(min(3,v) for v in xs.values())<=p-C
        n4=sum(v==4 for v in xs.values())
        lb4=min(lb4,n4)
        if full_safety:
            bad=forbidden(S)
            if bad is None:
                hist['safe']+=1
                if len(safe_examples)<2:
                    safe_examples.append(dict(c=c,d=d,points=sorted(S)))
            else:
                hist[bad[0]]+=1
        else:
            assert n4>=1
            hist['parallel-line']+=1
    return dict(p=p,a=a,translations=p*p,classification=dict(hist),max_collision_pairs=collisions_max,min_distinct_four_point_columns=lb4,safe_examples=safe_examples)


def main():
    data=verify_counts()
    data['translations']=[verify_all_translations(p,p<=29) for p in [5,13,17,29,37,41,53,61,73,89,97,101]]
    data['translation_cases']=sum(row['translations'] for row in data['translations'])
    for row in data['translations']:
        print({k:v for k,v in row.items() if k!='safe_examples'})
    print('Exact quadratic fiber cases:',data['quadratic_constant_cases'])
    print('Folded translation cases:',data['translation_cases'])
    (Path(__file__).resolve().parent.parent / 'output' / 'fold_verify.json').write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')

if __name__=='__main__':
    main()
