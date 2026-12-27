import subprocess,sys,time,json,os
from pathlib import Path
HERE=Path('scratch/c5-sieve-round39').resolve()
outdir=HERE/'sat_results'; outdir.mkdir(exist_ok=True)
# tag,name,seed,timeout
plan=[
 ('cadical195_s0','cadical195','default',220),
 ('cadical195_s17','cadical195','17',220),
 ('cadical300_s1','cadical300','1',220),
 ('glucose42_s2','glucose42','2',220),
 ('maplesat_s3','maplesat','default',220),
 ('maplechrono_s4','maplechrono','default',220),
 ('mergesat3_s5','mergesat3','default',220),
 ('cadical153_s6','cadical153','6',220),
 ('minisat22_s7','minisat22','default',220),
 ('glucose4_s8','glucose4','8',220),
 ('maplecm_s9','maplecm','default',220),
 ('lingeling_s10','lingeling','default',220),
 ('cadical103_s11','cadical103','default',220),
]
procs=[]
for tag,name,seed,to in plan:
 log=open(outdir/f'{tag}.log','w',encoding='utf-8')
 p=subprocess.Popen([sys.executable,str(HERE/'sat_worker.py'),tag,name,str(seed),str(outdir)],stdout=log,stderr=subprocess.STDOUT)
 procs.append([tag,name,seed,to,p,log,time.time()])
print('launched',len(procs),flush=True)
while procs:
 now=time.time()
 for row in procs[:]:
  tag,name,seed,to,p,log,t0=row
  rc=p.poll()
  if rc is not None:
   log.close(); print('DONE',tag,'rc',rc,'wall',round(now-t0,1),(outdir/f'{tag}.json').exists(),flush=True); procs.remove(row)
  elif now-t0>to:
   p.kill(); p.wait(); log.close(); print('TIMEOUT',tag,'wall',round(now-t0,1),flush=True); procs.remove(row)
 if procs: time.sleep(2)
print('ALLDONE',flush=True)
