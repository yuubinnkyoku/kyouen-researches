# 2027-01-02 1345z fast lane stake: e^9 crossing census extension (k=4001..9050) + carrier advance theorem (claim-first)

Claim (before any computation), two deliverables building
directly on the 1300z fast lane's equal-band census (K8541,
778b58e9) and rotation follow-up (c8156ad6):

1. CARRIER ADVANCE THEOREM (hand proof, pattern family,
   general j >= 3, same assumption class as K8540):
   A_{j-1}(k) = ln R_{j-1}(k)/L(k) has the explicit asymptotic
   A_{j-1}(k) = k ln k - k - (ln k)/2 + C_j
   + (B_j - (ln k)/12)/k + O_j((ln k)/k^2),
   with EXACT rational constants C_j = 1 + g1_j = 2 - j -
   e_{j-1}/c_{j-1} and B_j = g2_j - g1_j/2, where g1, g2 are
   the first two series coefficients of
   ln G_j(x), G_j = (1-(j-1)x)/(1+(e_{j-1}/c_{j-1})(x+...+
   x^{j-2})), x = 1/k (machine-extracted exact rationals,
   independent two-route check like the K8540 beta gate).
   CONSEQUENCE (the rotation core, upgrading follow-up L1
   from heuristic to theorem):
   alpha_j(k) := A_{j-1}(k+1) - A_{j-1}(k)
   = ln k + ((ln k)/12 - B_j)/k^2 + O_j((ln k)/k^3),
   so the carrier fractional part {A_{j-1}} advances by
   ln k (mod 1) with a j-DEPENDENT correction only of order
   (ln k)/k^2 - explaining the computed j-independence of
   the integer-crossing pairs (404/405, 1097/1098, 2981/
   2982 identical for j=3,7,11) and predicting the same
   universality for the next crossing e^9 ~ 8103.
   Machine echo: cancellation-free float route (log1p forms)
   on scan points; ratio to the predicted second-order term.

2. e^9 CROSSING CENSUS EXTENSION + FALSIFIABLE PREDICTION TEST
   (computed, fail-closed kit): the K8541 equal-band census
   extended from k = 4000 to k = 9050 for j = 3..11
   (45,450 new points, exact integer decisions only, same
   per-point gates: class law, Q_j < 0, Q2_j < 0, A > 0,
   no-tie, floor(delta) = 0, delta > rho exact sign), testing
   the falsifiable prediction published at c8156ad6:
   - an equal-run cluster straddling k ~ 8103 (crossing of
     alpha = 9) for every row j = 3..11 (a row with NO equal
     point in its |eps| < 1-delta_j band would REFUTE the
     cluster part),
   - two sweep families with run lengths (1-delta_j)/|eps|,
   - a possible single long run up to ~sqrt(2 e^9 (1-delta_j))
     (~40 for j=3) for the row(s) whose stall phase lands
     inside the window,
   - the no-run law extension (no consecutive-equal pair with
     |eps| >= 1-delta_j) on the new data.
   Full structure stats (equal tables to 9050, densities,
   consecutive-equal runs, max one-step runs) recorded as
   frozen tables; join gate re-derives published K8541
   sub-windows with the new kit's machinery.

Scope (kit + K-items + log to follow in this lane):
- research/experiments/caps-m4row-e9cross-20270102/
- two knowledge items (next free K numbers at push time;
  K8541 is the current maximum on main)
- research/log/2027-01-02-1345z-fast-lane-caps-m4-e9cross.md

Basis: the 1300z follow-up (c8156ad6, 13:43:22Z) published
the falsifiable e^9 prediction and named the scan a cheap
post-processing target; main checked at 525c6114 (2027-01-02T13:44:56Z) - no overlapping kit, item, or
stake exists (the 1115z fast lane staked row k-12 + family
law j=15 + dominance window j=15 at 3adf7927; the 1300z lane
closed its follow-up; long-term lanes are on n11 batteries).

11x11 empty board UNKNOWN
Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right.
