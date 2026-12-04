#!/usr/bin/env python3
"""Catalog-free geometry verifier for 4 x m q=8 maximal safe configurations.
Input: JSON on stdin: [{"m": m, "E": [[r,c],...]}, ...]
Checks, by pure geometry (all triples -> circles, all pairs -> lines):
  (1) SAFETY: S = board \\ E has no 8 stones on any circle or line.
  (2) MAXIMALITY: every empty cell x is blocked: S + x is unsafe.
No catalog, no characterization assumptions.
"""
import sys, json, itertools, math

class Board:
    def __init__(self, m):
        self.m = m
        self.board = [(y, x) for y in range(4) for x in range(m)]
        self.idx = {p: i for i, p in enumerate(self.board)}
        # circles through >= 3 board points, as bitmasks
        circles = set()
        for (a, b, c) in itertools.combinations(self.board, 3):
            A = [[2*(b[0]-a[0]), 2*(b[1]-a[1])], [2*(c[0]-a[0]), 2*(c[1]-a[1])]]
            rhs = [b[0]**2+b[1]**2-a[0]**2-a[1]**2, c[0]**2+c[1]**2-a[0]**2-a[1]**2]
            det = A[0][0]*A[1][1] - A[0][1]*A[1][0]
            if det == 0: continue
            u = (rhs[0]*A[1][1] - A[0][1]*rhs[1]) / det
            v = (A[0][0]*rhs[1] - rhs[0]*A[1][0]) / det
            r2 = (a[0]-u)**2 + (a[1]-v)**2
            mask = 0
            for p in self.board:
                if abs((p[0]-u)**2 + (p[1]-v)**2 - r2) < 1e-9:
                    mask |= 1 << self.idx[p]
            if mask.bit_count() >= 3: circles.add(mask)
        # lines as bitmasks
        lines = set()
        for (a, b) in itertools.combinations(self.board, 2):
            dy, dx = b[0]-a[0], b[1]-a[1]
            g = math.gcd(abs(dy), abs(dx)); dy, dx = dy//g, dx//g
            mask = 0
            for p in self.board:
                if (p[0]-a[0])*dx - (p[1]-a[1])*dy == 0:
                    mask |= 1 << self.idx[p]
            lines.add(mask)
        self.circles = sorted(circles)
        self.lines = sorted(lines)
        # row masks
        self.rowmask = [0]*4
        for (y, x) in self.board: self.rowmask[y] |= 1 << self.idx[(y, x)]
        # circles through each cell (for maximality)
        self.cell_circles = [[] for _ in self.board]
        for ci, cm in enumerate(self.circles):
            for i in range(4*m):
                if (cm >> i) & 1: self.cell_circles[i].append(ci)
    def unsafe(self, st):
        for cm in self.circles:
            if (cm & st).bit_count() >= 8: return True
        for lm in self.lines:
            if (lm & st).bit_count() >= 8: return True
        return False
    def check(self, Ecells):
        full = (1 << (4*self.m)) - 1
        emask = 0
        for (y, x) in Ecells: emask |= 1 << self.idx[(y, x)]
        st = full & ~emask
        if self.unsafe(st): return False, "UNSAFE"
        # maximality: each empty cell blocked
        for i in range(4*self.m):
            if not (emask >> i) & 1: continue
            # row-blocked?
            y = i // self.m
            if (self.rowmask[y] & st).bit_count() == 7: continue
            blocked = False
            for ci in self.cell_circles[i]:
                if (self.circles[ci] & st).bit_count() == 7: blocked = True; break
            if not blocked:
                # line through i with 7 stones (non-row lines have <=4 pts; rows handled)
                return False, f"NOT MAXIMAL at cell idx {i} ({i//self.m},{i%self.m})"
        return True, f"OK |S|={st.bit_count()}"

def main():
    raw = sys.stdin.read().strip()
    cases = []
    if raw.startswith('['):
        data = json.loads(raw)
        cases = data if isinstance(data, list) else [data]
    else:
        # JSONL: one case per line
        for line in raw.splitlines():
            if line.strip():
                cases.append(json.loads(line))
    boards = {}
    nbad = 0
    for c in cases:
        m = c['m']
        if m not in boards: boards[m] = Board(m)
        E = [tuple(e) for e in c['E']]
        ok, msg = boards[m].check(E)
        if not ok:
            nbad += 1
            print(f"m={m} |E|={len(E)} E={E} -> {msg}")
    print(f"total {len(cases)}, bad {nbad}")
    sys.exit(1 if nbad else 0)

if __name__ == '__main__':
    main()
