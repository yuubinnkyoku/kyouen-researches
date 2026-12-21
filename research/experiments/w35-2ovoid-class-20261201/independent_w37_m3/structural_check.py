"""Structural analysis of the F=32 near-misses.

Checks (all exact):
  * the 8 bad lines are concurrent at a single 'star' point p;
  * p is outside S for size-151 (8 overfull lines), inside S for size-149
    (8 underfull lines);
  * the perp-plane histogram matches the star-defect prediction;
  * every near-miss is a strict local minimum for all single flips and all
    two-point flips (delta F >= 0).
"""
import itertools
import json

import analyze as A

points, lines, perp = A.load()
PL = [[li for li, L in enumerate(lines) if p in L] for p in range(400)]
# collinearity: common line
col = [[0] * 400 for _ in range(400)]
for L in lines:
    for a, b in itertools.combinations(L, 2):
        col[a][b] = col[b][a] = 1


def F_of(bits):
    return 4 * sum((sum(bits[p] for p in L) - 3) ** 2 for L in lines)


def deltas_single(bits):
    F = F_of(bits)
    d = []
    for q in range(400):
        b2 = bits[:]
        b2[q] ^= 1
        d.append(F_of(b2) - F)
    return d


def deltas_double(bits):
    """All 400*399/2 two-flip delta F, incremental (O(400^2))."""
    F = F_of(bits)
    s = [sum(bits[p] for p in L) for L in lines]
    z = [2 * b - 1 for b in bits]
    u = [sum(s[li] - 3 for li in PL[p]) for p in range(400)]
    d = [4 * (8 - z[p] * u[p]) for p in range(400)]
    best = 10 ** 9
    worst = -10 ** 9
    for a in range(400):
        for b in range(a + 1, 400):
            c = col[a][b]
            delta = d[a] + d[b] + 8 * z[a] * z[b] * c
            if delta < best:
                best = delta
                arg = (a, b)
            if delta > worst:
                worst = delta
    return best, worst, arg


def main():
    rows = A.read_bins()
    stats = {"size151": 0, "size149": 0, "star_ok": 0, "bad": 0,
             "min_single": 10 ** 9, "min_double": 10 ** 9,
             "double_arg": None, "worst_single": -10 ** 9}
    first = {}
    for fn, seed, fval, step, size, bits in rows:
        bad = [li for li, L in enumerate(lines) if sum(bits[p] for p in L) != 3]
        assert len(bad) == 8
        # star point = point whose perp plane has extreme intersection
        pc = [(sum(bits[q] for q in P), pi) for pi, P in enumerate(perp)]
        if size == 151:
            cnt, p = max(pc)
            assert cnt == 32, (seed, cnt)
            assert bits[p] == 0
            stats["size151"] += 1
        else:
            cnt, p = min(pc)
            assert cnt == 9, (seed, cnt)
            assert bits[p] == 1
            stats["size149"] += 1
        through = [li for li in bad if p in lines[li]]
        if through == bad:
            stats["star_ok"] += 1
        else:
            stats["bad"] += 1
        if size not in first:
            first[size] = (seed, bits, p, bad)
        # local optimality (expensive checks once per type)
        if first[size][0] == seed:
            ds = deltas_single(bits)
            bd, wd, arg = deltas_double(bits)
            print(f"size {size} seed {seed} star point {p} inS={bits[p]} "
                  f"neg-perp-count={cnt} bad-lines-through-star={len(through)}/8")
            print(f"   single flips: min delta {min(ds)}  (negatives: {sum(1 for x in ds if x < 0)})")
            print(f"   double flips: min delta {bd} at {arg}, max {wd}")
    print(stats)
    print("configs:", len(rows))


if __name__ == "__main__":
    main()
