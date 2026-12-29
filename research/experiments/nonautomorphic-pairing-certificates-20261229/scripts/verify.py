from collections import defaultdict,Counter
from itertools import combinations
from math import gcd
from time import perf_counter
from functools import lru_cache
import json,random

def board(n):
 C=defaultdict(set);xy=[(i%n,i//n) for i in range(n*n)]
 for (i,(x,y)),(j,(X,Y)),(k,(u,v)) in combinations(enumerate(xy),3):
  p=x*x+y*y;q=X*X+Y*Y;r=u*u+v*v;a=(X-x)*(v-y)-(u-x)*(Y-y)
  if a:b=(q-p)*(v-y)-(r-p)*(Y-y);c=(X-x)*(r-p)-(u-x)*(q-p)
  else:b=Y-y;c=x-X
  d=a*p-b*x-c*y;g=gcd(a,b,c,d)*(1 if (a or b or c)>0 else -1)
  C[(a//g,b//g,c//g,d//g)].update((i,j,k))
 E=tuple(e for s in C.values() if len(s)>=4 for e in combinations(sorted(s),4));assert len(E)==len(set(E));return E

def residual(V,E,S):
 S=set(S);ban=set();G=[set() for _ in range(5)]
 for e in E:
  t=tuple(v for v in e if v not in S);assert t
  if len(t)==1:ban.add(t[0])
  else:G[len(t)].add(t)
 A=[set() for _ in range(5)]
 for r in range(2,5):
  for e in G[r]:
   if any(v in ban for v in e):continue
   if any(t in A[k] for k in range(2,r) for t in combinations(e,k)):continue
   A[r].add(e)
 return tuple(v for v in V if v not in S and v not in ban),tuple(e for a in A for e in a)

def mask(A):return sum(1<<v for v in A)
def safe(S,F):return not any(e&S==e for e in F)
def check(V,E,pairs):
 F=[mask(e) for e in E];m={v:v for v in V}
 for u,v in pairs:m[u]=v;m[v]=u
 fixed=mask(v for v in V if m[v]==v);HF=[e for e in F if e&fixed==e];pair=fix=True
 for e in E:
  C=mask(set(e)|{m[v] for v in e})
  for w in e:
   v=m[w]
   if v!=w:
    P=C&~((1<<v)|(1<<w))
    if safe(P|1<<v,F):pair=False
   else:
    P=C&~(1<<w)
    if safe(P,F) and safe((P&fixed)|1<<w,HF):fix=False
 return pair,fix

def dynamic(V,E,pairs):
 F=[mask(e) for e in E];m={v:v for v in V}
 for u,v in pairs:m[u]=v;m[v]=u
 fixed=mask(v for v in V if m[v]==v);HF=[e for e in F if e&fixed==e];states=0;pair=fix=True;static=check(V,E,pairs)
 @lru_cache(None)
 def sg(S,project=False):
  W=[v for v in V if not project or fixed>>v&1];G=HF if project else F
  vals={sg(S|1<<v,project) for v in W if not S>>v&1 and safe(S|1<<v,G)}
  return next(i for i in range(len(vals)+1) if i not in vals)
 for i in range(1<<len(V)):
  S=mask(v for j,v in enumerate(V) if i>>j&1)
  if not safe(S,F) or S!=mask(m[v] for v in V if S>>v&1):continue
  states+=1
  for v in V:
   if S>>v&1:continue
   a=safe(S|1<<v,F)
   if m[v]==v:
    if a!=safe((S&fixed)|1<<v,HF):fix=False
   elif a and not safe(S|1<<v|1<<m[v],F):pair=False
  if static==(True,True):assert sg(S)==sg(S&fixed,True)
 return pair,fix,states

def is_auto(V,E,pairs):
 m={v:v for v in V}
 for u,v in pairs:m[u]=v;m[v]=u
 return {tuple(sorted(m[v] for v in e)) for e in E}==set(E)

def pairings(V,fixed_max=1):
 if not V:yield ();return
 a,*tail=V
 if fixed_max:
  for X in pairings(tail,fixed_max-1):yield X
 for j,b in enumerate(tail):
  for X in pairings(tail[:j]+tail[j+1:],fixed_max):yield ((a,b),)+X

def gate(H,maxfixed):
 V,E=H;Vmask=mask(V);N={v:0 for v in V};T=defaultdict(int);Q=set()
 for e in E:
  if len(e)==2:
   u,v=e;N[u]|=1<<v;N[v]|=1<<u
  elif len(e)==3:
   for w in e:T[tuple(x for x in e if x!=w)]|=1<<w
  else:Q.add(mask(e))
 A=[(u,v,1<<u|1<<v,N[u]|N[v]|T[u,v]) for u,v in combinations(V,2) if not N[u]>>v&1]
 t=perf_counter();neighbors=[0]*len(A);tested=compatible=0
 for i,(_,_,a,ta) in enumerate(A):
  for j in range(i+1,len(A)):
   _,_,b,tb=A[j]
   if a&b:continue
   tested+=1;p=ta&b;q=tb&a
   if (p==b and q==a) or (not p and not q and (a|b) not in Q):
    compatible+=1;neighbors[i]|=1<<j;neighbors[j]|=1<<i
 alive=(1<<len(A))-1;counts=[]
 while True:
  kill=0
  for i,(_,_,a,ta) in enumerate(A):
   if not alive>>i&1:continue
   avail=neighbors[i]&alive;covered=0;need=Vmask&~a
   while avail and covered!=need:
    low=avail&-avail;j=low.bit_length()-1;avail-=low;covered|=A[j][2]
   uncovered=need&~covered
   if uncovered.bit_count()>maxfixed or uncovered&ta:kill|=1<<i
  counts.append(kill.bit_count())
  if not kill:break
  alive&=~kill
 missing=Vmask
 for i,(_,_,a,_) in enumerate(A):
  if alive>>i&1:missing&=~a
 return dict(vertices=len(V),pairs=len(A),tested_disjoint=tested,compatible=compatible,eliminated_rounds=counts,survivors=alive.bit_count(),uncovered=missing.bit_count(),seconds=round(perf_counter()-t,3))

if __name__=='__main__':
 E=board(11);assert len(E)==95670;hard=[]
 for S in [[60,27],[0,12,20,60,93],[10,12,20,26,60,93]]:
  H=residual(tuple(range(121)),E,S);row=dict(S=S,**gate(H,len(H[0])%2));hard.append(row)
 assert [x['survivors'] for x in hard]==[0,3420,2787]
 rng=random.Random(9058);stats=Counter();examples=[]
 for n in range(2,9):
  V=tuple(range(n));edges=[e for r in range(2,5) for e in combinations(V,r)]
  for _ in range(140):
   cand=[e for e in edges if rng.random()<.12];E=tuple(e for e in cand if not any(len(f)<len(e) and set(f)<set(e) for f in cand))
   X=list(V);rng.shuffle(X);pairs=list(zip(X[::2],X[1::2]));a=check(V,E,pairs);*b,states=dynamic(V,E,pairs);assert a==tuple(b);stats[str(a)]+=1;stats['states']+=states
 assert dict(stats)=={'(True, True)':236,'states':4324,'(False, True)':499,'(False, False)':244,'(True, False)':1}
 E=board(5);saw=set();unique=set();small=Counter()
 for _ in range(150):
  H=(tuple(range(25)),E);S=[]
  while H[0]:
   v=rng.choice(H[0]);S.append(v);H=residual(*H,[v])
   if not 4<=len(H[0])<=8 or tuple(S) in saw:continue
   saw.add(tuple(S));unique.add(tuple(sorted(S)));small['positions']+=1;certs=[]
   for pairs in pairings(list(H[0]),len(H[0])%2):
    small['pairings']+=1
    if check(*H,pairs)==(True,True):
     small['certs']+=1;certs.append(pairs);assert dynamic(*H,pairs)[:2]==(True,True)
     if not is_auto(*H,pairs):small['nonauto_certs']+=1
   if certs:
    small['certifiable_positions']+=1;non=[p for p in certs if not is_auto(*H,p)]
    if non:
     small['nonauto_positions']+=1
     if len(non)==len(certs):
      small['only_nonauto']+=1;examples.append(dict(S=S.copy(),V=H[0],E=H[1],pairs=non[0],cert_count=len(certs)))
 assert len(unique)==132
 assert dict(small)=={'positions':132,'pairings':5862,'certs':12,'certifiable_positions':9,'nonauto_certs':8,'nonauto_positions':7,'only_nonauto':7}
 print(json.dumps(dict(edges11=95670,hard=hard,random=dict(stats),geometric=dict(small),unique=len(unique),examples=examples),indent=2))
