#!/usr/bin/env python3
"""Bounded-depth local comparability gate and independent original-label mex."""
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json,hashlib,sys
def bits(m):
 while m:
  b=m&-m;yield b;m^=b
def mex(a):
 g=0
 while g in a:g+=1
 return g

def orient(adj):
 # Python reproduction of K8081 implication-class certificate search.
 # Accept only after checking all original edges AND transitivity.
 n=len(adj);rem=adj[:];out=[0]*n
 while any(rem):
  i=next(i for i in range(n) if rem[i]);j=(rem[i]&-rem[i]).bit_length()-1
  rule=[0]*n;todo=[(i,j)]
  while todo:
   i,j=todo.pop()
   if rule[i]>>j&1:continue
   if rule[j]>>i&1:return None
   rule[i]|=1<<j
   for k in bits(rem[i]&~(rem[j]|(1<<j))):todo.append((i,k.bit_length()-1))
   for k in bits(rem[j]&~(rem[i]|(1<<i))):todo.append((k.bit_length()-1,j))
  for i,ri in enumerate(rule):
   out[i]|=ri
   rem[i]&=~ri
   for k in bits(ri):
    j=k.bit_length()-1;rem[j]&=~(1<<i)
 for i in range(n):
  if out[i]>>i&1:return None
  incoming=sum(1<<j for j in range(n) if out[j]>>i&1)
  if out[i]&incoming or (out[i]|incoming)!=adj[i]:return None
  for b in bits(out[i]):
   if out[b.bit_length()-1]&~out[i]:return None
 return out

def interval_sg(out):
 n=len(out)
 # Topological order by transitive indegree. Virtual 0 and n+1 are bottom/top.
 q=sorted(range(n),key=lambda i:sum(bool(r>>i&1) for r in out))
 C=[0]*(n+2);C[0]=((1<<(n+2))-1)^1
 for i,u in enumerate(q,1):
  C[i]=(1<<(n+1))|sum(1<<j for j,v in enumerate(q,1) if out[u]>>v&1)
  assert C[i]&((1<<(i+1))-1)==0
 g=[[0]*(n+2) for _ in C]
 for length in range(1,n+2):
  for a in range(n+2-length):
   b=a+length
   g[a][b]=mex({g[a][j]^g[j][b] for j in range(a+1,b) if C[a]>>j&1 and C[j]>>b&1})
 return g[0][n+1]
def leaf(v,e):
 # v is explicit playable mask, e inclusion-minimal residual forbidden edges.
 if any(x.bit_count()>2 for x in e):return None
 if not e:return v.bit_count()&1
 q=list(bits(v));index={a:i for i,a in enumerate(q)}
 n=len(q);adj=[((1<<n)-1)^(1<<i) for i in range(n)]
 for x in e:
  a,b=bits(x);i,j=index[a],index[b]
  adj[i]&=~(1<<j);adj[j]&=~(1<<i)
 out=orient(adj)
 return None if out is None else interval_sg(out)
def analyze(n,E):
 E=tuple(E);U=(1<<n)-1
 @lru_cache(None)
 def oracle(s):
  return mex({oracle(s|b) for b in bits(U^s) if all(e&(s|b)!=e for e in E)})
 oracle(0)
 @lru_cache(None)
 def residual(s):
  D={e&~s for e in E};assert 0 not in D
  B=0
  for e in D:
   if e.bit_count()==1:B|=e
  v=U&~(B|s);C=[]
  for e in sorted(D,key=lambda x:(x.bit_count(),x)):
   if e&B==0 and all(e&f!=f for f in C):C.append(e)
  return v,tuple(C)
 @lru_cache(None)
 def sg(s,d):
  v,e=residual(s);x=leaf(v,e)
  if x is not None:return x
  if d==0:return None
  vals=[]
  for b in bits(v):
   z=sg(s|b,d-1)
   if z is None:return None
   vals.append(z)
  return mex(set(vals))
 @lru_cache(None)
 def win(s,d):
  # Three-valued, fail-closed (None=UNKNOWN). Nonzero full SG iff N.
  z=sg(s,0)
  if z is not None:return bool(z)
  if d==0:return None
  unknown=False
  for b in bits(residual(s)[0]):
   z=win(s|b,d-1)
   if z is False:return True
   if z is None:unknown=True
  return None if unknown else False
 stats={k:[Counter() for _ in range(3)] for k in ('root','root_children','all','large_all')}
 for s in range(1<<n):
  if any(s&e==e for e in E):continue
  raw=oracle(s);v,e=residual(s)
  assert v==sum(b for b in bits(U^s) if all((s|b)&f!=f for f in E))
  cats=['all']
  if s==0:cats.append('root')
  if s.bit_count()<=1:cats.append('root_children')
  if v.bit_count()>=6:cats.append('large_all')
  for d in range(3):
   g=sg(s,d);w=win(s,d)
   assert g is None or g==raw
   assert w is None or w==bool(raw)
   for k in cats:
    a=stats[k][d]
    a.update(queries=1,sg=int(g is not None),pn=int(w is not None),
      higher=int(any(x.bit_count()>2 for x in e)),
      higherSG=int(g is not None and any(x.bit_count()>2 for x in e)),
      higherPN=int(w is not None and any(x.bit_count()>2 for x in e)))
 return stats,oracle.cache_info().currsize
def cycle(n):
 return tuple(sorted((1<<i)|(1<<((i+1)%n)) for i in range(n)))
