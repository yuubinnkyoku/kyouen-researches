import sys,time,statistics,json,pathlib,random
from core import Core,Graph,read,bits,mex
from functools import lru_cache
def indexedraw(n,E):
 A=(1<<n)-1;B=[[] for _ in range(n)]
 for e in E:
  for p in bits(e):B[p.bit_length()-1].append(e^p)
 @lru_cache(None)
 def g(s):
  return mex(g(s|p) for p in bits(A^s) if all(s&e!=e for e in B[p.bit_length()-1]))
 return g(0)
def run(directory, reps=3):
 out={};rng=random.Random(52839)
 for name in ('fixed27','holdout36','fresh36'):
  rows=list(read(pathlib.Path(directory)/(name+'.txt')))
  methods={'indexed_raw':lambda n,E:indexedraw(n,E),'implicit':lambda n,E:Core(n,E,False).at(0),'split':lambda n,E:Core(n,E,True).at(0),'hybrid':lambda n,E:(Graph if all(e.bit_count()==2 for e in E) else Core)(n,E,True).at(0)}
  tm={k:[] for k in methods};ref=None
  for _ in range(reps):
   keys=list(methods);rng.shuffle(keys)
   for key in keys:
    t=time.perf_counter();vals=[methods[key](n,E) for n,E in rows];elapsed=time.perf_counter()-t
    if ref is None:ref=vals
    assert vals==ref;tm[key].append(round(elapsed,5))
  out[name]=tm
 return out
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),indent=2))
