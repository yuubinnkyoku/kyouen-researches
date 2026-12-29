from itertools import combinations,combinations_with_replacement,product
from math import prod
from collections import Counter
import json
def es(t):return [sum(prod(c) for c in combinations(t,k))%4 for k in range(1,5)]
residue_cases=0;compatible=0;diff=Counter();keys=set();multisets=0
for t in combinations_with_replacement(range(4),6):
    multisets+=1
    e1,e2,e3,e4=es(t)
    for b,c in product(range(4),repeat=2):
        residue_cases+=1
        if (e1+2*b)%4 or (e2-b*b-2*c)%4:continue
        compatible+=1
        V=(-e3-2*b*c)%4
        d=(e4-1-c*c-b*V)%4
        assert d
        diff[d]+=1
        keys.add(tuple(es(t)))
def det4(t,fn):
    x=t[0];y=fn(x);q=x*x+y*y
    (a,b,c),(d,e,f),(g,h,i)=[(u-x,fn(u)-y,u*u+fn(u)**2-q) for u in t[1:]]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
grid=tuple(range(-5,6)); Q=list(combinations(grid,4)); Z=list(combinations(grid,5))
boards=quads=fives=forbidden4=0;byparity=Counter()
for a,b,c in product(range(-4,5),range(-4,5),range(-15,16)):
    if not a:continue
    vals={x:a*x**3+b*x*x+c*x for x in grid};fn=vals.__getitem__
    F={t for t in Q if det4(t,fn)==0}
    for t in Z:assert not all(s in F for s in combinations(t,4))
    forbidden4+=len(F);byparity['odd_a' if a%2 else 'even_a']+=len(F);boards+=1;quads+=len(Q);fives+=len(Z)
t=(-4,0,2,3)
assert det4(t,lambda x:x**3-11*x)==0
assert all(x*x+(y:=x**3-11*x)**2+19*x+17*y==0 for x in t)
print(json.dumps(dict(mod4_root_multisets=multisets,mod4_cases=residue_cases,mod4_compatible_first_two=compatible,mod4_nonzero_diffs=diff,mod4_compatible_e_tuples=len(keys),boards=boards,quadruples=quads,five_subsets=fives,forbidden4=forbidden4,forbidden4_by_leading_parity=byparity,forbidden5=0,sharp_witness=list(t)),indent=2))
