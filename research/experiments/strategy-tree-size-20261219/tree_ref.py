"""Independent check of the minimal winning-strategy tree size T(empty) for small boards (n <= 5).

Written by the orchestrator from the definition only (no shared code with treesize.cpp):

    T(S) = 0     if S is terminal
    T(S) = 1 + min over winning moves p (S+p is P) of  sum over ALL legal replies q at S+p of T(S+p+q)   if S is N
    T(S) = sum over ALL legal moves p of T(S+p)                                                         if S is P

Positions are bitmasks; forbidden 4-sets are enumerated with the 4x4 determinant of rows
[x*x+y*y, x, y, 1].  Exact big integers.

usage: python tree_ref.py <n>
"""
import sys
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
    # triples_of[p]: masks of the other three points of forbidden quads containing p
    triples_of = [[q & ~(1 << p) for q in quads if q >> p & 1] for p in range(N)]

    moves_cache = {}

    def moves(S):
        r = moves_cache.get(S)
        if r is None:
            r = [p for p in range(N) if not S >> p & 1 and all(t & S != t for t in triples_of[p])]
            moves_cache[S] = r
        return r

    outcome_cache = {}

    def is_n(S):
        r = outcome_cache.get(S)
        if r is None:
            r = False
            for p in moves(S):
                if not is_n(S | 1 << p):
                    r = True
                    break
            outcome_cache[S] = r
        return r

    t_cache = {}

    def tsize(S):
        r = t_cache.get(S)
        if r is not None:
            return r
        ms = moves(S)
        if not ms:
            r = 0
        elif is_n(S):
            best = None
            for p in ms:
                Sp = S | 1 << p
                if not is_n(Sp):
                    tot = sum(tsize(Sp | 1 << q) for q in moves(Sp))
                    if best is None or tot < best:
                        best = tot
            r = 1 + best
        else:
            r = sum(tsize(S | 1 << p) for p in ms)
        t_cache[S] = r
        return r

    T0 = tsize(0)
    positions = len(outcome_cache)
    npos = sum(1 for v in outcome_cache.values() if v)
    critical = 0
    maxwin = 0
    for S, v in list(outcome_cache.items()):
        if v:
            w = sum(1 for p in moves(S) if not is_n(S | 1 << p))
            maxwin = max(maxwin, w)
            critical += w == 1
    print(f"n={n} forbidden_quads={len(quads)} positions={positions} N={npos} P={positions - npos} "
          f"empty_is_N={is_n(0)} T_empty={T0} critical_N={critical} max_winning_moves={maxwin}")


if __name__ == "__main__":
    main()
