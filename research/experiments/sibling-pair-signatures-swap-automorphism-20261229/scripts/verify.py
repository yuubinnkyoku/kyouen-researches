from collections import defaultdict,Counter
from itertools import combinations
from math import gcd
from time import perf_counter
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

def reps(n,S,V):
 maps=[]
 for i in range(8):
  m=[]
  for v in range(n*n):
   x,y=v%n,v//n
   if i>=4:x=n-1-x
   for _ in range(i%4):x,y=n-1-y,x
   m.append(n*y+x)
  if {m[v] for v in S}==set(S):maps.append(m)
 return [v for v in V if v==min(m[v] for m in maps)]

def pair_screen(H,R):
 V,E=H;P=[e for e in E if len(e)==2];N={v:set() for v in V};T={v:[] for v in V}
 for u,v in P:N[u].add(v);N[v].add(u)
 for e in E:
  if len(e)==3:
   for v in e:T[v].append(tuple(u for u in e if u!=v))
 G=defaultdict(list);info={}
 for v in R:
  ban=N[v]|{v};W=tuple(u for u in V if u not in ban)
  Q={e for e in P if not set(e)&ban};Q.update(e for e in T[v] if not set(e)&ban)
  D=Counter(u for e in Q for u in e);G[(len(W),len(Q),tuple(sorted(D[u] for u in W)))].append(v);info[v]=(W,Q)
 return G,info

def degrees(H):
 D={v:[0,0,0] for v in H[0]}
 for e in H[1]:
  for v in e:D[v][len(e)-2]+=1
 return {v:tuple(c) for v,c in D.items()}

def certify(A,B):
 def colors(X,Y):
  ids={}
  def relabel(a):return {v:ids.setdefault(c,len(ids)) for v,c in a.items()}
  return relabel(X),relabel(Y)
 def refine(H,c):
  D={v:[] for v in H[0]}
  for e in H[1]:
   s=tuple(sorted(c[v] for v in e))
   for v in e:D[v].append(s)
  return {v:(c[v],tuple(sorted(d))) for v,d in D.items()}
 a,b=colors(degrees(A),degrees(B))
 for _ in range(5):
  if Counter(a.values())!=Counter(b.values()):return 'refine_reject',None
  old=len(set(a.values()));a,b=colors(refine(A,a),refine(B,b))
  if Counter(a.values())!=Counter(b.values()):return 'refine_reject',None
  if len(set(a.values()))==old:break
 bins=defaultdict(list)
 for v in reversed(B[0]):bins[b[v]].append(v)
 M={v:bins[a[v]].pop() for v in A[0]}
 if {tuple(sorted(M[v] for v in e)) for e in A[1]}==set(B[1]):return 'yes',M
 return 'unresolved',None

def swap_space(H,groups):
 V,E=H;assert sorted(v for vs in groups for v in vs)==list(V);assert all(1<=len(vs)<=2 for vs in groups)
 pairs=[tuple(vs) for vs in groups if len(vs)==2];k=len(pairs)
 orbit={v:i for i,vs in enumerate(groups) for v in vs};bit={v:(j,b) for j,vs in enumerate(pairs) for b,v in enumerate(vs)};profiles=defaultdict(set)
 for e in E:
  p=tuple(sorted(orbit[v] for v in e));singles=sorted(bit[v] for v in e if v in bit and p.count(orbit[v])==1)
  ids=tuple(j for j,b in singles);pattern=sum(b<<i for i,(j,b) in enumerate(singles));profiles[(p,ids)].add(pattern)
 basis={};equations=0
 for (p,ids),B in profiles.items():
  L=[t for t in range(1<<len(ids)) if {b^t for b in B}==B]
  for a in range(1,1<<len(ids)):
   if any((a&t).bit_count()%2 for t in L):continue
   row=sum(1<<j for i,j in enumerate(ids) if a>>i&1);equations+=1
   while row:
    pivot=row.bit_length()-1
    if pivot in basis:row^=basis[pivot]
    else:basis[pivot]=row;break
 generators=[]
 for f in range(k):
  if f in basis:continue
  x=1<<f
  for p,row in sorted(basis.items()):
   if (x&row).bit_count()%2:x^=1<<p
  generators.append(x)
 def permutation(x):
  m={v:v for v in V}
  for j,(v,w) in enumerate(pairs):
   if x>>j&1:m[v]=w;m[w]=v
  return m
 for x in generators:
  m=permutation(x);assert {tuple(sorted(m[v] for v in e)) for e in E}==set(E)
 return dict(pair_count=k,profile_count=len(profiles),equations=equations,rank=len(basis),dimension=len(generators),generators=[hex(x) for x in generators]),pairs,generators,permutation

