from itertools import combinations, product
import json
from math import comb

def det(A):
    if not A: return 1
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in A[1:]]) for i,x in enumerate(A[0]))

def verify(w,m):
    t=[3,21,61,123,207][:w]; r=[2,3,5,7,11][:m]
    V=list(product(range(w),range(m)))
    A=[]
    for i,j in V:
        d=1+t[i]**2
        A.append([r[j]**2*d,r[j]*(1-t[i]**2),2*r[j]*t[i],d])
    bad=set(); counts=[0,0,0]
    for q in combinations(range(len(V)),4):
        I={V[x][0] for x in q}; J={V[x][1] for x in q}
        typ=0 if len(I)==1 else 1 if len(J)==1 else 2 if len(I)==len(J)==2 else -1
        actual=det([A[x] for x in q])==0
        assert actual==(typ>=0)
        if actual: bad.add(q);counts[typ]+=1
    for q in combinations(range(len(V)),5):
        actual=all(x in bad for x in combinations(q,4))
        assert actual == (len({V[x][0] for x in q})==1 or len({V[x][1] for x in q})==1)
    assert counts==[w*comb(m,4),m*comb(w,4),comb(w,2)*comb(m,2)]
    return dict(w=w,m=m,t=t,vertices=w*m,checks4=comb(w*m,4),checks5=comb(w*m,5),counts=counts)

if __name__=='__main__':
    cases=[verify(w,m) for w in range(2,6) for m in range(2,6)]
    print(json.dumps(dict(cases=cases,total4=sum(x['checks4'] for x in cases),total5=sum(x['checks5'] for x in cases)),indent=2))
