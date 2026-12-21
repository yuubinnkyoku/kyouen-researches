#!/usr/bin/env python3
"""Exact random-play win probability R(empty) for Kyouen B_n, n=1..5.

Uses Python big integers and fractions.Fraction.  Enumerates all safe
positions with the same canonical DFS as census.cpp, then evaluates
R(S) = 0 if terminal, else 1 - average_p R(S+{p}) exactly.

Writes exact_r.json: {"1": "num/den", ..., "5": "num/den"}.
Also prints a comparison value R mod (2^61-1) for each n.
"""

import json
import sys
import time
from fractions import Fraction

P0 = (1 << 61) - 1


def det4(n, a, b, c, d):
    m = []
    for p in (a, b, c, d):
        x = p % n
        y = p // n
        m.append((x * x + y * y, x, y, 1))
    # 4x4 determinant by cofactor expansion along the first row
    def det3(sub):
        return (
            sub[0][0] * (sub[1][1] * sub[2][2] - sub[1][2] * sub[2][1])
            - sub[0][1] * (sub[1][0] * sub[2][2] - sub[1][2] * sub[2][0])
            + sub[0][2] * (sub[1][0] * sub[2][1] - sub[1][1] * sub[2][0])
        )

    res = 0
    for j in range(4):
        sub = [[m[i][k] for k in range(4) if k != j] for i in range(1, 4)]
        term = m[0][j] * det3(sub)
        res += -term if (j & 1) else term
    return res


def compute(n, verbose=True):
    t0 = time.time()
    N = n * n
    third = [[] for _ in range(N)]
    F = 0
    for a in range(N):
        for b in range(a + 1, N):
            for c in range(b + 1, N):
                for d in range(c + 1, N):
                    if det4(n, a, b, c, d) == 0:
                        F += 1
                        third[c].append((a, b, d))

    masks = []
    by_size = [[] for _ in range(N + 1)]
    bad = [0] * N

    # iterative DFS to avoid recursion overhead/limits
    # stack entries: (S, start, state, p, iterator index) -- use explicit frames
    # Simpler recursive version; depth <= K <= 11 for n=5.
    sys.setrecursionlimit(10000)

    def dfs(S, start):
        idx = len(masks)
        masks.append(S)
        by_size[S.bit_count()].append(idx)
        for p in range(start, N):
            if bad[p] == 0:
                for (w, x, z) in third[p]:
                    if ((S >> w) & 1) and ((S >> x) & 1):
                        bad[z] += 1
                dfs(S | (1 << p), p + 1)
                for (w, x, z) in third[p]:
                    if ((S >> w) & 1) and ((S >> x) & 1):
                        bad[z] -= 1

    dfs(0, 0)
    t_enum = time.time() - t0
    index = {m: i for i, m in enumerate(masks)}
    M = len(masks)
    R = [None] * M

    t1 = time.time()
    for k in range(N, -1, -1):
        for i in by_size[k]:
            S = masks[i]
            s = Fraction(0)
            c = 0
            for p in range(N):
                if not ((S >> p) & 1):
                    j = index.get(S | (1 << p))
                    if j is not None:
                        s += R[j]
                        c += 1
            if c == 0:
                R[i] = Fraction(0)
            else:
                R[i] = 1 - s / c
    t_eval = time.time() - t1

    if verbose:
        print(
            f"n={n}: F={F} positions={M} enum={t_enum:.3f}s eval={t_eval:.3f}s "
            f"R(empty)={R[0]}",
            file=sys.stderr,
        )
    return R[0], F, M


def main():
    out = {}
    for n in range(1, 6):
        r, F, M = compute(n)
        out[str(n)] = f"{r.numerator}/{r.denominator}"
        # modular value implied by the exact fraction
        modv = (r.numerator % P0) * pow(r.denominator % P0, P0 - 2, P0) % P0
        print(f"n={n} F={F} positions={M} R={r} R_mod={modv}")
    with open("exact_r.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
