import time
from gq_generic import build_w3q, masks_from_gq
from stage2_search import cp_m_ovoid, histogram, valid_m

# --- validation on small boards
for q, m in ((2, 1), (3, 2)):
    gq = build_w3q(q); mk = masks_from_gq(gq)
    r = cp_m_ovoid(mk, m, time_cap=30.0, seed=0, max_sols=2)
    print(f"CP validation q={q} m={m}: sets={len(r['sets'])} nodes={r['nodes']} secs={r['seconds']} aborted={r['aborted']}")
    for S in r["sets"]:
        ok, h = valid_m(mk, S, m)
        print("   size", len(S), "valid", ok, "hist", sorted(set(h)))

# --- m=2 on W(3,5), short probe
from board import build_board
import stage2_search as s2
mk5 = s2.build_masks()
print("W(3,5) masks ready")
t=time.time(); r = cp_m_ovoid(mk5, 2, time_cap=60.0, seed=0, max_sols=1)
print("W(3,5) m=2 CP: sets", len(r["sets"]), "nodes", r["nodes"], "secs", r["seconds"], "aborted", r["aborted"])
for S in r["sets"]:
    ok,h = valid_m(mk5, S, 2); print("   size", len(S), "valid", ok, "hist", sorted(set(h)))
