"""Sufficient bracket of bag models. Exact expansion and raw comparison, roots only."""
from verify import Model,ids,bits,comps,mex
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json,sys
def minimize(E):
 out=[]
 for e in sorted(set(E),key=lambda v:(v.bit_count(),v)):
  if all(e&f!=f for f in out):out.append(e)
 return set(out)
def pairbags(n,E):
 A=[sum(e^(1<<i) for e in E if e.bit_count()==2 and e>>i&1) for i in range(n)]
 def bron(R,P,X):
  if not(P|X):yield R;return
  u=max(ids(P|X),key=lambda i:(P&A[i]).bit_count())
  for b in list(bits(P&~A[u])):
   i=b.bit_length()-1
   yield from bron(R|b,P&A[i],X&A[i]);P^=b;X|=b
 return sorted(bron(0,(1<<n)-1,0))
def grouped(n,E,ext,rev,old=False):
 p=pairbags(n,E)
 bags=[(b,1) for b in p if old or b.bit_count()>1]
 higher=sorted([e for e in E if e.bit_count()>2],reverse=rev);eb=[]
 for e in higher:
  r=e.bit_count()
  if any(r==c+1 and e&~b==0 for b,c in eb):continue
  b=e
  if ext:
   for i in sorted(ids(((1<<n)-1)^e),reverse=rev):
    if all((z:=sum(S)|(1<<i)) in E or (ext==2 and any(f&z==f for f in E)) for S in combinations(bits(b),r-1)):b|=1<<i
  eb.append((b,r-1))
 bags.extend(eb)
 for i in range(n):
  if all(not(b>>i&1) for b,c in bags):bags.append((1<<i,1))
 bags.sort();M=len(bags);T=[0]*M;done={0};best=[((bags[0][0]&b).bit_count(),0) for b,c in bags]
 while len(done)<M:
  i=max((i for i in range(M) if i not in done),key=lambda i:(best[i][0],-i));j=best[i][1];T[i]|=1<<j;T[j]|=1<<i;done.add(i)
  for h in range(M):
   w=(bags[i][0]&bags[h][0]).bit_count()
   if h not in done and w>best[h][0]:best[h]=(w,i)
 F=[sum(1<<h for h,(b,c) in enumerate(bags) if b>>i&1) for i in range(n)]
 if any(list(comps(T,f))!=[f] for f in F):return None
 assert minimize(sum(s) for b,c in bags for s in combinations(bits(b),c+1))==E
 return Model(T,[c for b,c in bags],F)
def suite(fn):
 bs=Path(fn).read_bytes();lines=bs.decode().splitlines();assert len(lines)==1+int(lines[0]);rows=[]
 for i,l in enumerate(lines[1:]):
  _,n,m,*ee=map(int,l.split());E=set(ee);assert len(E)==m and minimize(E)==E
  @lru_cache(None)
  def brute(s):return mex(brute(s|b) for b in bits(((1<<n)-1)^s) if all((s|b)&e!=e for e in E))
  old=grouped(n,E,0,False,True);models=[]
  def legal(s):
   return all(s&e!=e for e in E)
  def compare(a):
   # DP root counter recorded before warming other lookup keys.
   sg=a.value();keys=a.dp.cache_info().currsize;ct=0
   for s in range(1<<n):
    original=legal(s)
    assert original==all(sum(1 for j in ids(s) if a.P[j]>>h&1)<=c for h,c in enumerate(a.C))
    if not original:continue
    assert a.value(s)==brute(s);ct+=1
   return dict(sg=sg,k=a.k,H=a.h.bit_count(),U=len(a.U),L=a.L,M=a.M,keys=keys,raw_safe=ct)
  oldmetrics=compare(old) if old else None
  for ext in (0,1,2):
   for rev in ((False,True) if ext else (False,)):
    a=grouped(n,E,ext,rev)
    if a:
     assert a.value()==brute(0)
     models.append(dict(method=[ext,rev],**compare(a)))
  if old:assert old.k==0 and old.value()==brute(0) and models
  rows.append(dict(i=i,n=n,old=bool(old),oldmetrics=oldmetrics,models=models))
 return dict(sha256=sha256(bs).hexdigest(),roots=len(rows),old=sum(r['old'] for r in rows),new_union=sum(bool(r['models']) for r in rows),any_unanchored=sum(any(a['k'] for a in r['models']) for r in rows),rows=[r for r in rows if r['models']])
if __name__=='__main__':
 assert len(sys.argv)==3
 print(json.dumps([suite(f) for f in sys.argv[1:]],indent=2))
