"""Sanity checks + ILP timing, all three q."""
import time
import random
import sys
sys.path.insert(0, "research/experiments/w37-k53-20261202/independent_dp_plus_f")
from dpz import *

T0 = time.time()
CASES = [
    (7, "research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt"),
    (5, "research/experiments/w35-close-k1-tau-20261201/independent_tau/board.txt"),
    (3, None),
]
rng = random.Random(1)
for q, path in CASES:
    if path:
        npnt, lines = load_board(path)
    else:
        npnt, lines = build_board(q)
    B = Board(npnt, lines)
    D, x, y = double_plane(npnt, lines)
    outside = [p for p in range(npnt) if p not in D]
    print(f"q={q}: pts={npnt} lines={len(lines)} x={x} y={y} |D|={len(D)} expect={2*q*q+q+1} |outside|={len(outside)} expect={npnt-(2*q*q+q+1)}")
    print("   line sizes:", sorted({len(L) for L in lines}))
    t = time.time()
    dis = B.disjoint_lines(D)
    print(f"   lines disjoint from D: {len(dis)}  ({time.time()-t:.2f}s)")
    t = time.time()
    v, C = B.min_blocking(D)
    print(f"   min blocking inside D = {v} (expect q^2+q-1 = {q*q+q-1}) verifies={is_blocking(C,lines)} time={time.time()-t:.2f}s")
    for f in (1, 7, 20):
        Z = random_Z(outside, f, rng)
        t = time.time()
        v, C = B.min_blocking(D | set(Z))
        dt = time.time() - t
        ok = (v is None) or (is_blocking(C, lines) and len(C) == v)
        print(f"   f={f}: min={v} time={dt:.2f}s verify={ok}")
print("total", round(time.time() - T0, 1), "s")
