import sys, json, time
from audit_core2 import W3q
from sa_search import sa_m_ovoid
m=int(sys.argv[1]); seed=int(sys.argv[2]); iters=int(sys.argv[3])
w=W3q(7)
t=time.time()
best=(None,10**9)
for s in range(seed, seed+6):
    T,c=sa_m_ovoid(w,m,iters=iters,seed=s,T0=1.0,T1=0.01)
    if c<best[1]: best=(T,c)
    print('m',m,'runseed',s,'cost',c,'elapsed',round(time.time()-t,1),flush=True)
    if c==0: break
if best[1]==0:
    open('m%d_seed%d.txt'%(m,seed),'w').write(' '.join(map(str,best[0])))
    print('FOUND m=%d written'%m)
else:
    print('NOT FOUND m=%d best cost %d'%(m,best[1]))
