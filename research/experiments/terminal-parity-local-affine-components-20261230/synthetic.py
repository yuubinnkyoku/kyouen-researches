"""Bounded comparison on solved abstract glued tile family; not a geometric board."""
from functools import lru_cache
from time import perf_counter
from statistics import median
import json
from extra import glued
from verify import bits
from certificate import make,check
def raw(n,es,cap):
 full=(1<<n)-1;inc={v:[x^v for x in es if v&x] for v in bits(full)};opened=0
 @lru_cache(None)
 def win(s):
  nonlocal opened
  if opened>=cap:raise OverflowError
  opened+=1
  for v in bits(full^s):
   if not any(s&z==z for z in inc[v]) and not win(s|v):return True
  return False
 try:value=win(0)
 except OverflowError:value=None
 win.cache_clear();return value,opened
def batch():
 out=[]
 for m in [1,2,3,4,8,12]:
  n,es=glued(m);times=[[],[]];res=None
  for rep in range(3 if m<=4 else 1):
   for mode in ((0,1) if rep%2==0 else (1,0)):
    if mode==0 and m>4:continue
    t=perf_counter()
    if mode==0:
     res=raw(n,es,30000);assert res[0] in [False,None]
    else:
     cert=make(n,es);assert cert and not check(n,es,cert)
    times[mode].append(perf_counter()-t)
  out.append(dict(m=m,n=n,raw=res,raw_times=times[0],certificate_rows=len(cert['rows']),certificate_gen_check_times=times[1]))
 return out
if __name__=='__main__':print(json.dumps(batch(),indent=2))
