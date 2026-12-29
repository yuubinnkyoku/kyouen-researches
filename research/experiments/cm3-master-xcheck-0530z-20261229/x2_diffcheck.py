#!/usr/bin/env python3
"""x2_diffcheck.py - third-party X2 for the K3693 cm3 (c=j-3) master theorem.

Direct raw-engine (engine.py H) vs claim comparison on grids strictly
wider than the published 2035z verification (check_cm3.py 104,028
cells: b<=14, m<=26, j<=11, z<=50; prove_slices.py k/m<=24, z<=26).

Sections:
  X2-1 broad main grid:  b in [1,16] x m in [max(b,2),40] x j in [0,14] x z in [0,64]
  X2-2 deep spots:       large-m band (m in {45..120 step 5}), large-j band
                         (j in {16..40}), large-z band (z in {70..200 step 10}),
                         small-b deep combos - sampled full-b sweeps
  X2-3 slice A direct:   all-ones X=(1^k), k in [0,60], z in [0,60]
  X2-4 slice S direct:   single X=(m,), m in [1,60], z in [0,60]

Claims are imported verbatim from the published kit scripts
(check_cm3.claim, prove_slices.claimA/claimS) - this file adds no
claim logic of its own. Prints per-section totals and a final
X2_TOTAL / BAD count.
"""
import os, sys
sys.setrecursionlimit(1000000)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'their-verbatim'))
import importlib.util as _ilu

def _load(name):
    spec = _ilu.spec_from_file_location(name, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'their-verbatim', name + '.py'))
    mod = _ilu.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

their_verbatim_import = _load('check_cm3')
_ps = _load('prove_slices')
claimA, claimS = _ps.claimA, _ps.claimS
from engine import H
claim = their_verbatim_import.claim

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

BAD = 0
TOT = 0

def cmp_main(b, m, j, z):
    global BAD, TOT
    X = tuple(sorted((m, b) + (1,)*j, reverse=True))
    R = m + b + 2*j + z - 3
    if R < 0:
        return
    v = H(R, X, z)
    c = claim(m, b, j, z)
    globals()['TOT'] += 1
    if v != c:
        globals()['BAD'] += 1
        print(f"X2-BAD main b={b} m={m} j={j} z={z}: engine={v} claim={c}")

def section(title, fn):
    global BAD, TOT
    t0, b0 = TOT, BAD
    fn()
    print(f"{title}: cells={TOT-t0} BAD={BAD-b0}")

# X2-1 broad main grid (chunked by b to bound the lru_cache)
def x21():
    for b in range(1, 17):
        for m in range(max(b, 2), 41):
            for j in range(0, 15):
                for z in range(0, 65):
                    cmp_main(b, m, j, z)
        H.cache_clear()
section("X2-1 broad main grid b[1,16] m[2,40] j[0,14] z[0,64]", x21)

# X2-2 deep spots
def x22():
    # large-m band, all b in [1,6], j in [0,10], z in [0,30]
    for m in range(45, 121, 5):
        for b in range(1, 7):
            for j in range(0, 11):
                for z in range(0, 31):
                    cmp_main(b, m, j, z)
        H.cache_clear()
    # large-j band (j in [15,40]), m in [2,30], b in [1,4], z in [0,24]
    for j in range(15, 41):
        for b in range(1, 5):
            for m in range(max(b, 2), 31):
                for z in range(0, 25):
                    cmp_main(b, m, j, z)
        H.cache_clear()
    # large-z band (z in [65,200] step 5), b in [1,4], m in [2,26], j in [0,8]
    for z in range(65, 201, 5):
        for b in range(1, 5):
            for m in range(max(b, 2), 27):
                for j in range(0, 9):
                    cmp_main(b, m, j, z)
        H.cache_clear()
    # deep small-b: b in [1,16], m in [41,60], j in [0,12], z in [0,40]
    for b in range(1, 17):
        for m in range(max(b, 41), 61):
            for j in range(0, 13):
                for z in range(0, 41):
                    cmp_main(b, m, j, z)
        H.cache_clear()
section("X2-2 deep spots (large m / j / z bands)", x22)

# X2-3 slice A direct vs engine: X=(1^k), R=2k+z-5
def x23():
    global BAD, TOT
    for k in range(0, 61):
        for z in range(0, 61):
            R = 2*k + z - 5
            if R < 0:
                continue
            X = (1,)*k
            v = H(R, X, z)
            c = claimA(k, z)
            TOT += 1
            if v != c:
                BAD += 1
                print(f"X2-BAD sliceA k={k} z={z}: engine={v} claim={c}")
        H.cache_clear()
section("X2-3 slice A direct k[0,60] z[0,60]", x23)

# X2-4 slice S direct vs engine: X=(m,), R=m+z-4
def x24():
    global BAD, TOT
    for m in range(1, 61):
        for z in range(0, 61):
            R = m + z - 4
            if R < 0:
                continue
            X = (m,)
            v = H(R, X, z)
            c = claimS(m, z)
            TOT += 1
            if v != c:
                BAD += 1
                print(f"X2-BAD sliceS m={m} z={z}: engine={v} claim={c}")
        H.cache_clear()
section("X2-4 slice S direct m[1,60] z[0,60]", x24)

print(f"X2_TOTAL cells={TOT} BAD={BAD}")
print("X2 ALL PASS" if BAD == 0 else "X2 FAILED")
