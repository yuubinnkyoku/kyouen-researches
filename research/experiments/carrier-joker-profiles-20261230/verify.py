#!/usr/bin/env python3
"""One generalized carrier plus one off-carrier joker, stdlib exact audit."""
from itertools import combinations, product
from functools import lru_cache
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib, math, json, sys
def mex(L):
 a=0
 while a in L:a+=1
 return a
def bits(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x^=b
def fast(n,r,B,D,J,joker=True):
 # B,J lists of symmetric open-neighborhood bitsets, D joker-compatible vertices.
 # Only legal states are read. J is induced on D.
 M={};P={}
 for i in range(n):
  for j in bits(B[i]&~((1<<(i+1))-1)):
   if r<2:continue
   strong=bool(J[i]>>j&1)
   t=(B[i]&B[j]).bit_count() if r>=3 else 0
   s=(J[i]&J[j]).bit_count() if strong and r>=3 else 0
   if strong:P[i,j]=int(s>0)
   opts=set()
   if strong:opts.add(P[i,j])
   if s:opts.add(1)
   if t>s:opts.add(0)
   M[i,j]=mex(opts)
 A=[];Z=[]
 for i in range(n):
  post=mex({P[min(i,j),max(i,j)] for j in bits(J[i])} if r>=2 else set())
  opts={M[min(i,j),max(i,j)] for j in bits(B[i])} if r>=2 else set()
  if D>>i&1:opts.add(post);Z.append(post)
  A.append(mex(opts))
 after=mex(set(Z)) if r else 0
 child=(A if r else [])+([after] if joker else [])
 return mex(set(child)),child
def raw(n,E):
 @lru_cache(None)
 def g(s):
  return mex({g(s|1<<i) for i in range(n) if not s>>i&1 and not any(e&(s|1<<i)==e for e in E)})
 return g
def abstract():
 counts=Counter()
 for n in range(1,5):
  pairs=list(combinations(range(n),2))
  for labels in product(range(3),repeat=len(pairs)):
   for D in range(1<<n):
    B=[0]*n;J=[0]*n;E=[]
    for (i,j),v in zip(pairs,labels):
     if v:
      B[i]|=1<<j;B[j]|=1<<i
     else:E.append(1<<i|1<<j)
     if v==2 and D>>i&1 and D>>j&1:
      J[i]|=1<<j;J[j]|=1<<i
     elif v:E.append(1<<n|1<<i|1<<j)
    E+= [(1<<n)|(1<<i) for i in range(n) if not D>>i&1]
    for r in (1,2,3):
     H=E+[sum(1<<i for i in t) for t in combinations(range(n),r+1)]
     g=raw(n+1,H);v,children=fast(n,r,B,D,J)
     assert v==g(0) and all(x==g(1<<i) for i,x in enumerate(children))
     counts[str(r)]+=1
 return dict(counts)
def lift(p):
 x,y=p;return x,y,x*x+y*y
def circle(a,b,c):
 x,y,z=lift(a);bx,by,bz=lift(b);cx,cy,cz=lift(c)
 u,v,w=bx-x,by-y,bz-z;h,j,k=cx-x,cy-y,cz-z
 A,B,C=v*k-w*j,w*h-u*k,u*j-v*h
 assert (A,B,C)!=(0,0,0)
 return A,B,C,-(A*x+B*y+C*z)
def on(H,p):
 a,b,c,d=H;x,y,z=lift(p);return a*x+b*y+c*z+d==0
def carrier(V):
 # first four contain at least 3 on any qualifying carrier, if n>=4
 for ids in combinations(range(min(4,len(V))),3):
  H=circle(*(V[i] for i in ids));inds=[i for i,p in enumerate(V) if on(H,p)]
  if len(inds)>=len(V)-1:return H,inds
 return None
def audit_frozen(path):
 data=Path(path).read_bytes();rows=sum(json.loads(data)['suites'],[])
 pts=[(i%7,i//7) for i in range(49)]
 geom_by_v=[[] for _ in pts]
 for i,j,k,l in combinations(range(49),4):
  if on(circle(pts[i],pts[j],pts[k]),pts[l]):
   e=1<<i|1<<j|1<<k|1<<l
   for v in (i,j,k,l):geom_by_v[v].append(e)
 def legal(s,v):return not any(e&(s|1<<v)==e for e in geom_by_v[v])
 cnt=Counter();w=[]
 for rid,row in enumerate(rows):
  P=row['prefix'];L=row['live'];E=row['edges'];n=len(L);g=raw(n,E)
  for q in [-1,*range(n)]:
   selected=P+([] if q<0 else [L[q]]);s=sum(1<<x for x in selected)
   V=[i for i in L if i not in selected and legal(s,i)]
   if len(V)<5:continue
   typ='root' if q==-1 else 'first_child';cnt[typ+'_tested_ge5']+=1
   C=carrier([pts[v] for v in V])
   if not C:continue
   H,I=C;line=[V[i] for i in I];zz=[x for x in V if x not in line];N=len(line);z=zz[0] if zz else None
   r=3-sum(on(H,pts[x]) for x in selected);assert r>0
   B=[0]*N;J=[0]*N;D=0
   for i,v in enumerate(line):
    if z is not None and legal(s|1<<z,v):D|=1<<i
   for i,j in combinations(range(N),2):
    if legal(s|1<<line[i],line[j]):B[i]|=1<<j;B[j]|=1<<i
    if D>>i&1 and D>>j&1 and legal(s|1<<z|1<<line[i],line[j]):J[i]|=1<<j;J[j]|=1<<i
   val,children=fast(N,r,B,D,J,z is not None);start=0 if q<0 else 1<<q
   assert val==g(start) and all(c==g(start|1<<L.index(v)) for v,c in zip(line+zz,children))
   cnt[typ+'_certified']+=1;cnt[f'live_{len(V)}']+=1
   w.append([rid,q,len(V),r,len(zz),val])
 return dict(sha256=hashlib.sha256(data).hexdigest(),counts=dict(cnt),hits=w)
def realize(n,tags):
 # Unit circle rational param; C contains no anchor by construction; all individually joker compatible.
 V=[(F(1-i*i,1+i*i),F(2*i,1+i*i)) for i in range(1,n+1)]
 z=(F(10),F(31));pts=V+[z];targets=[];forbid=[]
 C=circle(*V[:3]);pairs=list(combinations(range(n),2))
 for (i,j),tag in zip(pairs,tags):
  if tag==2:continue
  if tag==1:H=circle(V[i],V[j],z)
  else:
   a,b=V[i];x,y=V[j];H=(b-y,x-a,0,a*y-x*b)
   assert not on(H,z)
  targets.append((i,j,tag,H))
 for i,j,tag,H in targets:
  anchors=[]
  for _ in range(2 if tag==0 else 1):
   for k in range(1,10000):
    x,y=V[i];a,b,c,d=H
    if not c:v=(x+k*(V[j][0]-x),y+k*(V[j][1]-y))
    else:
     t=-(a+b*k+2*c*(x+y*k))/(c*(1+k*k));v=x+t,y+k*t
    if v in pts or on(C,v) or any(on(T,v) for u,w,t,T in targets if (u,w)!=(i,j)):continue
    desired={i,j,*([n] if tag==1 else []),*anchors}
    bad=[q for q in combinations(range(len(pts)),3) if on(circle(*(pts[x] for x in q)),v) and set(q)!=desired]
    if not bad:break
   else:raise AssertionError('rational search')
   anchors.append(len(pts));pts.append(v)
  forbid.append(tuple(sorted((i,j,*([n] if tag==1 else []),*anchors))))
 factor=math.lcm(*(r.denominator for p in pts for r in p))
 coords=[tuple(int(x*factor) for x in p) for p in pts]
 expected=set(combinations(range(n),4))|set(forbid)
 found={q for q in combinations(range(len(pts)),4) if on(circle(*(coords[x] for x in q[:3])),coords[q[3]])}
 assert expected==found
 return dict(n=n,tags=list(tags),board=len(coords),quadruples=math.comb(len(coords),4),forbidden=len(found),coordinate_bits=max(abs(x).bit_length() for p in coords for x in p),integer_coords=coords)
def bmm_test():
 from random import Random
 rng=Random(4903);checks=0
 for m in range(1,5):
  for _ in range(20):
   A=[[rng.randrange(2) for _ in range(m)] for _ in range(m)]
   B=[[rng.randrange(2) for _ in range(m)] for _ in range(m)]
   n=3*m; E=[sum(1<<v for v in q) for q in combinations(range(n),4)]
   edges=[]
   for i,j in combinations(range(n),2):
    g,h=i//m,j//m;u,v=i%m,j%m
    if not ((g,h)==(0,2) or ((g,h)==(0,1) and A[u][v]) or ((g,h)==(1,2) and B[u][v])):E.append((1<<i)|(1<<j))
    else:edges.append((i,j))
   rawg=raw(n,E)
   for u in range(m):
    for w in range(m):
     assert rawg((1<<u)|(1<<(2*m+w)))==int(any(A[u][k] and B[k][w] for k in range(m)));checks+=1
   adj=[0]*n
   for i,j in edges:adj[i]|=1<<j;adj[j]|=1<<i
   v,moves=fast(n,3,adj,0,[0]*n,False)
   assert v==rawg(0) and all(val==rawg(1<<i) for i,val in enumerate(moves))
 return dict(pairs=checks,roots=80)
if __name__=='__main__':
 h=sys.argv[1]
 print(json.dumps(dict(abstract=abstract(),boolean_product=bmm_test(),frozen=audit_frozen(h),realizations=[realize(5,t) for t in ([0,1,2,2,0,1,1,0,2,2],[1]*10,[0]*10)]),indent=2))
