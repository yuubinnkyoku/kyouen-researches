"""Independent brute-force minimax for the maker-breaker grid game.

Everything here is written from the rules, not ported from ``solver/main.go``:

* forbidden quadruples are found with a Laplace expansion along the first row
  whose 3x3 minors are evaluated by the rule of Sarrus -- the Go solver uses
  Bareiss fraction-free elimination instead;
* the search is a plain memoized recursion over the full game graph with no
  early exit (every reachable state and every reachable edge is visited), so
  the visited state count and edge count must equal the retrograde solver's;
* Breaker's ``b`` claims of a round are taken one point at a time, exactly as
  in the rules.

Point index convention (shared with the Go solver): ``(x, y)`` <-> ``x + n*y``.
"""

import itertools
import sys

MAKER = 1
BREAKER = 2

sys.setrecursionlimit(100000)


def det4_laplace(mat):
    """Exact 4x4 integer determinant: Laplace along row 0, Sarrus for 3x3."""

    def det3(a, b, c):
        return (a[0] * (b[1] * c[2] - b[2] * c[1])
                - a[1] * (b[0] * c[2] - b[2] * c[0])
                + a[2] * (b[0] * c[1] - b[1] * c[0]))

    total = 0
    for j in range(4):
        minor = [[row[c] for c in range(4) if c != j] for row in mat[1:]]
        sign = -1 if j % 2 else 1
        total += sign * mat[0][j] * det3(minor[0], minor[1], minor[2])
    return total


def forbidden_quads(n):
    """All 4-subsets of the n*n grid whose determinant vanishes."""
    pts = [(i % n, i // n) for i in range(n * n)]
    quads = []
    for comb in itertools.combinations(range(n * n), 4):
        mat = []
        for i in comb:
            x, y = pts[i]
            mat.append([x * x + y * y, x, y, 1])
        if det4_laplace(mat) == 0:
            quads.append(comb)
    return quads


class Game:
    """Memoized minimax on (makerMask, breakerMask, side, claimsLeft)."""

    def __init__(self, n, k, b):
        if not (1 <= b <= 15):
            raise ValueError("b must be in 1..15")
        self.n, self.k, self.b = n, k, b
        self.npts = n * n
        self.shift = self.npts
        self.ssh = 2 * self.npts
        self.full = (1 << self.npts) - 1
        self.quads = forbidden_quads(n)
        self.quad_masks = [sum(1 << i for i in q) for q in self.quads]
        # triples[p] = mask of the other three points of every quad through p
        self.triples = [[] for _ in range(self.npts)]
        for q, mask in zip(self.quads, self.quad_masks):
            for i in q:
                self.triples[i].append(mask & ~(1 << i))
        self.memo = {}
        self.edges = 0

    # ------------------------------------------------------------------ rules
    def legal(self, m, p):
        """True iff claiming p keeps the Maker set free of forbidden quads."""
        for t in self.triples[p]:
            if m & t == t:
                return False
        return True

    def key(self, m, bm, side, c):
        return m | (bm << self.shift) | (side << self.ssh) | (c << (self.ssh + 1))

    def winner(self, m, bm, side, c):
        """Who wins from this position with optimal play (MAKER/BREAKER).

        Every successor is evaluated even after the answer is known, so the
        visit counts stay comparable with the retrograde solver.
        """
        key = self.key(m, bm, side, c)
        hit = self.memo.get(key)
        if hit is not None:
            return hit

        if bin(m).count("1") >= self.k:
            self.memo[key] = MAKER
            return MAKER

        unclaimed = self.full & ~(m | bm)

        if side == BREAKER:
            if unclaimed == 0:
                # Breaker passes (board full); Maker cannot move again.
                self.memo[key] = BREAKER
                return BREAKER
            ans = MAKER  # Maker survives only if *every* Breaker claim does
            p = unclaimed
            while p:
                bit = p & -p
                p -= bit
                self.edges += 1
                if c == 1:
                    w = self.winner(m, bm | bit, MAKER, 0)
                else:
                    w = self.winner(m, bm | bit, BREAKER, c - 1)
                if w == BREAKER:
                    ans = BREAKER
            self.memo[key] = ans
            return ans

        # Maker to move
        ans = BREAKER
        p = unclaimed
        while p:
            bit = p & -p
            p -= bit
            pi = bit.bit_length() - 1
            if not self.legal(m, pi):
                continue
            self.edges += 1
            if self.winner(m | bit, bm, BREAKER, self.b) == MAKER:
                ans = MAKER
        self.memo[key] = ans
        return ans

    def solve(self):
        """Outcome string plus visited state/edge counts."""
        w = self.winner(0, 0, MAKER, 0)
        return {
            "outcome": "maker" if w == MAKER else "breaker",
            "states": len(self.memo),
            "edges": self.edges,
        }


def outcome(n, k, b):
    return Game(n, k, b).solve()
