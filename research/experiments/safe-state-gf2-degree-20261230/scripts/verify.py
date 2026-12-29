from collections import defaultdict,Counter
from itertools import combinations
from math import gcd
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

def encode(H):
 V,E=H;idx={v:i for i,v in enumerate(V)};return V,idx,[sum(1<<idx[v] for v in e) for e in E]

def outcome_poly(H):
 V,idx,F=encode(H);n=len(V);assert n<=16
 safe=bytearray([1])*(1<<n)
 for e in F:
  rem=((1<<n)-1)^e;sub=rem
  while True:
   safe[e|sub]=0
   if not sub:break
   sub=(sub-1)&rem
 L=bytearray(1<<n);states=[]
 for S in range((1<<n)-1,-1,-1):
  if not safe[S]:continue
  states.append(S);L[S]=1
  for j in range(n):
   if not S>>j&1 and L[S|1<<j]:
    assert safe[S|1<<j];L[S]=0;break
 a=L[:]
 for j in range(n):
  for S in states:
   if S>>j&1:a[S]^=a[S^(1<<j)]
 reconstructed=a[:]
 for j in reversed(range(n)):
  for S in states:
   if S>>j&1:reconstructed[S]^=reconstructed[S^(1<<j)]
 assert reconstructed==L
 coeffs=[S for S in states if a[S]];degree=max((S.bit_count() for S in coeffs),default=-1)
 W=min((S for S in coeffs if S.bit_count()==degree),default=0);sub=W;pcount=0
 while True:
  assert safe[sub];pcount+=L[sub]
  if not sub:break
  sub=(sub-1)&W
 if degree>=0:assert pcount%2==1
 return dict(legal=n,edges=len(F),safe_states=len(states),losing_states=sum(L),degree=degree,coeff_count=len(coeffs),W=[v for i,v in enumerate(V) if W>>i&1],W_losing_faces=pcount,root_losing=L[0],degree_hist=dict(sorted(Counter(S.bit_count() for S in coeffs).items())))

def witness(H,W):
 V,idx,F=encode(H);assert len(V)<=30;wm=sum(1<<idx[v] for v in W);allbits=(1<<len(V))-1
 def safe(S):return not any(S&e==e for e in F)
 assert safe(wm)
 @lru_cache(None)
 def sg(S):
  if sg.cache_info().misses>10000:raise RuntimeError('state cap exceeded')
  vals=set();rem=allbits^S
  while rem:
   b=rem&-rem;rem^=b
   if safe(S|b):vals.add(sg(S|b))
  return next(i for i in range(len(vals)+1) if i not in vals)
 p=0;sub=wm
 while True:
  p+=sg(sub)==0
  if not sub:break
  sub=(sub-1)&wm
 return p,sg.cache_info().currsize

def main():
 E=board(11);assert len(E)==95670
 examples=[([60,27],[3,41,64,93,34,23,74,76,11],3,[1,29,48,90,110,112],(477,231,16,8727,29)),([0,12,20,60,93],[49,73,101,117,56,55,112],73,[3,8,17,34,76,95],(513,282,16,1684,21)),([10,12,20,26,60,93],[68,27,106,2,9],106,[42,58,83,88,107,111],(621,310,18,1846,19))]
 rows=[]
 for root,U,remove,W,expected in examples:
  H0=residual(tuple(range(121)),E,root);A=residual(*H0,U);U2=[u for u in U if u!=remove];B=residual(*H0,U2)
  p=outcome_poly(A);old,nold=witness(A,W);new,nnew=witness(B,W)
  assert p['degree']==6 and p['W']==W and p['W_losing_faces']==old==19
  assert (nold,p['coeff_count'],new,nnew,len(B[0]))==expected and new%2==0
  rows.append(dict(root=root,U=U,U2=U2,W=W,poly_old=p,old_faces=old,new_faces=new,new_legal=len(B[0]),old_sg_states=nold,new_sg_states=nnew,degree_lower_bound=7,support_lower_bound=p['coeff_count']))
 stars=[]
 for m in range(1,15):
  a=outcome_poly((tuple(range(m+1)),tuple((0,v) for v in range(1,m+1))))
  assert a['degree']==(m if m%2==0 else 1) and a['safe_states']==2**m+1 and a['coeff_count']==(2**m-m if m%2==0 else m+1)
  stars.append(dict(leaves=m,degree=a['degree'],safe=a['safe_states'],coefficients=a['coeff_count']))
 print(json.dumps(dict(edges11=95670,hard=rows,stars=stars),indent=2))
if __name__=='__main__':main()
