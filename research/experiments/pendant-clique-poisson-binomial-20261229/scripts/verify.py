from fractions import Fraction as Q
from math import factorial
from collections import defaultdict
import json
P=[{0:Q(1)},{1:Q(1)}]
for n in range(2,101):
    r=defaultdict(Q)
    for k,p in P[n-1].items():r[k+1]+=2*p/(n+1)
    for k,p in P[n-2].items():r[k]+=(n-1)*p/(n+1)
    P.append(dict(r))
def U(n,x):
    total=Q(0)
    for k,p in P[n].items():
        assert (n-k)%2==0
        total+=p*factorial(n+1)*(-1)**((n-k)//2)*Q(x,2)**k
    assert total.denominator==1
    return int(total)
def det(a):
    n=len(a)
    if not n:return 1
    a=[r[:] for r in a];prev=1;sign=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if a[i][k]),None)
        if i is None:return 0
        if i!=k:a[k],a[i]=a[i],a[k];sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                val=a[i][j]*pivot-a[i][k]*a[k][j]
                assert val%prev==0
                a[i][j]=val//prev
            a[i][k]=0
        prev=pivot
    return sign*a[-1][-1]
checks=0
for n in range(25):
    for x in range(-(n//2),(n+1)//2+1):
        a=[[x if i==j else -(i+1) if j==i+1 else -(j+2) if i==j+1 else 0 for j in range(n)] for i in range(n)]
        assert det(a)==U(n,x),(n,x);checks+=1
lc=0
for n in range(101):
    eps=n%2; a=[P[n][k] for k in range(eps,n+1,2)]
    assert all(p>0 for p in a) and sum(a)==1
    mu=sum(k*p for k,p in P[n].items())
    variance=sum((k-mu)**2*p for k,p in P[n].items())
    assert variance<=2*(mu-eps)
    for k in range(1,len(a)-1):
        assert a[k]**2>=a[k-1]*a[k+1];lc+=1
print(json.dumps(dict(pgf_n_max=100,determinant_n_max=24,determinant_evaluations=checks,log_concavity_checks=lc,variance_checks=101,status="PASS"),indent=2))
