#!/usr/bin/env python3
"""Direct anchor: I_pred vs pinned engine over a wide window.
I_w(n,y) = H(y+w, (n,1,1,1,1), y)."""
from engine import H
from imap import I_pred

# window: n in 1..NHI, w in WLO..WHI, y in 0..YHI (only R>=0 cells)
NHI, WLO, WHI, YHI = 22, -8, 36, 60

bad = 0
total = 0
examples = []
for n in range(1, NHI + 1):
    for w in range(WLO, WHI + 1):
        for y in range(0, YHI + 1):
            R = y + w
            if R < 0:
                continue
            total += 1
            iv = I_pred(w, n, y)
            ev = H(R, (n, 1, 1, 1, 1), y)
            if iv != ev:
                bad += 1
                if len(examples) < 15:
                    examples.append((w, n, y, iv, ev))
print(f"ANCHOR n<={NHI}, {WLO}<=w<={WHI}, y<={YHI}: {total} cells, BAD={bad}")
for e in examples:
    print("  MISMATCH w,n,y =", e[:3], " pred =", e[3], " engine =", e[4])
