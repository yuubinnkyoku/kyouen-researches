from pathlib import Path
import sys
from functools import cache
d={}
for line in Path(sys.argv[1]).read_text().splitlines():
 a,b,c,v=map(int,line.split())
 assert (a,b,c) not in d
 d[a,b,c]=v
seen=set()
for a,path in enumerate(['fixed27.txt','holdout36.txt','fresh36.txt','new36.txt'],1):
 lines=Path(path).read_text().splitlines()
 assert int(lines[0])==len(lines)-1
 count=arcs=0
 for b,line in enumerate(lines[1:]):
  group,n,m,*edges=map(int,line.split())
  assert len(edges)==m
  @cache
  def sg(s):
   global count,arcs
   assert all((s&e)!=e for e in edges)
   opt=set()
   for i in range(n):
    t=s|(1<<i)
    if t==s or any(t&e==e for e in edges):continue
    arcs+=1;opt.add(sg(t))
   val=next(k for k in range(n+1) if k not in opt)
   assert d[a,b,s]==val,(path,b,s,val,d.get((a,b,s)))
   seen.add((a,b,s));count+=1
   return val
  sg(0);sg.cache_clear()
 print(path,count,arcs)
assert seen==d.keys()
print("all independent exact states",len(seen))
