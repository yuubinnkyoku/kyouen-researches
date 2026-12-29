from collections import defaultdict,Counter
from itertools import combinations,permutations
from math import gcd
from random import Random
from functools import lru_cache
import json
def board(n):
 C=defaultdict(set);xy=[(i%n,i//n) for i in range(n*n)]
 for (i,(x,y)),(j,(X,Y)),(k,(u,v)) in combinations(enumerate(xy),3):
  p=x*x+y*y;q=X*X+Y*Y;r=u*u+v*v;a=(X-x)*(v-y)-(u-x)*(Y-y)
  if a:b=(q-p)*(v-y)-(r-p)*(Y-y);c=(X-x)*(r-p)-(u-x)*(q-p)
  else:b=Y-y;c=x-X
  d=a*p-b*x-c*y;g=gcd(a,b,c,d)*(1 if (a or b or c)>0 else -1)
  C[(a//g,b//g,c//g,d//g)].update((i,j,k))
 return tuple(e for c in C.values() if len(c)>=4 for e in combinations(sorted(c),4))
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
def primal(H):
 V,E=H;G={v:set() for v in V}
 for e in E:
  for v in e:G[v].update(set(e)-{v})
 return G
def components(G,X):
 rest=set(G)-set(X);out=[]
 while rest:
  a=min(rest);rest.remove(a);queue=[a]
  for v in queue:
   for w in sorted(G[v]&rest):rest.remove(w);queue.append(w)
  out.append(queue)
 return out
def core_find(G,k,s):
 def rec(X):
  cs=components(G,X);big=next((c for c in cs if len(c)>s),None)
  if big is None:return tuple(sorted(X))
  if len(X)==k:return None
  for v in big[:s+1]:
   z=rec(X|{v})
   if z is not None:return z
  return None
 return rec(set())
def mex(A):return next(i for i in range(len(A)+1) if i not in A)
def full(H):
 V,E=H;idx={v:i for i,v in enumerate(V)};F=[sum(1<<idx[v] for v in e) for e in E];n=len(V)
 @lru_cache(None)
 def g(S):
  opts=set()
  for i in range(n):
   if S>>i&1:continue
   T=S|1<<i
   if not any(T&e==e for e in F):opts.add(g(T))
  return mex(opts)
 x=g(0);return x,g.cache_info().currsize
def compress(H,X):
 V,E=H;X=tuple(sorted(X));k=len(X);xi={v:i for i,v in enumerate(X)};cs=components(primal(H),X);core=tuple(sum(1<<xi[v] for v in e) for e in E if set(e)<=set(X));types=Counter()
 for c in cs:
  cset=set(c);ee=[e for e in E if set(e)&cset];assert all(set(e)<=cset|set(X) for e in ee)
  def encode(p):
   idx=xi|{v:k+j for j,v in enumerate(p)}
   return tuple(sorted(sum(1<<idx[v] for v in e) for e in ee))
  types[(len(c),min(encode(p) for p in permutations(c)))]+=1
 ts=list(types);offset=[];d=0;counts=[]
 for (r,ee),m in types.items():
  offset.append(d);d+=1<<r;counts.extend([m]+[0]*((1<<r)-1))
 def legal(C,t,S):
  z=C|(S<<k);return not any(e&z==e for e in ts[t][1])
 @lru_cache(None)
 def g(C,A):
  opts=set()
  for i in range(k):
   if C>>i&1:continue
   D=C|1<<i
   if any(D&e==e for e in core):continue
   if all(not A[o+S] or legal(D,t,S) for t,(r,_) in enumerate(ts) for o in [offset[t]] for S in range(1<<r)):opts.add(g(D,A))
  for t,(r,_) in enumerate(ts):
   o=offset[t]
   for S in range(1<<r):
    if not A[o+S]:continue
    for i in range(r):
     if S>>i&1:continue
     T=S|1<<i
     if legal(C,t,T):
      B=list(A);B[o+S]-=1;B[o+T]+=1;opts.add(g(C,tuple(B)))
  return mex(opts)
 value=g(0,tuple(counts));return value,g.cache_info().currsize,len(ts),len(cs)
def main():
 rng=Random(9068);stats=Counter()
 for _ in range(180):
  k=rng.randint(0,3);V=list(range(k));E=[]
  for e in combinations(range(k),2):
   if rng.random()<.15:E.append(e)
  for i in range(rng.randint(1,4)):
   c=list(range(len(V),len(V)+rng.randint(1,3)));V+=c
   for r in range(2,min(4,k+len(c))+1):
    for e in combinations(list(range(k))+c,r):
     if set(e)&set(c) and rng.random()<.12:E.append(e)
  E=tuple(e for e in E if not any(set(f)<set(e) for f in E));H=(tuple(V),E)
  a,n=full(H);b,m,*_=compress(H,range(k));assert a==b;stats['synthetic']+=1;stats['full_states']+=n;stats['compressed_states']+=m
 E=board(11);assert len(E)==len(set(E))==95670;hard=[]
 for S in [[60,27],[0,12,20,60,93],[10,12,20,26,60,93]]:
  H=residual(tuple(range(121)),E,S);G=primal(H);hard.append(dict(S=S,n=len(G),min_degree=min(map(len,G.values())),max_degree=max(map(len,G.values())),edges=sum(map(len,G.values()))//2))
 E=board(5);small=Counter();examples=[]
 for _ in range(80):
  H=(tuple(range(25)),E);S=[]
  while len(H[0])>10:
   v=rng.choice(H[0]);S.append(v);H=residual(*H,[v])
  if len(H[0])<3:continue
  G=primal(H);X=core_find(G,2,3)
  if X is None:small['no_core']+=1;continue
  a,n=full(H);b,m,t,c=compress(H,X);assert a==b;small['matched']+=1;small['full_states']+=n;small['compressed_states']+=m
  if m<n and len(examples)<4:examples.append(dict(S=S,V=H[0],X=X,value=a,full=n,compressed=m,types=t,components=c))
 family=[]
 for m in [2,4,8,16,32]:
  H=(tuple(range(2*m+1)),tuple((0,2*i+1,2*i+2) for i in range(m)));a,n,t,c=compress(H,[0])
  if m<=8:assert full(H)[0]==a
  family.append(dict(m=m,g=a,states=n,types=t,components=c,full_lower_bound=4**m))
 witnesses=[]
 for E in [((1,2),),((0,1),(1,2))]:
  H=((0,1,2),E);A=((1,2),tuple(e for e in E if 0 not in e));B=residual(*H,[0]);witnesses.append(dict(E=E,g0=full(A)[0],g1=full(B)[0],g=full(H)[0]))
 assert [(x['g0'],x['g1'],x['g']) for x in witnesses]==[(1,1,0),(1,1,2)]
 print(json.dumps(dict(synthetic=stats,hard=hard,small=small,examples=examples,family=family,anchor_counterexample=witnesses),indent=2))
if __name__=='__main__':main()
