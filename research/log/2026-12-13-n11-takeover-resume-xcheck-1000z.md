# n11 takeover-resume zero-loss xcheck (1000z, 2026-12-13)

Third-party read-only verification that the ~11:03-11:06Z container
reclaim + 1100z takeover relaunches of the 4137 / 7791 / 20418 lanes
lost ZERO completed passes. Every completed gate battery line and
third-pair line in each lane driver log (146 lines total) was
re-derived from the lane raw files only (per-pass replay fields 4-8,
`.done` markers, third A/B node-identity on fields 1-8,10-):
MATCH=146 BAD=0, anomalies 0, SKIP-scan counts consistent with the
takeover claims (20418: 24 SKIPs = 25 done minus mid-third r8218;
7791: 31 = 56-25; 4137: 34). Kit:
`research/experiments/n11-takeover-resume-xcheck-1000z-20261213/`.

Context: the 1000z session's own 20418/7791 lanes were taken over by
1100z with published claims (`6c05e44b`, `7487340e`, `e0f0f977`);
this xcheck is the original owner's independent confirmation that the
takeovers were resume-safe. The 16513 lane (1000z-owned, prereg
`840bbf19`) survived the reclaim and continues in flight; its r695
thirdx-100M battery per the prereg started 11:16:38Z.

Verdicts NOT consumed; adoption-pending scratch; WIN/LOSS adjudication
chain-owner only; 11x11 empty board UNKNOWN.
