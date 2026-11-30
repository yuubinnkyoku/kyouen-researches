import time
from gq_generic import build_w3q, masks_from_gq
from stage2_search import search_m1, histogram

for q in (2, 3):
    t = time.time()
    gq = build_w3q(q)
    mk = masks_from_gq(gq)
    c = gq["checks"]
    print(f"q={q}: v={c['v']} b={c['b']} k={c['k']} r={c['r']} lines_ok={c['all_lines_size_k']} "
          f"pts_ok={c['all_points_r_lines']} pairs_ok={c['pairs_at_most_one_line']} build={round(time.time()-t,2)}s")
    r = search_m1(mk, size=q*q+1, time_cap=60.0)
    print(f"   m=1 DFS: solutions={len(r['sols'])} nodes={r['nodes']} secs={r['seconds']} exhaustive={r['exhaustive']}")
    for S in r["sols"][:6]:
        h = histogram(mk, S)
        assert set(h) == {1} and len(S) == q*q+1, (q, S, sorted(set(h)))
    if r["sols"]:
        print("   first ovoid verified with |S| =", len(r["sols"][0]))
