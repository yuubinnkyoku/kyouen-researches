"""Inspect the global best m=3 configuration: delta landscape and wrong-line structure."""
import glob
import re
from collections import Counter, defaultdict

data = open("board.txt").read().split()
it = iter(data)
n = int(next(it)); nl = int(next(it))
lines = [tuple(sorted(int(next(it)) for _ in range(10))) for _ in range(nl)]

runs = []
for path in sorted(glob.glob("m3_p*.log")):
    k = int(re.search(r"m3_p(\d+)\.log", path).group(1))
    entries = [ln.split() for ln in open(path) if not ln.startswith("#")]
    raw = open(f"m3_p{k:02d}.bin", "rb").read()
    for idx, e in enumerate(entries):
        runs.append(dict(seed=int(e[0]), bestF=int(e[1]), conf=raw[820 * idx:820 * (idx + 1)]))
best = min(runs, key=lambda r: (r["bestF"], r["seed"]))
conf = best["conf"]
z = [1 if c == ord("1") else -1 for c in conf]
tau = -4

kL = [sum(1 for p in L if z[p] == 1) for L in lines]
F = 4 * sum((k - 3) ** 2 for k in kL)
sums = [2 * k - 10 for k in kL]
S_p = [sum(sums[l] for l in range(nl) if p in lines[l]) for p in range(n)]
delta = [-4 * z[p] * (S_p[p] - 10 * tau) + 40 for p in range(n)]

print("best seed", best["seed"], "F(log)", best["bestF"], "F(recomputed)", F, "size", sum(1 for x in z if x == 1))
print("min delta", min(delta), "negatives", sum(1 for d in delta if d < 0),
      "zeros", sum(1 for d in delta if d == 0), "positives", sum(1 for d in delta if d > 0))
print("points with min delta:", [p for p in range(n) if delta[p] == min(delta)][:20])

wrong = [i for i, k in enumerate(kL) if k != 3]
print("wrong lines:", len(wrong), "k-values:", Counter(kL[i] for i in wrong))
deg = Counter()
for i in wrong:
    for p in lines[i]:
        deg[p] += 1
print("wrong-line point-degree histogram:", dict(sorted(Counter(deg.values()).items())))
print("max degree points:", [p for p, c in deg.items() if c == max(deg.values())])
for p in [p for p, c in deg.items() if c == max(deg.values())]:
    print(f"  point {p}: in S={z[p]==1}, delta={delta[p]}, wrong lines through it = {deg[p]}/10")
# points in S by number of wrong lines through them
ins = Counter(deg.get(p, 0) for p in range(n) if z[p] == 1)
print("distribution over S of #wrong lines through point:", dict(sorted(ins.items())))
outs = Counter(deg.get(p, 0) for p in range(n) if z[p] == -1)
print("distribution over complement:", dict(sorted(outs.items())))
# improving flips
imp = [(p, delta[p]) for p in range(n) if delta[p] < 0]
print("improving flips:", imp)
# wrong-line intersection structure
wsets = [set(lines[i]) for i in wrong]
inter = Counter()
for i in range(len(wsets)):
    for j in range(i + 1, len(wsets)):
        inter[len(wsets[i] & wsets[j])] += 1
print("pairwise intersections:", dict(sorted(inter.items())))
common = set.intersection(*wsets) if wsets else set()
print("common intersection:", sorted(common))
# group wrong lines by shared points to see the structure
print("wrong line ids:", wrong)
# for the max-degree point(s), list their 10 lines and whether each is wrong
for p in [p for p, c in deg.items() if c == max(deg.values())]:
    plines = [l for l in range(nl) if p in lines[l]]
    print(f"point {p} lines: wrong={sum(1 for l in plines if kL[l]!=3)}, k values={[kL[l] for l in plines]}")
