"""q=9: 多数の spread をサンプルし、互いに素な 5 個（= Q(4,9) の 5 個の disjoint ovoid）を探す。

見つかれば union で m=0..5、補集合で m=5..10 の m-ovoid が全部構成できる。
"""
import json
import random
import sys
import time

import geom_gf as geom


def random_spread(P, q, lines_of, line_pts, rng):
    cnt = [q + 1] * len(line_pts)
    covered = [False] * P

    def rec(rem):
        if not rem:
            return []
        best = None
        for p in rem:
            c = [li for li in lines_of[p] if cnt[li] == q + 1]
            if not c:
                return None
            if best is None or len(c) < len(best[1]):
                best = (p, c)
        cand = best[1]
        rng.shuffle(cand)
        for li in cand:
            touched = []
            for p in line_pts[li]:
                if not covered[p]:
                    covered[p] = True
                    touched.append(p)
                    for m in lines_of[p]:
                        cnt[m] -= 1
            r = rec(rem - set(line_pts[li]))
            if r is not None:
                return [li] + r
            for p in touched:
                covered[p] = False
                for m in lines_of[p]:
                    cnt[m] += 1
        return None

    return rec(frozenset(range(P)))


def main(q=9, seconds=200.0, seed=0):
    t0 = time.time()
    pts, lines, A = geom.incidence(q)
    P, L = len(pts), len(lines)
    line_pts = [[p for p in range(P) if A[i][p]] for i in range(L)]
    lines_of = [[] for _ in range(P)]
    for li, ps in enumerate(line_pts):
        for p in ps:
            lines_of[p].append(li)
    rng = random.Random(seed)
    pool = []
    seen = set()
    tries = 0
    while time.time() - t0 < seconds:
        tries += 1
        s = random_spread(P, q, lines_of, line_pts, rng)
        if s is None:
            continue
        key = frozenset(s)
        if key in seen:
            continue
        seen.add(key)
        pool.append(key)
        # 互いに素な最大集合を貪欲 + 全探索（pool が小さいうち）
        best = greedy_clique(pool)
        if len(best) >= 5:
            print(f"FOUND 5 disjoint spreads after {tries} tries, pool={len(pool)}", flush=True)
            return {"q": q, "found": True, "spreads": [sorted(x) for x in best[:5]],
                    "pool": len(pool), "tries": tries, "seconds": round(time.time() - t0, 1)}
        if tries % 20 == 0:
            print(f"  tries={tries} pool={len(pool)} best_clique={len(best)} "
                  f"{time.time()-t0:.0f}s", flush=True)
    return {"q": q, "found": False, "pool": len(pool), "tries": tries,
            "best_clique": len(greedy_clique(pool)), "seconds": round(time.time() - t0, 1)}


def greedy_clique(pool):
    """互いに素（line 集合として交わらない）な最大クリークを貪欲で。"""
    order = list(range(len(pool)))
    best = []
    for i in order:
        cur = [i]
        for j in order:
            if j == i:
                continue
            if all(not (pool[j] & pool[k]) for k in cur):
                cur.append(j)
        if len(cur) > len(best):
            best = cur
    return [pool[i] for i in best]


if __name__ == "__main__":
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    secs = float(sys.argv[2]) if len(sys.argv) > 2 else 200.0
    out = main(q, secs)
    print(json.dumps({k: v for k, v in out.items() if k != "spreads"}, indent=1))
    if out.get("found"):
        json.dump(out, open(f"output/q{q}_five_spreads.json", "w"))
        print("saved output/q9_five_spreads.json")
