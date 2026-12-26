import time,itertools,random
from pysat.formula import WCNF
from pysat.examples.rc2 import RC2
t=time.time(); w=WCNF(); random.seed(1)
for i in range(4000):
    vs=random.sample(range(1,21),4)
    w.append([v if random.getrandbits(1) else -v for v in vs], weight=random.choice([1,2]))
print('built',time.time()-t,flush=True)
r=RC2(w, solver='cadical195', verbose=1)
print('init',time.time()-t,flush=True)
m=r.compute(expect_interrupt=True)
print('computed',time.time()-t,'cost',r.cost, m is not None,flush=True)
