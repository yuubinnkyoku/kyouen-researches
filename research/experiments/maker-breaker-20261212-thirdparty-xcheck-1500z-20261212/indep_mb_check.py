#!/usr/bin/env python3
# indep_mb_check.py — independent third implementation for the K2193 Maker-Breaker kit.
# Shares no code with brute.py / solver/main.go: Bareiss determinant (vs Laplace/Sarrus),
# frozenset-based state key (vs bit-packed int), per-point frozenset quad lists, and an
# explicit legality test that scans all quads containing the candidate point.
# Also: independent forbidden-quad census and first-move win census.
import itertools, json, sys
import os
HERE = os.path.dirname(os.path.abspath(__file__))

def det4bareiss(mat):
    M = [row[:] for row in mat]
    prev = 1
    for k in range(3):
        if M[k][k] == 0:
            for i in range(k + 1, 4):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    break
            else:
                return 0
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return M[3][3]

def quads_census(n):
    pts = [(i % n, i // n) for i in range(n * n)]
    quads = []
    for comb in itertools.combinations(range(n * n), 4):
        mat = [[x * x + y * y, x, y, 1] for (x, y) in (pts[i] for i in comb)]
        if det4bareiss(mat) == 0:
            quads.append(comb)
    return quads

class IndepGame:
    def __init__(self, n, k, b):
        self.n, self.k, self.b = n, k, b
        self.npts = n * n
        self.quads = quads_census(n)
        self.quads_at = [[] for _ in range(self.npts)]
        for q in self.quads:
            for p in q:
                self.quads_at[p].append(frozenset(x for x in q if x != p))
        self.memo = {}
        self.edges = 0

    def legal(self, mset, p):
        for others in self.quads_at[p]:
            if others <= mset:
                return False
        return True

    def winner(self, m, bm, side, c):
        key = (m, bm, side, c)
        if key in self.memo:
            return self.memo[key]
        if len(m) >= self.k:
            self.memo[key] = 'maker'
            return 'maker'
        unclaimed = frozenset(range(self.npts)) - m - bm
        if side == 'breaker':
            if not unclaimed:
                self.memo[key] = 'breaker'
                return 'breaker'
            ans = 'maker'
            for p in unclaimed:
                self.edges += 1
                w = self.winner(m, bm | {p}, 'maker', 0) if c == 1 else self.winner(m, bm | {p}, 'breaker', c - 1)
                if w == 'breaker':
                    ans = 'breaker'
            self.memo[key] = ans
            return ans
        ans = 'breaker'
        for p in unclaimed:
            if not self.legal(m, p):
                continue
            self.edges += 1
            if self.winner(m | {p}, bm, 'breaker', self.b) == 'maker':
                ans = 'maker'
        self.memo[key] = ans
        return ans

    def solve(self):
        w = self.winner(frozenset(), frozenset(), 'maker', 0)
        return {'outcome': w, 'states': len(self.memo), 'edges': self.edges}

    def first_moves_winning(self):
        wins = []
        for p in range(self.npts):
            if self.legal(frozenset(), p):
                if self.winner(frozenset({p}), frozenset(), 'breaker', self.b) == 'maker':
                    wins.append(p)
        return wins

def main():
    out = {}
    for n in (3, 4, 5):
        q = quads_census(n)
        out[f'quads_n{n}'] = len(q)
        print(f"quads census n={n}: {len(q)}")
    cells = [(3, k, b) for k in range(1, 6) for b in (1, 2, 3)] + \
            [(4, 1, 1), (4, 2, 1), (4, 1, 2), (4, 2, 2), (4, 1, 3), (4, 2, 3)]
    pub = json.load(open(os.path.join(HERE, 'results.json')))
    pubmap = {(c['n'], c['k'], c['b']): c for c in pub['cells']}
    ok = 0; bad = 0
    for (n, k, b) in cells:
        g = IndepGame(n, k, b)
        res = g.solve()
        p = pubmap[(n, k, b)]
        match = res['outcome'] == p['outcome'] and res['states'] == p['states'] and res['edges'] == p['edges']
        ok += match; bad += not match
        print(f"({n},{k},{b}): indep={res['outcome']} {res['states']}/{res['edges']} vs pub={p['outcome']} {p['states']}/{p['edges']} -> {'MATCH' if match else 'BAD'}")
        out[f'cell_{n}_{k}_{b}'] = {**res, 'pub': {kk: p[kk] for kk in ('outcome', 'states', 'edges')}, 'match': match}
    g = IndepGame(3, 5, 1)
    g.solve()
    fm = g.first_moves_winning()
    out['first_moves_3_5_1'] = fm
    print('first_moves_winning (3,5,1):', fm, '(README: centre only = [4])')
    out['INDEP_MB_OK'] = ok
    out['INDEP_MB_BAD'] = bad
    json.dump(out, open(os.path.join(HERE, 'indep_mb_check.json'), 'w'), indent=1)
    print(f"INDEP_MB_CHECK OK={ok} BAD={bad}")

if __name__ == '__main__':
    main()
