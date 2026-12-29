#!/usr/bin/env python3
"""Saturation escalation extension: n<=38 window vs the n<=34 signature set."""
from verify_ridentity import check_window

prev = None
for (NHI, WHI, YHI) in [(34, 78, 90), (38, 82, 100)]:
    total, bad, sigs, _ = check_window(NHI, -8, WHI, YHI)
    new = 0 if prev is None else len(sigs - prev)
    print(f"window n<={NHI}, -8<=w<={WHI}, y<={YHI}: {total} pts, BAD={bad}, "
          f"signatures={len(sigs)}, new-vs-prev={new}")
    prev = sigs if prev is None else prev | sigs
print(f"grand signatures = {len(prev)}")
