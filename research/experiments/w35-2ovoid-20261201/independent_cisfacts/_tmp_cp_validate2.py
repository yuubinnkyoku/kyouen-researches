import time
from gq_generic import build_w3q, masks_from_gq
from stage2_search import cp_m_ovoid, valid_m, sa_m_ovoid

# exhaustive solution counts on small boards (known values: doily m=1 ->6, doily m=2 ->6,
# W(3,3) m=2 -> 432, W(3,3) m=3 -> 0)
for q, m, expect in ((2,1,6), (2,2,6), (3,2,432), (3,3,0)):
    mk = masks_from_gq(build_w3q(q))
    t=time.time()
    r = cp_m_ovoid(mk, m, time_cap=60.0, seed=0, max_sols=10**6)
    allok = all(valid_m(mk, S, m)[0] for S in r["sets"])
    sizes = sorted(set(len(S) for S in r["sets"]))
    print(f"q={q} m={m}: count={len(r['sets'])} expect={expect} sizes={sizes} nodes={r['nodes']} aborted={r['aborted']} all_valid={allok} secs={round(time.time()-t,3)}")
