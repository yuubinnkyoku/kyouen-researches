"""Independent Python check of the small-board census (normal / misere / Max-Min score / random play).

Written by the orchestrator from the task definition only.  Positions reachable from the empty board
are enumerated by memoised recursion; nothing is shared with the C++ programs.

    g(S)  = mex{ g(S+p) : p legal }, terminal 0
    mis(S)= terminal -> True, else any child with mis False          (no move wins)
    V(S)  = |S| if terminal; max_p V(S+p) if |S| even; min_p if |S| odd   (MAX moves first)
    W(S)  = |S| if terminal; min_p W(S+p) if |S| even; max_p if |S| odd   (MIN moves first)
    R(S)  = 0 if terminal; else 1 - mean_p R(S+p)   (exact Fraction)

usage: python score_ref.py <n>
"""
import sys
from fractions import Fraction
from itertools import combinations


def main():
    n = int(sys.argv[1])
    N = n * n
    sys.setrecursionlimit(1000000)
    xs = [p % n for p in range(N)]
    ys = [p // n for p in range(N)]

    def det(a, b, c, d):
        M = [[xs[i] * xs[i] + ys[i] * ys[i], xs[i], ys[i], 1] for i in (a, b, c, d)]
        s = 0
        sign = 1
        for j in range(4):
            m = [[M[r][k] for k in range(4) if k != j] for r in range(1, 4)]
            d3 = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                  - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                  + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
            s += sign * M[0][j] * d3
            sign = -sign
        return s

    quads = [sum(1 << i for i in c) for c in combinations(range(N), 4) if det(*c) == 0]
    triples_of = [[q & ~(1 << p) for q in quads if q >> p & 1] for p in range(N)]

    moves_cache = {}

    def moves(S):
        r = moves_cache.get(S)
        if r is None:
            r = [p for p in range(N) if not S >> p & 1 and all(t & S != t for t in triples_of[p])]
            moves_cache[S] = r
        return r

    memo = {}

    def val(S):
        """returns (g, mis, V, W, R) for the position S (player to move defined by parity of |S| for V/W)."""
        r = memo.get(S)
        if r is not None:
            return r
        ms = moves(S)
        k = bin(S).count("1")
        if not ms:
            r = (0, True, k, k, Fraction(0))
        else:
            ch = [val(S | 1 << p) for p in ms]
            gs = {c[0] for c in ch}
            g = 0
            while g in gs:
                g += 1
            mis = any(not c[1] for c in ch)
            if k % 2 == 0:
                V = max(c[2] for c in ch)
                W = min(c[3] for c in ch)
            else:
                V = min(c[2] for c in ch)
                W = max(c[3] for c in ch)
            R = 1 - sum((c[4] for c in ch), Fraction(0)) / len(ch)
            r = (g, mis, V, W, R)
        memo[S] = r
        return r

    g0, mis0, V0, W0, R0 = val(0)
    one = [val(1 << p) for p in range(N)]
    v1, w1 = {}, {}
    for c in one:
        v1[c[2]] = v1.get(c[2], 0) + 1
        w1[c[3]] = w1.get(c[3], 0) + 1
    print(f"n={n} forbidden_quads={len(quads)} reachable_positions={len(memo)}")
    print(f"g_empty={g0} misere_empty={'wins' if mis0 else 'loses'} V_empty={V0} W_empty={W0}")
    print(f"R_empty={R0.numerator}/{R0.denominator} double={float(R0):.17f}")
    print(f"V_1stone_histogram={dict(sorted(v1.items()))}")
    print(f"W_1stone_histogram={dict(sorted(w1.items()))}")
    p1 = sum(1 for c in one if c[0] == 0)
    print(f"one_stone_P_positions={p1}")


if __name__ == "__main__":
    main()
