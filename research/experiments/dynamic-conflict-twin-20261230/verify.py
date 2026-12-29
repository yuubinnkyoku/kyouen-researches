from functools import lru_cache
import sys,json
from itertools import combinations
def solve(V,E):
 @lru_cache(None)
 def sg(s):
  g={sg(s|x) for x in V if not s&x and all(((s|x)&e)!=e for e in E)}
  return next(i for i in range(len(g)+1) if i not in g)
 return sg(0),sg.cache_info().currsize
def collapse(V,E):
 V=list(V);E=set(E)
 for a,b in combinations(V[:],2):
  if a not in V or b not in V or a|b not in E:continue
  if all((e^(a|b) if bool(e&a)!=bool(e&b) else e) in E for e in E):
   V.remove(b);E={e for e in E if not e&b}
 return V,E
def one(n,E):
 V=[1<<i for i in range(n)];W,F=collapse(V,E)
 g,s=solve(V,E);h,t=solve(W,F);assert g==h
 return [n,len(W),s,t,g]
data=iter(map(int,open(sys.argv[1]).read().split()));res=[]
for _ in range(next(data)):
 suite,n,m=next(data),next(data),next(data);res.append([suite]+one(n,{next(data) for _ in range(m)}))
assert len(res)==27
print(json.dumps(res))
def dynamic(n,E):
 full=(1<<n)-1; hits=0
 @lru_cache(None)
 def rec(s):
  nonlocal hits
  residual={e&~s for e in E}
  dead=sum(x for x in residual if x.bit_count()==1)
  avail=full&~(s|dead)
  F={x for x in residual if x&avail==x}
  F={x for x in F if not any(y!=x and y&x==y for y in F)}
  V=[1<<i for i in range(n) if avail>>i&1]
  W,_=collapse(V,F);hits+=len(V)-len(W)
  g={rec(s|x) for x in W};return next(i for i in range(len(g)+1) if i not in g)
 return rec(0),rec.cache_info().currsize,hits
data=iter(map(int,open(sys.argv[1]).read().split()));rows=[]
for idx in range(next(data)):
 suite,n,m=next(data),next(data),next(data);E={next(data) for _ in range(m)}
 h,t,p=dynamic(n,E);assert h==res[idx][-1];rows.append([idx,suite,n,h,res[idx][3],t,p])
print(json.dumps(rows))