def audit(n,E,S):
 H=residual(tuple(range(n*n)),E,S);R=reps(n,S,H[0]);t=perf_counter();G,info=pair_screen(H,R);ms=1000*(perf_counter()-t);t=perf_counter();checks=Counter();merges=[]
 for vs in G.values():
  if len(vs)<2:continue
  kept=[]
  for v in vs:
   A=residual(*H,[v]);assert A[0]==info[v][0] and {e for e in A[1] if len(e)==2}==info[v][1]
   for u,B in kept:
    result,M=certify(A,B);checks[result]+=1
    if M is not None:merges.append([v,u,sorted(M.items())]);break
   else:kept.append((v,A))
 return dict(S=S,legal=len(H[0]),ranks=[sum(len(e)==r for e in H[1]) for r in range(2,5)],d4_reps=len(R),pair_buckets=len(G),ambiguous_moves=sum(len(v) for v in G.values() if len(v)>1),checks=dict(checks),merges=merges,screen_ms=round(ms,2),exact_ms=round(1000*(perf_counter()-t),2))

def main():
 E=board(11);assert len(E)==95670;hard=[[60,27],[0,12,20,60,93],[10,12,20,26,60,93],[0,12,20,60]]
 rows=[audit(11,E,S) for S in hard+[[60],[]]];autos=[]
 for S in hard:
  H=residual(tuple(range(121)),E,S);G,_=pair_screen(H,H[0]);groups=sorted((sorted(vs) for vs in G.values()),key=lambda vs:vs[0]);a,p,x,m=swap_space(H,groups);a.update(S=S,legal=len(H[0]));autos.append(a)
  if S==[60,27]:
   assert a['dimension']==1 and a['pair_count']==55;ref=m(x[0]);assert all(ref[v]==(v//11)*11+10-v%11 for v in H[0]);F=[set(e) for e in H[1]];fixed={v for v in H[0] if ref[v]==v};assert {69,73,115} in F;assert not any(e<={115,69} or e<={69,73} for e in F);assert not any(e<={115} for e in F if e<=fixed)
  else:assert a['dimension']==0
 E5=board(5);H=(tuple(range(25)),E5);S=[];small=[]
 while H[0]:
  v=H[0][len(H[0])//2];S.append(v);H=residual(*H,[v]);
  if len(S)>=3:small.append(audit(5,E5,S.copy()))
 rng=random.Random(9054);checked=0
 for k in range(1,6):
  groups=[[2*j,2*j+1] for j in range(k)]+[[2*k]];V=tuple(range(2*k+1));candidates=[e for r in range(2,5) for e in combinations(V,r)]
  for _ in range(100):
   E0=[e for e in candidates if rng.random()<.1];E=tuple(e for e in E0 if not any(len(f)<len(e) and set(f)<set(e) for f in E0));_,_,gens,m=swap_space((V,E),groups);valid=[]
   for x in range(1<<k):
    p=m(x)
    if {tuple(sorted(p[v] for v in e)) for e in E}==set(E):valid.append(x)
   span={0}
   for x in gens:span|={y^x for y in span}
   assert span==set(valid);checked+=1
 print(json.dumps(dict(edges11=95670,sibling_audit=rows,automorphisms=autos,small=small,random_cases=checked),indent=2))
if __name__=='__main__':main()
