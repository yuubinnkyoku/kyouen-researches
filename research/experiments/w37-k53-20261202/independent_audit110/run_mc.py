import sys, time, json, numpy as np
from wk import W3
from mc import find_mc, find_partition_mc

MODE, q, arg, iters = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
t0 = time.time()
G = W3(q)
if MODE == "ovoid":
    sol, cost = find_mc(G, arg, iters=iters, seed=seed, verbose=True)
    tag = f"mcov_q{q}_m{arg}_s{seed}"
else:
    sol, cost = find_partition_mc(G, arg, 4, iters=iters, seed=seed, verbose=True)
    tag = f"mcpart_q{q}_b{arg}_s{seed}"
if sol is not None:
    np.save(tag + ".npy", sol)
print(json.dumps({"tag": tag, "found": sol is not None, "cost": int(cost),
                  "secs": round(time.time() - t0, 1)}))
