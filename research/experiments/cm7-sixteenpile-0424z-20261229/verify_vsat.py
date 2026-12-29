#!/usr/bin/env python3
"""Saturation escalation extension: n<=30 / n<=34 / n<=38 / n<=42 windows,
each vs the accumulated signature set (K3745/K3746/K3747/K3748 lesson:
escalate until +0 repeats twice)."""
from verify_videntity import check_window

prev = None
for (NHI, WHI, YHI) in [(30, 94, 80), (34, 100, 90), (38, 106, 100), (42, 112, 110)]:
    total, bad, sigs, _ = check_window(NHI, -8, WHI, YHI)
    new = 0 if prev is None else len(sigs - prev)
    print(f"window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total} pts, BAD={bad}, "
          f"signatures={len(sigs)}, new-vs-prev={new}")
    prev = sigs if prev is None else prev | sigs
print(f"grand signatures = {len(prev)}")
