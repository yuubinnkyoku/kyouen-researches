from itertools import combinations
from functools import lru_cache
from collections import Counter
from time import perf_counter
import random,json
def bits(s):
 while s:
  b=s&-s;yield b;s^=b
def normalize(E):
 return tuple(sorted(e for e in set(E) if not any(f!=e and f&e==f for f in E)))
def perm(s,p):
 return sum(1<<p[b.bit_length()-1] for b in bits(s))
def safe(S,E):return not any(e&S==e for e in E)
def cert(n,E,p):
 assert all(p[p[i]]==i for i in range(n)) and set(E)=={perm(e,p) for e in E}
 F=sum(1<<i for i in range(n) if p[i]==i);EF=tuple(e for e in E if e&F==e)
 if any(e.bit_count()<2 for e in E):raise ValueError('not legal residual')
 pair=fixed=True
 for e in E:
  C=e|perm(e,p)
  for i in range(n):
   v=1<<i;u=1<<p[i]
   if i<p[i] and e&v and e&u:
    S=C&~(u|v)
    if safe(S|v,E):pair=False
   if i==p[i] and e&v:
    S=C&~v
    if safe(S,E) and safe((S&F)|v,EF):fixed=False
 return pair,fixed,F,EF
def dynamic(n,E,p,F,EF):
 P=Q=True
 for S in range(1<<n):
  if S!=perm(S,p) or not safe(S,E):continue
  for v in bits(((1<<n)-1)^S):
   if v&F:
    if safe(S|v,E)!=safe((S&F)|v,EF):Q=False
   elif safe(S|v,E):
    if not safe(S|v|perm(v,p),E):P=False
 return P,Q
def sg(V,E):
 @lru_cache(None)
 def g(S):
  opts={g(S|v) for v in bits(V&~S) if safe(S|v,E)}
  x=0
  while x in opts:x+=1
  return x
 return g
def pn(V,E):
 @lru_cache(None)
 def g(S):return any(not g(S|v) for v in bits(V&~S) if safe(S|v,E))
 return g
rng=random.Random(20261229);cases=passcases=states=0;reasons=Counter()
for k in range(1,4):
 for f in range(3):
  n=2*k+f;p=[i^1 for i in range(2*k)]+list(range(2*k,n))
  cand=[sum(c) for r in (2,3,4) for c in combinations([1<<i for i in range(n)],r)]
  for _ in range(100):
   E=normalize([e2 for e in cand if rng.random()<.12 for e2 in (e,perm(e,p))])
   P,Q,F,EF=cert(n,E,p)
   assert (P,Q)==dynamic(n,E,p,F,EF)
   cases+=1;reasons[str((P,Q))]+=1
   if P and Q:
    passcases+=1;g=sg((1<<n)-1,E);h=sg(F,EF)
    for S in range(1<<n):
     if S==perm(S,p) and safe(S,E):assert g(S)==h(S&F);states+=1
def family(m,f):
 a=lambda i:1<<(2*i);b=lambda i:1<<(2*i+1)
 n=2*m+f;p=[i^1 for i in range(2*m)]+list(range(2*m,n));E=[]
 for i in range(m-1):E.extend([a(i)|a(i+1),b(i)|b(i+1)])
 if f==1:
  for i in range(m-1):E.extend([(1<<(2*m))|a(i)|b(i+1),(1<<(2*m))|b(i)|a(i+1)])
 else:
  for j,i in enumerate((0,m-2)):
   E.extend([(1<<(2*m+j))|a(i)|b(i+1),(1<<(2*m+j))|b(i)|a(i+1)])
 return n,normalize(E),p
records=[]
for m in range(4,11):
 for f in (1,2):
  n,E,p=family(m,f);V=(1<<n)-1;t=perf_counter();P,Q,F,EF=cert(n,E,p);h=sg(F,EF);v=h(0);fast=perf_counter()-t
  assert P and Q and v==f%2
  links=[tuple(sorted(e^b for e in E if e&b)) for b in bits(V)];assert len(set(links))==n
  reach=1
  while True:
   x=reach
   for e in E:
    if e&reach:x|=e
   if x==reach:break
   reach=x
  assert reach==V
  t=perf_counter();g=sg(V,E);r=g(0);base=perf_counter()-t;assert r==v
  t=perf_counter();w=pn(V,E);assert w(0)==bool(v);wt=perf_counter()-t
  assert g.cache_info().currsize>=2**(2*((m+1)//2))
  records.append(dict(m=m,f=f,vertices=n,edges=len(E),grundy=v,baseline_sg_states=g.cache_info().currsize,baseline_pn_states=w.cache_info().currsize,reduced_sg_states=h.cache_info().currsize,sg_ms=round(base*1000,3),pn_ms=round(wt*1000,3),certificate_and_reduced_ms=round(fast*1000,3)))
print(json.dumps(dict(static_dynamic_cases=cases,passed_both=passcases,certificate_classes=reasons,symmetric_grundy_states=states,family_records=records),indent=2))
