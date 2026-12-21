import time
from satcore import make_solver

for name in ("minisat22", "glucose4", "cadical153"):
    s, nv = make_solver([34, 145], name)
    t0 = time.time()
    r = s.solve()
    dt = time.time() - t0
    st = s.accum_stats()
    print(f"{name:12s} {r} {dt:7.2f}s conf={st.get('conflicts')}", flush=True)
    s.delete()
