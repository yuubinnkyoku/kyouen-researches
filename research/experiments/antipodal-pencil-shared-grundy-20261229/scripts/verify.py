import itertools as it, json
from functools import lru_cache
def formula(q,ns,t,x):
    rr=[min(n,q-1-t)-y for n,y in zip(ns,x)]
    p=sum(rr)%2
    if t==2:return p
    if t==1:
        A=[r for n,r in zip(ns,rr) if n>=q-2]
        u=min(A,default=999)
        if u==0:return p
        if u==1 and len(A)%2==0:return 2+p
        return 1-(p^(len(A)%2))
    A=[r for n,r in zip(ns,rr) if n>=q-1]
    B=[r for n,r in zip(ns,rr) if n==q-2]
    a,b=len(A),len(B);u=min(A,default=999);v=min(B,default=999)
    s=p^(b%2)
    if u==0:return p
    if u==1:return p if a%2 else 2+p
    if (a+b)%2:return s
    if b==0:return p
    if u==2 or v<=1:return 1-s
    if u==3 or v==2:return 2+s
    return s
def main():
    checks=boards=0;hist=[0]*4
    for q in range(5,10):
      for m in range(5):
       for ns in it.combinations_with_replacement(range(9),m):
        @lru_cache(None)
        def g(t,x):
            out=set()
            for i in range(m):
                if x[i]<ns[i] and x[i]+t+1<q:out.add(g(t,x[:i]+(x[i]+1,)+x[i+1:]))
            if t<2 and all(y+t+1<q for y in x):out.add(g(t+1,x))
            return next(i for i in range(m+3) if i not in out)
        for t in range(3):
            for x in it.product(*(range(min(n,q-1-t)+1) for n in ns)):
                v=g(t,x);f=formula(q,ns,t,x)
                assert v==f,(q,ns,t,x,v,f)
                hist[v]+=1;checks+=1
        boards+=1
        g.cache_clear()
    print(json.dumps(dict(status='PASS',abstract_parameter_boards=boards,abstract_safe_states=checks,grundy_histogram=hist,notes='Independent mex by legal count transitions; geometry linked to prior exact verified integer construction, no new geometry run.'),indent=2))
if __name__=='__main__':main()
