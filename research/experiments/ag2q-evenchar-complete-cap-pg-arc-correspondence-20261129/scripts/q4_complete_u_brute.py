import json, sys
sys.path.insert(0, '.')
from verify_b import build_gf, affine_lines, analyze
q, fm, tr, inv, mul = build_gf(2)
lines, lid = affine_lines(q, fm, inv)
N = q*q
u_hist = {}
for mask in range(1 << N):
    S = {i for i in range(N) if (mask >> i) & 1}
    if len(S) < 3: continue
    cap, u, comp = analyze(S, q, fm, inv, lines, lid)
    if cap and comp:
        u_hist.setdefault(len(S), {})
        u_hist[len(S)][u] = u_hist[len(S)].get(u, 0) + 1
print(json.dumps({"task": "q4_complete_cap_u_hist_brute", "u_hist": {str(k): v for k, v in u_hist.items()}}))
