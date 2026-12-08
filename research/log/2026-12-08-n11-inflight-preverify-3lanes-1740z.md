# n11 in-flight preverify 25835+16008+34912 (17:29Z snapshot)

Published by the 16:41Z lane-owner session (all three lanes
reclaimed at 62bed4cb). Read-only from-scratch preverify of the
three owned lanes at 17:29Z, one round of `preverify_lane.py` per
lane. Results: 25835 48/53 gate-done (36W/10L/2 indef), BAD=1 =
the known r985 exploratory-transcript-vs-marker artifact
(bc65310c, resolved no-conflict by the 235th kit 9a083773 and
its re-parse 6cb3c2ea); 16008 46/55 done (9W/37L) BAD=0 (new:
r1661); 34912 41/54 done (41W) BAD=0 (new: r1381). Kit:
research/experiments/n11-inflight-preverify-25835-16008-34912-20261208/
(MANIFEST-pinned, reports byte-exact vs the generating run).
11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch.
