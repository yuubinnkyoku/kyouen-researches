from fractions import Fraction as F
from itertools import combinations
import json
def sign(x):return (x>0)-(x<0)
def det4(t,fn):
    x=t[0];y=fn(x);q=x*x+y*y
    (a,b,c),(d,e,f),(g,h,i)=[(u-x,fn(u)-y,u*u+fn(u)**2-q) for u in t[1:]]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
groups=cases=0
for degree in range(2,9):
    for a in (-2,-1,1,2):
        fn=lambda t:a*t**degree
        K=lambda x:sign(a*(degree-2-a*a*degree*degree*(2*degree-1)*x**(2*degree-2)))
        for grid in ([F(i,100) for i in range(1,11)],[F(i) for i in range(1,11)]):
            signs={K(t) for t in grid};assert len(signs)==1 and 0 not in signs
            for t in combinations(grid,4):
                assert sign(det4(t,fn))==-next(iter(signs))
                cases+=1
            groups+=1
hyper=0
for grid in ([F(i,10) for i in range(1,10)],[F(i) for i in range(2,11)]):
    signs={sign(1-x**4) for x in grid};assert len(signs)==1 and 0 not in signs
    for t in combinations(grid,4):
        assert sign(det4(t,lambda x:1/x))==-next(iter(signs))
        hyper+=1
assert det4((F(1,4),F(1,2),F(2),F(4)),lambda x:1/x)==0
small=tuple(F(i,10) for i in range(1,5));large=tuple(F(i) for i in range(1,5))
assert det4(small,lambda x:x**3)<0<det4(large,lambda x:x**3)
print(json.dumps(dict(monomial_groups=groups,monomial_quadruples=cases,hyperbola_quadruples=hyper,hyperbola_circle_witness=['1/4','1/2','2','4'],cubic_crossing_exact_dets=[str(det4(small,lambda x:x**3)),str(det4(large,lambda x:x**3))]),indent=2))
