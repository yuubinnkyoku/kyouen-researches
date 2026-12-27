#!/usr/bin/env python3
"""Diagnostic: early ranks over F3,F5,F7,F13,F257 after small numbers of pairs."""
import json, time
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
PACK = ROOT / "research/experiments/w37-spread-pack-round6-20261226/exactcover_all.json"
raw = json.loads(PACK.read_text())
spreads = [sum(1 << int(x) for x in row) for row in raw["spreads"]]
N = np.load(ROOT / "research/experiments/w37-bminus-round24-20261227/out/N.npy").astype(np.int64)
primes = [3, 5, 7, 13, 257]

def bits(mask):
    while mask:
        lb = mask & -mask
        yield lb.bit_length() - 1
        mask ^= lb

class ModBasis:
    def __init__(self, p):
        self.p = p; self.rows = {}; self.rank = 0
        # maintain pivot list? simple dict
    def insert(self, v):
        p = self.p; x = v.copy(); rows = self.rows
        while True:
            nz = np.nonzero(x)[0]
            if nz.size == 0: return False
            c = int(nz[0]); r = rows.get(c)
            if r is None:
                inv = pow(int(x[c]), -1, p)
                if inv != 1: x = (x * inv) % p
                rows[c] = x; self.rank += 1; return True
            factor = int(x[c])
            if factor: x = (x - factor * r) % p

bases = {p: ModBasis(p) for p in primes}
t0 = time.time(); scanned = 0
marks = {100, 250, 500, 1000, 1500, 1029, 2000, 3000, 5000}
for i in range(1176):
    U = spreads[i]
    for j in range(i + 1, 1176):
        V = spreads[j]; inter = U & V; k = inter.bit_count()
        R = U ^ inter; A = V ^ inter
        scanned += 1
        v_int = np.zeros(400, dtype=np.int64)
        for c in bits(R): v_int[c] = 1
        for c in bits(A): v_int[c] = -1
        for p in primes:
            bases[p].insert((v_int % p).astype(np.int64))
        if scanned in marks:
            print(scanned, {p: bases[p].rank for p in primes}, f"{time.time()-t0:.2f}s", flush=True)
        if scanned >= 5000: break
    if scanned >= 5000: break
