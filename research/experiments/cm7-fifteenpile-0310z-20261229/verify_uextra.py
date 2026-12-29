#!/usr/bin/env python3
"""Extra independent checks for the U (fifteen-pile) closed form:
(1) random-spot anchor far outside the saturation window,
(2) automaton recursion re-validation (engine children vs automaton),
(3) saturation escalation window n<=26."""
import random
from engine import H
from Umap import U_pred
from verify_uidentity import check_window

random.seed(20261229)
bad = 0
N = 3000
for _ in range(N):
    n = random.randint(1, 40)
    w = random.randint(-10, 100)
    y = random.randint(0, 100)
    R = y + w
    if R < 0:
        continue
    if U_pred(w, n, y) != H(R, (n,) + (1,) * 14, y):
        bad += 1
        print("SPOT MISMATCH", w, n, y, U_pred(w, n, y), H(R, (n,) + (1,) * 14, y))
print(f"(1) random spot anchor: {N} samples (n<=40, -10<=w<=100, y<=100), BAD={bad}")


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


bad2 = 0
total2 = 0
for n in range(1, 13):
    for w in range(-6, 40):
        for y in range(0, 96):
            R = y + w
            if R < 0:
                continue
            if R == 0:
                ev = 0
            else:
                opts = set()
                if n >= 2:
                    opts.add(H(R - 1, (n - 1,) + (1,) * 14, y))
                opts.add(H(R - 1, (n,) + (1,) * 13, y + 1))
                if y >= 1:
                    opts.add(1 ^ H(R - 1, (n,) + (1,) * 14, y - 1))
                ev = mex(opts)
            total2 += 1
            if ev != H(R, (n,) + (1,) * 14, y):
                bad2 += 1
print(f"(2) automaton recursion: {total2} cells (n<=12, -6<=w<=39, y<=95), BAD={bad2}")

total3, bad3, sigs3, _ = check_window(26, -8, 84, 70)
print(f"(3) window n<=26, -8<=w<=84, y<=70: {total3} pts, BAD={bad3}, "
      f"signatures={len(sigs3)}")
