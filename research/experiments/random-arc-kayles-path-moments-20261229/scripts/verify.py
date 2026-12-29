from itertools import combinations,permutations
from fractions import Fraction as Q
from math import factorial,lcm
from functools import lru_cache
from collections import Counter
import random,json

def conv(a,b):
    d={}
    for i,p in a.items():
        for j,q in b.items():d[i+j]=d.get(i+j,Q(0))+p*q
    return d
A=[{0:Q(1)},{0:Q(1)}]
for n in range(2,31):
    d={}
    for i in range(n-1):
        for k,p in conv(A[i],A[n-2-i]).items():d[k+1]=d.get(k+1,Q(0))+p/(n-1)
    assert sum(d.values())==1
    A.append(d)
for n in range(31):
    b=sum(Q((n-j)*(-2)**j,factorial(j)) for j in range(n))
    c=sum(Q((n-j)**2*(-4)**j,factorial(j)) for j in range(n))
    assert sum((n-2*k)*p for k,p in A[n].items())==b
    assert sum((n-2*k)**2*p for k,p in A[n].items())==c
# Test formal closed form by numerator = denominator * F, exact rational s.
for s in (Q(1),Q(2),Q(3,2)):
    num=[]; diff=[]
    for j in range(31):
        e=s**j/factorial(j)
        num.append((s if j%2==0 else 1)*e)
        diff.append((1 if j%2==0 else s)*e)
    den=[num[j]-(s*diff[j-1] if j else 0) for j in range(31)]
    a=[sum(p*(s*s)**k for k,p in d.items()) for d in A]
    assert all(sum(den[j]*a[n-j] for j in range(n+1))==num[n] for n in range(31))
def direct(n,edges,initial=0):
    @lru_cache(None)
    def legal(s):return all(s&e!=e for e in edges)
    @lru_cache(None)
    def f(s):
        d=Counter()
        children=[s|1<<i for i in range(n) if not s>>i&1 and legal(s|1<<i)]
        if not children:return {0:Q(1)}
        for t in children:
            for k,p in f(t).items():d[k+1]+=p/len(children)
        return dict(d)
    result=f(initial)
    return result,f.cache_info().currsize
states=0
for n in range(14):
    m=max(0,n-1);edges=[(1<<i)|(1<<(i+1))for i in range(m-1)]
    d,t=direct(m,edges);states+=t;assert d==A[n]
for n in range(3,14):
    edges=[(1<<i)|(1<<((i+1)%n))for i in range(n)]
    d,t=direct(n,edges);states+=t
    assert d=={k+1:p for k,p in A[n-2].items()}
ps=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)))for p in permutations(range(4))]
def det(P):
    a=[[x*x+y*y,x,y,1]for x,y in P]
    return sum(s*a[0][p[0]]*a[1][p[1]]*a[2][p[2]]*a[3][p[3]]for p,s in ps)
rng=random.Random(20261229);geom=[];det_count=0
for n in (4,5,6):
    for attempt in range(1,101):
        m=rng.sample(range(-50,51),n);b=rng.sample(range(-100,101),n)
        P=[];labels=[]
        for i in range(n-1):
            x=Q(b[i+1]-b[i],m[i]-m[i+1]);P.append((x,m[i]*x+b[i]));labels.append({i,i+1})
        for i in range(n):
            for x in rng.sample(range(-50,51),2):
                P.append((Q(x),Q(m[i]*x+b[i])));labels.append({i})
        if len(set(P))!=len(P):continue
        scale=lcm(*(v.denominator for p in P for v in p));P=[(int(x*scale),int(y*scale))for x,y in P]
        E=[];good=True
        for I in combinations(range(len(P)),4):
            z=det([P[i]for i in I])==0
            if z!=bool(set.intersection(*(labels[i]for i in I))):good=False;break
            if z:E.append(sum(1<<i for i in I))
        if good:break
    else:raise AssertionError('geometry')
    det_count+=len(list(combinations(range(len(P)),4)))
    initial=sum(1<<i for i in range(n-1,len(P)))
    d,t=direct(len(P),E,initial)
    assert d==A[n]
    geom.append({'path_vertices':n,'board_points':len(P),'attempt':attempt,'states':t,'forbidden_count':len(E)})
print(json.dumps({'moment_n_max':30,'closed_form_coefficient_checks':93,
                 'path_cases':14,'cycle_cases':11,'direct_matching_states':states,
                 'geometry_determinants':det_count,'geometry':geom,'seed':20261229,'status':'PASS'},indent=2))
