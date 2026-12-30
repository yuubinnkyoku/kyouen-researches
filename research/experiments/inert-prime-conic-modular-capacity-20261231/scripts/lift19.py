"""Finite separation certificate: a 17-set in the 20 canonical integer representatives."""
from itertools import combinations, permutations
from math import prod
import json

P=sorted(((2*x+y)%19,x) for x in range(19) for y in range(19) if (x*x+y*y)%19==1)
drop={(10,4),(13,15),(9,15)}
perm=[((-1)**sum(per[i]>per[j] for i in range(4) for j in range(i+1,4)),per) for per in permutations(range(4))]
def determinant(q):
    M=[(1,x,y,x*x+y*y) for x,y in q]
    return sum(s*prod(M[i][col] for i,col in enumerate(pi)) for s,pi in perm)
E=[q for q in combinations(P,4) if determinant(q)==0]
M=next(es for es in combinations(E,3) if len(set().union(*map(set,es)))==12)
assert len(P)==20 and len(drop)==3 and drop<=set(P)
assert all(drop.intersection(q) for q in E)
covers=[s for s in combinations(P,3) if all(set(s).intersection(q) for q in E)]
assert len(covers)==1 and set(covers[0])==drop
print(json.dumps(dict(board=P, integer_edges=len(E), disjoint_forbidden=M, unique_minimum_deletion=sorted(drop), integer_capacity=17, modular_capacity=10),indent=2))
