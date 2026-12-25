import time, random, threading, geom
from pysat.formula import CNF
from pysat.solvers import Solver
d=geom.data(); plines=d['plines']; cnf=CNF()
for p in range(400):
    ls=[l+1 for l in plines[p]]
    for i in range(8):
        for j in range(i+1,8):
            for k in range(j+1,8): cnf.append([-ls[i],-ls[j],-ls[k]])
    for omit in range(8): cnf.append([ls[i] for i in range(8) if i!=omit])
print('cnf',len(cnf.clauses),flush=True)
rng=random.Random(1)
for trial in range(3):
    ph=[rng.choice([-1,1])*(l+1) for l in range(400)]
    with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
        s.set_phases(ph)
        timer=threading.Timer(3.0,s.interrupt); timer.start()
        t=time.time(); ok=s.solve_limited(expect_interrupt=True); timer.cancel(); dt=time.time()-t
        print('trial',trial,'ok',ok,'dt',round(dt,2),flush=True)
        if ok:
            m=s.get_model(); S=[v-1 for v in m[:400] if v>0]; print('size',len(S),'verify',geom.check_cover(S)[0],flush=True)