def circular_gap_sg(L,arcs):
    """Proper directed closed arcs on a circle. l==r is a point, not a full arc."""
    ends=sorted(set(x for a in arcs for x in a));G={}
    def length(a,b):return (b-a)%L or L
    for a,b in sorted(((a,b) for a in ends for b in ends),key=lambda ab:length(*ab)):
        d=length(a,b);opt=set()
        for l,r in arcs:
            dl=(l-a)%L;dr=dl+(r-l)%L
            if 0<dl and dr<d:
                assert length(a,l)<d and length(r,b)<d
                opt.add(G[a,l]^G[r,b])
        G[a,b]=mex(opt)
    return mex({G[r,l] for l,r in arcs}),G
def circular_audit():
    # Independent pair overlap by explicit integer-coordinate occupancy; integer endpoints
    # ensure any continuous arc overlap contains an integer point including shared endpoints.
    from random import Random
    from itertools import combinations
    rng=Random(4220261230);checked=0;arcschecked=0;cases=0
    for n in range(1,11):
        for j in range(40):
            L=17
            arcs=[(rng.randrange(L),rng.randrange(L)) for _ in range(n)]
            masks=[sum(1<<((l+t)%L) for t in range((r-l)%L+1)) for l,r in arcs]
            E=[(1<<a)|(1<<b) for a,b in combinations(range(n),2) if masks[a]&masks[b]]
            U=(1<<n)-1
            @lru_cache(None)
            def raw(s):
                return mex({raw(s|b) for b in bits(U^s) if all((s|b)&e!=e for e in E)})
            g,G=circular_gap_sg(L,arcs);assert raw(0)==g
            cases+=1
            for s in range(1<<n):
                if any(s&e==e for e in E):continue
                checked+=1;arcschecked+=sum(1 for b in bits(U^s) if all((s|b)&e!=e for e in E))
                if not s:continue
                A=sorted(arcs[b.bit_length()-1] for b in bits(s));x=0
                for i,(_,r) in enumerate(A):x^=G[r,A[(i+1)%len(A)][0]]
                assert x==raw(s)
    return dict(seed=4220261230,instances=cases,safe=checked,arcs=arcschecked)

def cycle_family(n):
 E=cycle(n);allv=(1<<n)-1
 adjacent=[((1<<((i+1)%n))|(1<<((i-1)%n))) for i in range(n)]
 # A hand certificate for each child: surviving line of vertices after closed-neighborhood
 # deletion. Conflict is adjacency along a path. Nonconflict orientation is left-to-right.
 vals=[];heur=[]
 for x in range(n):
  order=[(x+j)%n for j in range(2,n-1)]
  out=[sum(1<<j for j in range(i+2,len(order))) for i in range(len(order))]
  vals.append(interval_sg(out))
  heuristic=leaf(allv&~((1<<x)|adjacent[x]),tuple(e for e in E if not e&((1<<x)|adjacent[x])))
  if heuristic is not None:assert heuristic==vals[-1]
  heur.append(heuristic is not None)
 # Independent count via path recurrence. Every independent set either excludes
 # distinguished point (path n-1) or includes it (path n-3).
 f=[1,2]
 for j in range(2,n):f.append(f[-1]+f[-2])
 circle_g,G=circular_gap_sg(2*n,[(2*i,(2*i+3)%(2*n)) for i in range(n)])
 assert circle_g==mex(set(vals))
 return dict(n=n,sg=circle_g,gap_table_entries=len(G),every_child_orientation=sum(heur),legal_sets=f[n-1]+f[n-3],
             root_direct=leaf(allv,E),bound="O(n^3) time, O(n^2) shared circular gap table")
def add(a,b):
 for k in a:
  for d in range(3):a[k][d].update(b[k][d])
def empty():
 return {k:[Counter() for _ in range(3)] for k in ('root','root_children','all','large_all')}
def main(paths):
 report={}
 for name,path in zip(('fixed27','holdout36'),paths):
  raw=Path(path).read_bytes();lines=raw.decode().splitlines();tot=empty();rows=[]
  for i,l in enumerate(lines[1:]):
   grp,n,m,*E=map(int,l.split());assert len(E)==m
   stats,count=analyze(n,E);add(tot,stats)
   rows.append(dict(i=i,suite=grp,n=n,raw=count,counts=stats))
  assert len(rows)==int(lines[0])
  report[name]=dict(sha256=hashlib.sha256(raw).hexdigest(),counts=tot,rows=rows)
 syn=empty();count=0
 def clutters(n):
  cand=[m for m in range(1<<n) if m.bit_count()>=2]
  def dfs(E,c):
   yield E
   for i,e in enumerate(c):
    yield from dfs(E+(e,),[f for f in c[i+1:] if (e&f) not in (e,f)])
  yield from dfs((),cand)
 for n in range(1,6):
  for E in clutters(n):
   a,_=analyze(n,E);add(syn,a);count+=1
 report['all_small']=dict(boards=count,counts=syn)
 report['circular_random_audit']=circular_audit()
 report['odd_cycles']=[]
 for n in [5,7,9,11,13,15,17,31,61]:
  c=cycle_family(n)
  assert c['root_direct'] is None
  if n<=17:
   a,k=analyze(n,cycle(n));assert k==c['legal_sets'] and a['root'][1]['sg']==1
   # Separate direct recursion on independent-set graph.
   @lru_cache(None)
   def raw(s):return mex({raw(s|b) for b in bits(((1<<n)-1)^s) if not any((s|b)&e==e for e in cycle(n))})
   assert raw(0)==c['sg']
  report['odd_cycles'].append(c)
 print(json.dumps(report,indent=2))
if __name__=='__main__':main(sys.argv[1:])
