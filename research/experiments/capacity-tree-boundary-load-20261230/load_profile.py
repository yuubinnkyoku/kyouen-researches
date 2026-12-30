from verify import Model, components, ones, idx, mex, xor, arm_formula
from functools import lru_cache
def packed(a):
 T,C,P=a.T,a.C,a.P
 @lru_cache(None)
 def dp(R,L):
  D=dict(L);Z={h for h in map(idx,ones(R)) if D.get(h,0)==C[h]-1};opt=set()
  for p in P:
   if p&~R:continue
   cut=0;d=D.copy()
   for b in ones(p):
    h=idx(b)
    if h in Z:cut|=b
    else:d[h]=d.get(h,0)+1
   assert cut
   opt.add(xor(dp(Q,tuple(sorted((h,i) for h,i in d.items() if Q>>h&1))) for Q in components(T,R&~cut)))
  return mex(opt)
 g=dp(a.full,());return g,dp.cache_info().currsize
def y(t):
 T=[0]*(3*t+1);P=[]
 for i in range(3):
  prev=0;p=1
  for j in range(t):
   h=1+i*t+j;T[prev]|=1<<h;T[h]|=1<<prev;p|=1<<h;P.extend([1<<h,p])
   if j:P.append(1<<h|1<<prev)
   prev=h
 a=Model(T,[2]+[1]*(3*t),P);g,k=packed(a);assert g==arm_formula(t);print(t,g,k,flush=True)
for t in (1,2,3,4,8,12,16,20):y(t)
if __name__=='__main__':
 from pathlib import Path
 import sys
 from verify import model,raw
 for f in sys.argv[1:]:
  original=load=cnt=primal_keys=0
  for line in Path(f).read_text().splitlines()[1:]:
   _,n,m,*E=map(int,line.split());a=model(n,E)
   if a is None:continue
   g,k=packed(a);assert g==a.value()==raw(n,E)(0);load+=k;original+=a.region.cache_info().currsize;cnt+=1
  print(f'roots={cnt} history_keys={original} load_keys={load}',flush=True)
