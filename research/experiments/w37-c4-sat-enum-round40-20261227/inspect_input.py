import json, collections, sys

ROOT = r"research/experiments/w37-c4-anchor-round37-20261227"
d = json.load(open(ROOT + "/anchor_stats.json"))
lines = d["lines"]
cand = d["cand"]
dem = d["d"]
sat = set(d["sat"])
print("lines lens", collections.Counter(len(l) for l in lines))
print("cand count", len(cand), "unique", len(set(cand)))
inc = collections.defaultdict(list)
for vi, L in enumerate(cand):
    for p in lines[L]:
        inc[p].append(vi)
print("point avail hist by demand:")
for demv in sorted(set(dem)):
    pts = [p for p in range(400) if dem[p] == demv]
    hist = collections.Counter(len(inc[p]) for p in pts)
    print("demand", demv, "npts", len(pts), "avail hist", dict(sorted(hist.items())))
    if demv > 0:
        for k in sorted(hist):
            ps = [p for p in pts if len(inc[p]) == k]
            print("  k", k, "count", len(ps), "example", ps[:5])
tot = collections.Counter()
for demv in (1, 2):
    pts = [p for p in range(400) if dem[p] == demv]
    for p in pts:
        k = len(inc[p])
        if demv == 1:
            tot["amo_pair"] += k * (k - 1) // 2
            tot["alo"] += 1
        else:
            tot["amo3"] += k * (k - 1) * (k - 2) // 6
            tot["alo2"] += k
print(dict(tot), "sum", sum(tot.values()))
# incidence sizes for candidates
print("candidate points distribution", collections.Counter(sum(1 for p in lines[L] if dem[p] > 0) for L in cand))
# check saturated pts not on candidates
print("cand through saturated", sum(1 for L in cand for p in lines[L] if p in sat))
# X0 check
X0 = d["X0"]
print("X0 len", len(X0), "within cand?", all(0 <= x < len(cand) for x in X0), "first", X0[:10])
print("Y0 mask popcount", bin(int(d["Y0"], 16)).count("1"))
print("anchor lines", d["C4"], "Y0 contains?", all((int(d["Y0"], 16) >> L) & 1 for L in d["C4"]))
# verify X0 is a cover
sel = [cand[x] for x in X0]
loads = collections.Counter(p for L in sel for p in lines[L])
print("X0 lines distinct", len(set(sel)), "loads", collections.Counter(loads.values()))
print("X0 mask == Y0?", sum(1 << L for L in sel) == int(d["Y0"], 16))
# verify each candidate passes 8 pts, all residual
print("cand through sat per line", max(sum(1 for p in lines[L] if p in sat) for L in cand))
# check all non-sat points appear exactly 8 times?
for demv in (1,2):
    pts=[p for p in range(400) if dem[p]==demv]
    print("demand",demv,"sum avail",sum(len(inc[p]) for p in pts))
