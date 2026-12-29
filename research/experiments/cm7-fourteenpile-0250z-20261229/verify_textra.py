#!/usr/bin/env python3
"""Extra independent checks for the T (fourteen-pile) closed form:
(1) random-spot anchor far outside the saturation window,
(2) automaton recursion re-validation (engine children vs automaton),
(3) saturation escalation windows n<=26 / n<=30 / n<=34."""
import random
from engine import H
from Tmap import T_pred
from verify_tidentity import check_window

random.seed(20261229)
bad = 0
N = 3000
for _ in range(N):
    n = random.randint(1, 40)
    w = random.randint(-10, 94)
    y = random.randint(0, 100)
    R = y + w
    if R < 0:
        continue
    if T_pred(w, n, y) != H(R, (n,) + (1,) * 13, y):
        bad += 1
        print("SPOT MISMATCH", w, n, y, T_pred(w, n, y), H(R, (n,) + (1,) * 13, y))
print(f"(1) random spot anchor: {N} samples (n<=40, -10<=w<=94, y<=100), BAD={bad}")


def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


bad2 = 0
total2 = 0
for n in range(1, 13):
    for w in range(-6, 38):
        for y in range(0, 90):
            R = y + w
            if R < 0:
                continue
            if R == 0:
                ev = 0
            else:
                opts = set()
                if n >= 2:
                    opts.add(H(R - 1, (n - 1,) + (1,) * 13, y))
                opts.add(H(R - 1, (n,) + (1,) * 12, y + 1))
                if y >= 1:
                    opts.add(1 ^ H(R - 1, (n,) + (1,) * 13, y - 1))
                ev = mex(opts)
            total2 += 1
            if ev != H(R, (n,) + (1,) * 13, y):
                bad2 += 1
print(f"(2) automaton recursion: {total2} cells (n<=12, -6<=w<=37, y<=89), BAD={bad2}")

prev = None
for (NHI, WHI, YHI) in [(26, 78, 70), (30, 82, 80), (34, 86, 90)]:
    total3, bad3, sigs3, _ = check_window(NHI, -8, WHI, YHI)
    new = 0 if prev is None else len(sigs3 - prev)
    print(f"(3) window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total3} pts, BAD={bad3}, "
          f"signatures={len(sigs3)}, new-vs-prev={new}")
    prev = sigs3 if prev is None else prev | sigs3
print(f"(3) saturation: grand signatures = {len(prev)}")
