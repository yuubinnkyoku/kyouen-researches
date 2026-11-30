import time, json
from stage2_search import build_masks, cp_m_ovoid, sa_m_ovoid, valid_m

mk = build_masks()
print("masks ready", mk["v"], mk["b"], flush=True)

for m, cap in ((2, 110.0), (3, 150.0)):
    t = time.time()
    r = cp_m_ovoid(mk, m, time_cap=cap, seed=0, max_sols=1)
    print(f"CP m={m}: sets={len(r['sets'])} nodes={r['nodes']} secs={r['seconds']} aborted={r['aborted']}", flush=True)
    if r["sets"]:
        S = sorted(r["sets"][0]); ok, h = valid_m(mk, S, m)
        print("   size", len(S), "valid", ok, "hist", sorted(set(h)), flush=True)
        json.dump({"m": m, "method": "cp", "points": S}, open(f"_probe_cp_m{m}.json", "w"))
    t2 = time.time()
    sa = sa_m_ovoid(mk, m, time_cap=max(30.0, cap - 40), seed=11)
    print(f"SA m={m}: found={sa is not None} secs={round(time.time()-t2,2)}", flush=True)
    if sa:
        S = sorted(sa["set"]); ok, h = valid_m(mk, S, m)
        print("   size", len(S), "valid", ok, "hist", sorted(set(h)), "restart", sa["restart"], flush=True)
        json.dump({"m": m, "method": "sa", "points": S}, open(f"_probe_sa_m{m}.json", "w"))
