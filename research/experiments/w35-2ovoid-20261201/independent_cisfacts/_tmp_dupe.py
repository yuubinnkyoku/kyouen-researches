from collections import Counter
from gq_generic import build_w3q, masks_from_gq
from stage2_search import cp_m_ovoid, valid_m, search_m1

mk2 = masks_from_gq(build_w3q(2))
r = cp_m_ovoid(mk2, 1, time_cap=30.0, seed=0, max_sols=1000)
fs = [frozenset(S) for S in r["sets"]]
print("CP m=1 doily: total", len(fs), "distinct", len(set(fs)))
cnt = Counter(fs)
print("multiplicities:", Counter(cnt.values()))
print("all valid:", all(valid_m(mk2, list(S), 1)[0] for S in set(fs)))
dfs = search_m1(mk2, size=5, time_cap=30.0)
print("DFS distinct:", len(set(frozenset(x) for x in dfs["sols"])), "same set as CP distinct:", set(fs) == set(frozenset(x) for x in dfs["sols"]))
dupe = [S for S,c in cnt.items() if c>1][0]
print("a duplicated set:", sorted(dupe), "count", cnt[dupe])
