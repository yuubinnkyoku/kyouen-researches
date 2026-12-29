#!/usr/bin/env python3
"""Saturation escalation extension: n<=38 and n<=42 windows vs the n<=34
signature set (K3745 lesson: escalate until two consecutive +0 windows)."""
from verify_sidentity import check_window

prev = None
for (NHI, WHI, YHI) in [(34, 82, 90), (38, 86, 100), (42, 90, 110)]:
    total, bad, sigs, _ = check_window(NHI, -8, WHI, YHI)
    new = 0 if prev is None else len(sigs - prev)
    print(f"window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total} pts, BAD={bad}, "
          f"signatures={len(sigs)}, new-vs-prev={new}")
    prev = sigs if prev is None else prev | sigs
print(f"grand signatures = {len(prev)}")
