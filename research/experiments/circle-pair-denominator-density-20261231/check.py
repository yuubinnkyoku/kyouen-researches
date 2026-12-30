"""Independent second root via radical axis and Vieta; exact fractions only."""
from fractions import Fraction as F
from math import gcd,lcm
from itertools import product,combinations_with_replacement
from collections import Counter
import json

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def minus(p,q):return tuple(a-b for a,b in zip(p,q))
def mate(n,a,p):
    # Two centers on this integer line; subtracting circle equations gives
    # the common radical axis through p, directed along n.
    b=(a[0]-2*n[1],a[1]+2*n[0])
    h=minus(p,a)
    # Independently form the quadratic on the radical axis Q=p+u*v by
    # expanding evaluations at u=0, +1, -1.
    diff=minus(b,a); g=gcd(*diff); v=(diff[1]//g,-diff[0]//g)
    def f(t):
        h1=tuple(x+t*y for x,y in zip(h,v));return dot(h1,h1)-dot(h,h)
    aa=(f(1)+f(-1))//2;bb=(f(1)-f(-1))//2;u=F(-bb,aa)
    q=tuple(F(x)+u*y for x,y in zip(p,v))
    for c in [a,b]:
        assert dot(minus(q,c),minus(q,c))==dot(minus(p,c),minus(p,c))
    return lcm(q[0].denominator,q[1].denominator)
def D(n):return dot(n,n)//gcd(2,dot(n,n))
def divs(n):return [x for x in range(1,n+1) if n%x==0]
def main():
    cases=[((1,2),(0,0)),((3,1),(0,0)),((3,1),(1,0)),((2,1),(0,0)),((1,1),(1,2)),((3,4),(2,-1)),((1,8),(3,1)),((1,2),(1,2)),((0,1),(2,1))]
    # D=65 and 25 would give 325^2 expensive Fraction recomputations.
    # Direct geometry is evaluated only on each map's fundamental square;
    # each possible denominator is periodic by the displayed single law.
    tabs=[]; root_tests=0
    for n,a in cases:
        d=D(n); tab={}
        for p in product(range(d),repeat=2):
            x=mate(n,a,p);assert x==d//gcd(d,dot(n,minus(p,a)))
            tab[p]=x;root_tests+=1
        tabs.append(tab)
    checks=0;cells=0;examples={}
    for i,j in combinations_with_replacement(range(len(cases)),2):
        n,a=cases[i];N,b=cases[j];d,e=D(n),D(N);per=lcm(d,e)
        obs=Counter((tabs[i][x%d,y%d],tabs[j][x%e,y%e]) for x,y in product(range(per),repeat=2))
        cells+=per*per
        for s,t in product(divs(d),divs(e)):
            m=d//s;k=e//t;delta=gcd(m,k,n[0]*N[1]-n[1]*N[0])
            expected=F(delta,m*k) if dot(N,minus(b,a))%delta==0 else F(0)
            count=sum(v for (r,h),v in obs.items() if s%r==0 and t%h==0)
            assert F(count,per*per)==expected,(i,j,s,t)
            if i==0 and j in (1,2,3) and s==1 and t==1: examples[str((i,j))]=str(expected)
            checks+=1
    print(json.dumps(dict(geometry_root_tests=root_tests,paired_configurations=45,period_cell_visits=cells,threshold_checks=checks,example_joint_densities=examples),indent=2))
if __name__=='__main__':main()
