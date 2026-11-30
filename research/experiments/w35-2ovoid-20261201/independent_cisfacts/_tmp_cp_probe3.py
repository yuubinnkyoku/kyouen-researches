import time
from gq_generic import build_w3q, masks_from_gq
from stage2_search import cp_m_ovoid, valid_m

for q, m in ((2, 1), (2, 2), (3, 2), (3, 3)):
    gq = build_w3q(q); mk = masks_from_gq(gq)
    r = cp_m_ovoid(mk, m, time_cap=30.0, seed=0, max_sols=2)
    out = []
    for S in r["sets"]:
        ok, h = valid_m(mk, S, m)
        out.append((len(S), ok, sorted(set(h))))
    print(f"q={q} m={m}: sets={len(r['sets'])} nodes={r['nodes']} secs={r['seconds']} aborted={r['aborted']} -> {out}")

# count all solutions for q=2 m=1 with exhaustive search to compare with 6 known ovoids
r = cp_m_ovoid(mk, 1, time_cap=30.0, seed=0, max_sols=1000)
print("q=2 m=1 exhaustive count:", len(r["sets"]), "(expect 6), nodes", r["nodes"])
