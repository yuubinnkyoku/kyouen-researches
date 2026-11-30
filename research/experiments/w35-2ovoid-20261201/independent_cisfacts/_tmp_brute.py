from itertools import combinations
from gq_generic import build_w3q, masks_from_gq

def brute(mk, m, size):
    v, b = mk["v"], mk["b"]
    pts = mk["pts"]; lines = mk["lines"]
    count = 0; sols = []
    for S in combinations(range(v), size):
        h = [0]*b
        for p in S:
            for li in mk["lines_of"][p]:
                h[li] += 1
        if all(x == m for x in h):
            count += 1; sols.append(S)
    return count, sols

mk2 = masks_from_gq(build_w3q(2))
cnt, sols = brute(mk2, 1, 5)
print("doily m=1 brute force count:", cnt, "(C(15,5)=3003 subsets)")
print("doily m=2 brute force:", brute(mk2, 2, 10)[0])
print("doily m=0:", brute(mk2, 0, 0)[0], " m=3:", brute(mk2, 3, 15)[0])
# how many doily ovoids does the m=1 DFS find, and are they all distinct?
import sys
sys.path.insert(0,'.')
from stage2_search import search_m1
r = search_m1(mk2, size=5, time_cap=30.0)
print("DFS m=1: count", len(r["sols"]), "distinct", len(set(r["sols"])), "nodes", r["nodes"])
print("brute ovoids all in DFS list?", set(sols) <= set(r["sols"]), " DFS subset of brute?", set(r["sols"]) <= set(sols))
