import json, itertools, os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pgl_search.py"),
          encoding="utf-8").read().split("# ---------------- 5. pairwise")[0])

FR0 = aside(sets["stored"])
print("frame", FR0["a1"], FR0["a2"], FR0["a3"], FR0["a4"], "f2", FR0["f2"])
for k in ("a1", "a2", "a3", "a4"):
    print(k, "coeffs", FR0["coeffs"][FR0[k]])
print("n Pparts", len(FR0["Pparts"]), "|S n plane|", sum(1 for x in sets["stored"] if FR0["coeffs"][x][3] == 0))
Mi = inv4([PV[FR0[k]] for k in ("a1", "a2", "a3", "a4")])
print("check inverse:", [[sum(Mi[i][k] * PV[FR0[("a1", "a2", "a3", "a4")[k]]][j] for k in range(4)) % 5 for j in range(4)] for i in range(4)])
# identity branch
bs = (FR0["a1"], FR0["a2"], FR0["a3"], FR0["a4"])
bad = []
for x, c in FR0["coeffs"].items():
    y = tuple(sum(c[k] * PV[bs[k]][t] for k in range(4)) % 5 for t in range(4))
    j = index.get(norm(y), -1)
    if j != x:
        bad.append((x, c, y, j))
print("identity mismatches", len(bad), bad[:3])
# also test MAT-collinearity convention: two points collinear in GQ iff B=0
cnt = 0
for p in range(156):
    nb = [x for x in range(156) if x != p and MAT[p][x] == 0]
    cnt += len(nb)
print("avg collinear per point", cnt / 156)
