#!/usr/bin/env python3
"""AG(2, q) q=2^h complete-cap machinery, implementation A (table GF)."""
import random

def gf_tables(h):
    N = 1 << h
    def polymod(a, b):
        while a and a.bit_length() >= b.bit_length():
            a ^= b << (a.bit_length() - b.bit_length())
        return a
    def is_irreducible(p):
        for d in range(1, h // 2 + 1):
            for q in range(1 << d, 1 << (d + 1)):
                if q & 1 and polymod(p, q) == 0:
                    return False
        return True
    mod = None
    for p in range((1 << h) + 1, 1 << (h + 1), 2):
        if is_irreducible(p):
            mod = p
            break
    assert mod is not None
    def mul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if (a >> h) & 1:
                a ^= mod
        return r
    M = [[mul(a, b) for b in range(N)] for a in range(N)]
    return mod, M

class Plane:
    def __init__(self, h):
        self.h = h
        self.q = N = 1 << h
        self.mod, self.M = gf_tables(h)
        M = self.M
        self.npts = N * N
        self.nlines = N * (N + 1)
        LP = [[0] * N for _ in range(self.nlines)]
        for m in range(N):
            for b in range(N):
                lid = m * N + b
                for x in range(N):
                    y = M[m][x] ^ b
                    LP[lid][x] = y * N + x
        for c in range(N):
            lid = N * N + c
            for y in range(N):
                LP[lid][y] = y * N + c
        self.LP = LP
        LTP = [[] for _ in range(self.npts)]
        for lid in range(self.nlines):
            for p in LP[lid]:
                LTP[p].append(lid)
        self.LTP = LTP
        INV = [0] * N
        for a in range(1, N):
            for b in range(1, N):
                if M[a][b] == 1:
                    INV[a] = b
                    break
        self.INV = INV

    def pair_line(self, p1, p2):
        N = self.q
        x1, y1 = p1 % N, p1 // N
        x2, y2 = p2 % N, p2 // N
        if x1 == x2:
            return N * N + x1
        m = self.M[(y1 ^ y2)][self.INV[x1 ^ x2]]
        b = y1 ^ self.M[m][x1]
        return m * N + b

def greedy_complete(plane, rng, start=None):
    """Extend arc to a complete cap; returns frozenset of point ids.

    Fact: a point p not in S is addable to cap S iff p is unattacked
    (no line through p contains 2 points of S). Hence repeatedly adding
    an arbitrary addable point terminates in a COMPLETE cap."""
    cnt = [0] * plane.nlines
    inS = bytearray(plane.npts)
    attacked = bytearray(plane.npts)
    S = []
    def add(p):
        S.append(p)
        inS[p] = 1
        for lid in plane.LTP[p]:
            c = cnt[lid]
            cnt[lid] = c + 1
            if c == 1:
                for q in plane.LP[lid]:
                    attacked[q] = 1
    if start:
        for p in start:
            add(p)
    while True:
        cands = [p for p in range(plane.npts) if not attacked[p] and not inS[p]]
        if not cands:
            return frozenset(S)
        add(rng.choice(cands))

def verify_complete(plane, S):
    """Impl-A verification: cap + completeness via line tables."""
    S = set(S)
    k = len(S)
    bad = 0
    for lid in range(plane.nlines):
        c = sum(1 for p in plane.LP[lid] if p in S)
        if c > 2:
            bad += 1
    incomplete = []
    for p in range(plane.npts):
        if p in S:
            continue
        ok = False
        for lid in plane.LTP[p]:
            c = sum(1 for q in plane.LP[lid] if q in S)
            if c >= 2:
                ok = True
                break
        if not ok:
            incomplete.append(p)
    return {"k": k, "lines_over2": bad, "unattacked_external": incomplete,
            "complete": bad == 0 and not incomplete}
