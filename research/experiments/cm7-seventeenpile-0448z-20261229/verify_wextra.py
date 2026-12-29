#!/usr/bin/env python3
"""Extra independent checks for the W (seventeen-pile) closed form:
(1) random-spot anchor far outside the saturation window,
(2) automaton recursion re-validation (engine children vs automaton),
(3) saturation escalation window n<=26.
Memory-bounded: engine cache cleared per n / per sample batch."""
import random
from engine import H
from Wmap import W_pred
from verify_widentity import check_window

random.seed(20261229)
bad = 0
N = 3000
done = 0
for _ in range(N):
    n = random.randint(1, 40)
    w = random.randint(-10, 100)
    y = random.randint(0, 100)
    R = y + w
    if R < 0:
        continue
    done += 1
    if W_pred(w, n, y) != H(R, (n,) + (1,) * 16, y):
        bad += 1
        print("SPOT MISMATCH", w, n, y, W_pred(w, n, y), H(R, (n,) + (1,) * 16, y))
    if done % 100 == 0:
        H.cache_clear()
print(f"(1) random spot anchor: {done} samples (n<=40, -10<=w<=100, y<=100), BAD={bad}")


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


bad2 = 0
total2 = 0
for n in range(1, 13):
    for w in range(-6, 42):
        for y in range(0, 96):
            R = y + w
            if R < 0:
                continue
            if R == 0:
                ev = 0
            else:
                opts = set()
                if n >= 2:
                    opts.add(H(R - 1, (n - 1,) + (1,) * 16, y))
                opts.add(H(R - 1, (n,) + (1,) * 15, y + 1))
                if y >= 1:
                    opts.add(1 ^ H(R - 1, (n,) + (1,) * 16, y - 1))
                ev = mex(opts)
            total2 += 1
            if ev != H(R, (n,) + (1,) * 16, y):
                bad2 += 1
    H.cache_clear()
print(f"(2) automaton recursion: {total2} cells (n<=12, -6<=w<=41, y<=95), BAD={bad2}")

total3, bad3, sigs3, _ = check_window(26, -8, 90, 70)
print(f"(3) window n<=26, -8<=w<=90, y<=70: {total3} pts, BAD={bad3}, "
      f"signatures={len(sigs3)}")
