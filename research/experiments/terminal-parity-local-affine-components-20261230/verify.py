"""Exact small-clutter terminal certificates. No third-party dependencies."""
from itertools import combinations
from functools import lru_cache
from collections import Counter
from pathlib import Path
from time import perf_counter
import json,sys
HERE=Path(__file__).resolve().parent
pc=int.bit_count
def bits(x):
 while x:
  v=x&-x;yield v;x-=v
def minimal(es):
 out=[]
 for e in sorted(set(es),key=lambda a:(pc(a),a)):
  if not any(f&e==f for f in out):out.append(e)
 return tuple(out)
def sub(x):
 t=x
 while True:
  yield t
  if not t:return
  t=(t-1)&x
def read(name):
 rows=[list(map(int,s.split())) for s in (HERE/(name+'.txt')).read_text().splitlines() if s.strip()]
 assert rows[0]==[len(rows)-1]
 for _,n,q,*es in rows[1:]:
  assert len(es)==q
  yield n,minimal(es)
def child(n,es,v):
 dead=v
 for e in es:
  if e&v and pc(e)==2:dead|=e^v
 live=list(bits(((1<<n)-1)^dead));surv=sum(live)
 def rep(m):return sum(1<<j for j,u in enumerate(live) if m&u)
 return len(live),minimal(rep(e^v if e&v else e) for e in es if not(e&~(surv|v)))
def oracle(n,es):
 allm=(1<<n)-1;faces=[];terms=[]
 @lru_cache(None)
 def sg(t):
  faces.append(t);opts=set()
  for v in bits(allm^t):
   s=t|v
   if not any(s&e==e for e in es):opts.add(sg(s))
  if not opts:terms.append(t)
  x=0
  while x in opts:x+=1
  return x
 g=sg(0);return g,terms,len(faces)
def pn(n,es):
 allm=(1<<n)-1;inc={v:tuple(e^v for e in es if e&v) for v in bits(allm)}
 @lru_cache(None)
 def win(t):
  for v in bits(allm^t):
   if not any(t&b==b for b in inc[v]) and not win(t|v):return True
  return False
 return win(0)
class Basis:
 def __init__(self):self.B={}
 def red(self,a):
  while a:
   i=a.bit_length();r=self.B.get(i)
   if r is None:break
   a^=r
  return a
 def add(self,a):
  a=self.red(a)
  if a:self.B[a.bit_length()]=a
 def target(self,n):
  full=(1<<n)-1
  for v in [0,*bits(full)]:
   r=self.red((full^v)<<1)
   if r<=1:return v,r
  return None

def outcome(ans,es):
 z,b=ans
 return bool(b) if not z else not b or any(e&z and pc(e)==2 for e in es)

def patchrows(U,inc,es,st):
 st['patches']+=1
 vs=list(bits(U));inside=[v for v in vs if all((e&U)==e for e in inc[v])]
 internal=[e for e in es if e&U==e]; d=Basis();t0=None
 for t in sub(U):
  st['assignments']+=1
  if any(t&e==e for e in internal):continue
  if any(not(t&v) and not any(e&(t|v)==e for e in inc[v]) for v in inside):continue
  if t0 is None:t0=t
  else:d.add(t^t0)
 assert t0 is not None
 for u in vs:
  if u.bit_length() in d.B:continue
  x=u
  for i,r in sorted(d.B.items()):
   if pc(x&r)&1:x|=1<<(i-1)
  yield x,pc(x&t0)&1

def fastpatchrows(U,inc,es,st):
 # Enumerate only independent sets, in increasing vertex order, prune impossible maximality.
 # For an omitted interior vertex v not yet blocked, an available incident completion is necessary.
 st['patches']+=1;vs=list(bits(U));inside=[v for v in vs if all((e&U)==e for e in inc[v])]
 ee=[e for e in es if e&U==e];blocks={v:[e^v for e in ee if e&v] for v in vs}
 d=Basis();t0=None;done=False
 def visit(t,rest):
  nonlocal t0,done
  st['safe_nodes']+=1
  can=t|rest
  for v in inside:
   if not (can&v) and not any(b&can==b for b in blocks[v]):return
  # t is already safe; it is feasible iff every omitted interior can already be blocked.
  if all(t&v or any(b&t==b for b in blocks[v]) for v in inside):
   if t0 is None:t0=t
   else:d.add(t^t0)
   if len(d.B)==len(vs):done=True;return
  while rest and not done:
   v=rest&-rest;rest^=v
   if all(b&t!=b for b in blocks[v]):visit(t|v,rest)
 visit(0,U);assert t0 is not None
 for u in vs:
  if u.bit_length() in d.B:continue
  x=u
  for i,r in sorted(d.B.items()):
   if pc(x&r)&1:x|=1<<(i-1)
  yield x,pc(x&t0)&1

