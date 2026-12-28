from itertools import combinations,combinations_with_replacement,product
from math import prod
import json
def sym(t):
    _,u,v,w,z=[1]+[sum(prod(c) for c in combinations(t,k)) for k in range(1,5)]
    return v,u*u*v-v*v-u*w+z
def det(t,fn):
    x=t[0]; y=fn(x); n=x*x+y*y
    r=[(s-x,fn(s)-y,s*s+fn(s)**2-n) for s in t[1:]]
    (a,b,c),(d,e,f),(g,h,i)=r
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def vander(t):return prod(j-i for i,j in combinations(t,2))
rows={}
for a,b in product(range(3),repeat=2):
    rows[f'{a},{b}']=sum((a*a*s+2*a*b*v-b*b-1)%3==0 for v,s in map(sym,combinations_with_replacement(range(3),4)))
assert all(rows[f'{a},{b}']==(3 if a==b!=0 else 0) for a,b in product(range(3),repeat=2))
n=z=0
for a,b in product(range(-3,4),repeat=2):
    if not a:continue
    for t in combinations(range(-5,6),4):
        e2,s=sym(t); D=det(t,lambda x:a*x**3+b*x)
        assert D==a*vander(t)*(a*a*s+2*a*b*e2-b*b-1)
        if not (a%3==b%3!=0): assert D
        n+=1; z+=D==0
m=0
for a,b in [(1,0),(1,2),(2,0),(2,1)]:
    fn=lambda x:a*x**3+b*x+7+3*(x**5-2*x)+((x**3-x)**4)*(x**2+1)
    for t in combinations(range(-5,6),4):
        D=det(t,fn); V=vander(t); assert D%V==0 and (D//V)%3!=0
        m+=1
t=(-4,0,2,3)
assert det(t,lambda x:x**3-11*x)==0
assert all(x*x+(y:=x**3-11*x)**2+19*x+17*y==0 for x in t)
print(json.dumps(dict(residue_zero_counts=rows,cubic_cases=n,cubic_zero=z,higher_degree_cases=m,sharp_example=list(t)),indent=2))
