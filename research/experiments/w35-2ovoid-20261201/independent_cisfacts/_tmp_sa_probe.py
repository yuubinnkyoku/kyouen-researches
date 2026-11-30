import time, json
from stage2_search import build_masks, sa_m_ovoid, valid_m
mk = build_masks()
print("masks ready", flush=True)
for m in (2, 3):
    t = time.time()
    sa = sa_m_ovoid(mk, m, time_cap=40.0, seed=11, restarts=200)
    dt = time.time()-t
    print(f"SA m={m}: found={sa is not None} secs={round(dt,2)}", flush=True)
    if sa:
        S = sorted(sa["set"]); ok, h = valid_m(mk, S, m)
        print("   size", len(S), "valid", ok, "hist", sorted(set(h)), "restart", sa["restart"], "iters", sa["iters_last_restart"], flush=True)
        json.dump({"m": m, "method": "sa", "points": S}, open(f"_probe_sa_m{m}.json","w"))
