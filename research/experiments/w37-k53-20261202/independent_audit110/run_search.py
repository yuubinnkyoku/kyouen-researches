import sys, time, json, numpy as np
from wk import W3
from search import find_m_ovoid, find_partition

MODE = sys.argv[1]
q = int(sys.argv[2])
arg = int(sys.argv[3])
iters = int(sys.argv[4])
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0

t0 = time.time()
G = W3(q)
if MODE == "ovoid":
    sol, cost = find_m_ovoid(G, arg, iters=iters, seed=seed, verbose=True)
    tag = f"ovoid_q{q}_m{arg}_s{seed}"
else:
    sol, cost = find_partition(G, arg, 4, iters=iters, seed=seed)
    tag = f"part4_q{q}_b{arg}_s{seed}"
ok = sol is not None
if ok:
    np.save(tag + ".npy", sol)
print(json.dumps({"tag": tag, "mode": MODE, "q": q, "arg": arg, "iters": iters,
                  "seed": seed, "found": bool(ok), "final_cost": int(cost),
                  "secs": round(time.time() - t0, 1)}))
