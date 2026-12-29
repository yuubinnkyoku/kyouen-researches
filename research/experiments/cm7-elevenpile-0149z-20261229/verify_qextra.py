#!/usr/bin/env python3
"""Extra independent checks for the P (eleven-pile) closed form:
(1) random-spot anchor far outside the saturation window,
(2) automaton recursion re-validation (engine children vs automaton),
(3) saturation escalation windows n<=26 / n<=30 / n<=34 (the final-step
    signature (E,'O18'/'Z18') first appears at n<=26; 345 stable thereafter)."""
import random
from engine import H
from Qmap import Q_pred
from verify_qidentity import check_window

random.seed(20261229)
bad = 0
N = 3000
for _ in range(N):
    n = random.randint(1, 40)
    w = random.randint(-10, 82)
    y = random.randint(0, 100)
    R = y + w
    if R < 0:
        continue
    if Q_pred(w, n, y) != H(R, (n,) + (1,) * 10, y):
        bad += 1
        print("SPOT MISMATCH", w, n, y, Q_pred(w, n, y), H(R, (n,) + (1,) * 10, y))
print(f"(1) random spot anchor: {N} samples (n<=40, -10<=w<=82, y<=100), BAD={bad}")


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


bad2 = 0
total2 = 0
for n in range(1, 12):
    for w in range(-6, 32):
        for y in range(0, 90):
            R = y + w
            if R < 0:
                continue
            if R == 0:
                ev = 0
            else:
                opts = set()
                if n >= 2:
                    opts.add(H(R - 1, (n - 1,) + (1,) * 10, y))
                opts.add(H(R - 1, (n,) + (1,) * 9, y + 1))
                if y >= 1:
                    opts.add(1 ^ H(R - 1, (n,) + (1,) * 10, y - 1))
                ev = mex(opts)
            total2 += 1
            if ev != H(R, (n,) + (1,) * 10, y):
                bad2 += 1
print(f"(2) automaton recursion: {total2} cells (n<=11, -6<=w<=31, y<=89), BAD={bad2}")

prev = None
for (NHI, WHI, YHI) in [(26, 66, 70), (30, 70, 80), (34, 74, 90)]:
    total3, bad3, sigs3, _ = check_window(NHI, -8, WHI, YHI)
    new = 0 if prev is None else len(sigs3 - prev)
    print(f"(3) window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total3} pts, BAD={bad3}, "
          f"signatures={len(sigs3)}, new-vs-prev={new}")
    prev = sigs3 if prev is None else prev | sigs3
print(f"(3) saturation: grand signatures = {len(prev)}")
