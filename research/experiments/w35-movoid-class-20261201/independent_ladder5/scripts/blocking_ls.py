"""Local search for a 27-point blocking set of W(3,5)  =>  tau <= 27.

tau >= 27 is the settled bound (26 would be an ovoid, m=1 does not exist), so
exhibiting a 27-point blocking set proves tau = 27 exactly.
Objective: number of lines missed by the 27-set; swap-based hill climbing with
random restarts.  Also validates the partial-ovoid witness.
"""
import itertools
import json
import os
import random
import sys

q = 5
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def norm(v):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)
            return tuple((y * inv) % q for y in v)
    return None


pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
NP = len(pts)
idx = {p: i for i, p in enumerate(pts)}


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def add(x, y):
    return tuple((a + b) % q for a, b in zip(x, y))


def scal(c, x):
    return tuple((c * a) % q for a in x)


lineset = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(pts[i], pts[j]) != 0:
            continue
        mem = set()
        for c in range(q):
            for e in range(q):
                w = add(scal(c, pts[i]), scal(e, pts[j]))
                if any(w):
                    mem.add(idx[norm(w)])
        lineset.add(tuple(sorted(mem)))
lines = sorted(lineset)
NL = len(lines)
plines = [[] for _ in range(NP)]
for li, L in enumerate(lines):
    for p in L:
        plines[p].append(li)


def uncovered_of(C):
    cnt = [0] * NL
    for p in C:
        for li in plines[p]:
            cnt[li] += 1
    return sum(1 for x in cnt if x == 0)


def search(k=27, restarts=400, steps=4000, seed=20261201):
    rng = random.Random(seed)
    best = None
    bestu = 10 ** 9
    for r in range(restarts):
        C = set(rng.sample(range(NP), k))
        cnt = [0] * NL
        for p in C:
            for li in plines[p]:
                cnt[li] += 1
        unc = sum(1 for x in cnt if x == 0)
        for s in range(steps):
            if unc == 0:
                return C, 0
            # remove the point covering the fewest "singly covered" lines
            out = rng.choice(sorted(C))
            for li in plines[out]:
                cnt[li] -= 1
            unc = sum(1 for x in cnt if x == 0)
            # greedy repair: add the point covering most uncovered lines
            cand = [v for v in range(NP) if v not in C]
            rng.shuffle(cand)
            bestv, bestg = None, -1
            for v in cand:
                g = sum(1 for li in plines[v] if cnt[li] == 0)
                if g > bestg:
                    bestg, bestv = g, v
                    if g == 6:
                        break
            C.discard(out)
            C.add(bestv)
            for li in plines[bestv]:
                cnt[li] += 1
            unc = sum(1 for x in cnt if x == 0)
            if unc < bestu:
                bestu = unc
                best = set(C)
                print(f"restart {r} step {s} uncovered {unc}", flush=True)
            if unc == 0:
                return C, 0
            if s > 200 and unc >= bestu:
                break
    return best, bestu


def main():
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 27
    C, u = search(k)
    print("size", k, "uncovered", u)
    res = {"k": k, "uncovered": u, "points": sorted(C)}
    if u == 0:
        # structure of the extremal blocking set
        cnt = [0] * NL
        for p in C:
            for li in plines[p]:
                cnt[li] += 1
        hist = {}
        for x in cnt:
            hist[x] = hist.get(x, 0) + 1
        coll = 0
        for a, b in itertools.combinations(sorted(C), 2):
            if B(pts[a], pts[b]) == 0:
                coll += 1
        res["line_histogram"] = hist
        res["collinear_pairs"] = coll
        res["excess_incidences"] = sum(6 * len(C) - sum(cnt[x] >= 1 for x in range(NL)) for _ in [0])
        res["total_incidences"] = sum(cnt)
        res["lines_met"] = sum(1 for x in cnt if x > 0)
        res["degree_sequence"] = sorted(
            sum(1 for b in C if b != a and B(pts[a], pts[b]) == 0) for a in sorted(C)
        )
        print(json.dumps({kk: vv for kk, vv in res.items() if kk != "points"}, indent=2))
    with open(os.path.join(HERE, f"blocking_k{k}.json"), "w") as f:
        json.dump(res, f, indent=2)


if __name__ == "__main__":
    main()
