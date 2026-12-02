"""Step 2: exact f(A) = alpha(union of levels A) via 0/1 ILP.

Usage:  python step2_f_table.py <kmin> <kmax> [out.jon]
Prints one line per level-subset with the exact value, time, and (for the
largest ones) the witness independent set.
"""
import json
import sys
import time
import itertools
from lvl4lib import HGraph, alpha_levels, orbit_reps

kmin = int(sys.argv[1])
kmax = int(sys.argv[2])
outfile = sys.argv[3] if len(sys.argv) > 3 else None

H = HGraph(7)
q = H.q
cap_per_level = q + 1

rows = []
t_all = time.time()
for k in range(kmin, kmax + 1):
    subsets = list(itertools.combinations(H.levels, k))
    reps = orbit_reps(k, q)
    canon = set(reps.keys())
    for A in subsets:
        t0 = time.time()
        (val, chosen, status), keep = alpha_levels(H, A, time_limit=900.0)
        dt = time.time() - t0
        # independent verification of the witness in exact arithmetic
        ok = True
        if chosen is not None:
            for a in range(len(chosen)):
                for b in range(a + 1, len(chosen)):
                    if (keep and (H.adj[keep[chosen[b]]] >> keep[chosen[a]]) & 1):
                        ok = False
        is_rep = tuple(sorted(A)) in canon
        rows.append({"A": list(A), "k": k, "f": val, "cap": cap_per_level * k,
                     "deficit": cap_per_level * k - (val if val is not None else -1),
                     "is_orbit_rep": is_rep, "witness_ok": ok,
                     "seconds": round(dt, 2), "status": status})
        print(f"k={k} A={A} f={val} cap={cap_per_level*k} "
              f"deficit={cap_per_level*k - val} rep={is_rep} ok={ok} {dt:.1f}s",
              flush=True)
        if outfile:
            with open(outfile, "w") as f:
                json.dump({"graph": {"q": q, "n": H.n}, "rows": rows}, f, indent=1)

print(f"TOTAL {time.time()-t_all:.1f}s")
bysize = {}
for r in rows:
    bysize.setdefault(r["k"], set()).add(r["f"])
print("f-values by |A|:", {k: sorted(v) for k, v in bysize.items()})