def recognize(n,es,mode,st=None):
 if st is None:st=Counter()
 full=(1<<n)-1;vs=list(bits(full));inc={v:[e for e in es if e&v] for v in vs}
 B=Basis()
 def affine(a,b):B.add((a<<1)|b)
 for v in vs:
  if not inc[v]:affine(v,1)
 for e in es:
  if all(all(f&v for f in inc[u]) or all(f&u for f in inc[v]) for u,v in combinations(bits(e),2)):affine(e,(pc(e)-1)&1)
 a=B.target(n)
 if a is not None or mode=='base':return a
 if mode in ('patch','patchfast'):
  stars=set()
  for v in vs:
   s=v
   for e in inc[v]:s|=e
   if pc(s)<=9:stars.add(s)
  patches=stars|{s|t for s,t in combinations(stars,2) if s&t and pc(s|t)<=9}
  for U in sorted(patches,key=lambda u:(pc(u),u)):
   for x,b in (patchrows if mode=='patch' else fastpatchrows)(U,inc,es,st):affine(x,b)
   a=B.target(n)
   if a is not None:return a
  return None
 # A polynomial structural baseline: identical blocker functions (false twins) and simplicial pair vertices.
 seen={};pairset={e for e in es if pc(e)==2}
 for v in vs:
  key=tuple(sorted(e^v for e in inc[v]))
  if key in seen:affine(v|seen[key],0)
  else:seen[key]=v
  if all(pc(g)==1 for g in key) and all((x|y) in pairset for x,y in combinations(key,2)):affine(v|sum(key),1)
 a=B.target(n)
 if a is not None or mode=='struct':return a
 # Reusable blocker components: in any safe set, active blocker events form a clique.
 if mode.startswith('comp'):
  budget=int(mode.split(':')[1]) if ':' in mode else 0
  inter={};cache={};bad={}
  def safe(s):
   if s not in bad:bad[s]=not any(e&s==e for e in es)
   return bad[s]
  def column(y):
   if isinstance(y,int):
    if y==0:return 1
    if pc(y)==1:return y<<1
   if y not in inter:inter[y]=1<<(n+1+len(inter))
   return inter[y]
  def component_row(A):
   if len(A)==1:return column(A[0])
   if A in cache:return cache[A]
   # Optional exact expansion in Boolean functions on all safe sets:
   # OR of events = 1 + product (1+x_a); abort to a symbolic latent column on overflow.
   p={0} if budget else None
   for a in A:
    if p is None:break
    change=set()
    for b in p:
     if safe(a|b):change.symmetric_difference_update([a|b])
    p^=change
    if len(p)>budget:p=None
   if p is None:r=column(A);st['opaque_rows']+=1
   else:
    p.symmetric_difference_update([0]);r=0
    for b in p:r^=column(b)
    st['expanded_components']+=1
   cache[A]=r;return r
  for v in vs:
   A=set(e^v for e in inc[v]);r=(v<<1)^1
   while A:
    q=[min(A)];A.remove(q[0]);at=0
    while at<len(q) and A:
     a=q[at];at+=1
     # No need to inspect edges internal to an already discovered component.
     new=[b for b in A if safe(a|b)];q.extend(new);A.difference_update(new)
    r^=component_row(tuple(sorted(q)))
   B.add(r)
  return B.target(n)
 # Rows indexed by squarefree monomials: preserve vertex column v<<1; constant = bit 0.
 # A whole row is skipped on exceeding its intermediate-support budget; never truncate a polynomial.
 budget=int(mode.split(':')[1]); cols={}; rowcache={}
 for v in vs:
  blockers=tuple(sorted((e^v for e in inc[v]),key=lambda x:(pc(x),x)))
  if blockers in rowcache:p=rowcache[blockers]
  else:
   p={0}
   for u in blockers:
    change=set()
    for w in p:
     g=w|u
     if any((g&e)==e for e in es):continue
     if g in change:change.remove(g)
     else:change.add(g)
    p^=change;st['factors']+=1
    if len(p)>budget:p=None;st['aborted']+=1;break
   rowcache[blockers]=p
  if p is None:continue
  row=v<<1
  for g in p:
   if g==0:col=1
   elif pc(g)==1:col=g<<1
   else:
    if g not in cols:cols[g]=1<<(n+1+len(cols))
    col=cols[g]
   row^=col
  B.add(row);st['polyrows']+=1
 return B.target(n)
def family(m):
 E=[]
 for i in range(m):
  E.extend((1<<(3*i+a))|(1<<(3*i+b)) for a,b in combinations(range(3),2))
  if i:E.append((1<<(3*i))|(1<<(3*(i-1))))
 return 3*m,minimal(E)
modes=['base','struct','comp','comp:8','poly:8','poly:32','patch','patchfast']
def checks(n,es,results):
 g,T,states=oracle(n,es)
 for mode,p in results.items():
  if p is None:continue
  z,b=p
  assert all((pc(t)&1)==(b^bool(t&z)) for t in T),(mode,n,es,p)
  assert outcome(p,es)==bool(g),(mode,n,es,g,p)
 return states
def run():
 out={};tot=0
 for name in ('fixed27','holdout36','fresh36'):
  roots=list(read(name));children=[child(n,es,v) for n,es in roots for v in bits((1<<n)-1)]
  out[name]={}
  for key,data in [('root',roots),('child',children)]:
   counts=Counter();st={m:Counter() for m in modes};states=0
   for n,es in data:
    a={m:recognize(n,es,m,st[m]) for m in modes};states+=checks(n,es,a)
    for m in modes:
     if a[m] is not None:counts[m]+=1
   out[name][key]={'cases':len(data),'hits':{m:counts[m] for m in modes},'states':states,'work':st}
   tot+=states
 out['states']=tot
 fam=[]
 for m in range(2,8):
  n,es=family(m);a={s:recognize(n,es,s) for s in modes};sc=checks(n,es,a);assert a['base'] is None and a['struct']==(0,m%2)
  fam.append([m,sc])
 out['triangle_chain']=fam
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
