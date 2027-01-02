# 2027-01-02 1300z fast lane: e^9 cluster prediction VERIFIED in-session (record 74-run)

Verification of the falsifiable prediction published at c8156ad6
(rotation follow-up log), run in the same session. The prediction:
a scan around k ~ e^9 = 8103.1 should show, for every row j = 3..11,
an equal-run cluster straddling the alpha = 9 crossing, with two
sweep families of run lengths (1 - delta_j)/|eps| on each side and,
for the row whose stall phase lands inside the window, a single
long run of half-width up to sqrt(2 e^9 (1 - delta_j)) (~40 for
j = 3).

## Test

Window k = 7650..8500 (851 points per row), all nine rows
j = 3..11, 7,659 points total. EVERY point passed the full exact
invariant set of the published K8541 census (class law prediction
== integer exit difference, Q_j < 0, Q2_j < 0, A > 0 both rows, no
tie, floor(delta) = 0, exact delta > rho sign +1, margin >= 5e-10):
zero failures. This also extends the exact class-law census band
to k = 8500 (beyond the published k = 4000) on this window.

## Results (exact equal data; analysis layer float-heuristic)

**Crossing (computed).** alpha(k) = A_{j-1}(k+1) - A_{j-1}(k)
crosses 9 between k = 8103 (alpha = 8.99999) and k = 8104
(alpha = 9.00011); stall center k* ~ 8103.5, next to
e^9 = 8103.1. j-independent as predicted.

**THE RECORD STALL RUN (exact).** j = 3: one run of **74
consecutive equal points, 8067-8140** — the longest consecutive
equal run ever recorded in this program (previous record 6, at
e^8). The run is exactly centered on the stall: 8103.5 - 8067 =
8140 - 8103.5 = 36.5. The quadratic stall model {A}(k) ~ v +
(k - k*)^2/(2 k*) with exit at wrap gives 1 - v = 36.5^2/(2*8103.5)
= 0.082, so the stall phase v ~ 0.918 landed inside the equal
window (delta_3 ~ 0.9003), as predicted for exactly one lucky row
(per-row probability ~ 1 - delta_j ~ 10%). All other rows
(j = 4..11) have ZERO equal points in the stall zone 8095..8115:
their stall phase landed outside the window, as predicted.

**Mirror sweep families (exact).** Every row j = 4..9 shows the
predicted two-sided sweep structure converging to the crossing as
j grows (run starts on the minus side / plus side):
j=4: 7978-7981 / 8226-8230; j=5: 7982-7985 / 8223-8225;
j=6: 7986-7987 / 8221-8222; j=7: 7988-7989 / 8219-8220;
j=8: (phase miss) / 8217-8218; j=9: 7991-7992 / (phase miss);
j=10, j=11: no runs (window width 0.0140/0.0116 vs minimum
|eps| ~ 0.0139 — single equal points only), all consistent with
the law. The same convergence pattern appeared at e^8
(j=3: 2930/3028 -> j=9: 2950/3012).

**Run-length law (computed on exact data).** All 53 runs: length
vs (1 - delta_j)/|eps(start)| agree within ~1 (e.g. j=3
7972-7977: len 6, pred 6.11; 8231-8236: len 6, pred 6.36; j=4
7978-7981: len 4, pred 4.26; 8226-8230: len 5, pred 4.40). The
only exception is the stall run itself (74 vs naive 22.3), where
the constant-eps law does not apply — the quadratic stall model
replaces it, and 74 is inside the predicted envelope
(half-width 36.5 <= sqrt(2 e^9 (1 - delta_3)) ~ 40).

**No-run law (computed on exact data).** Zero consecutive-equal
pairs with |eps| >= 1 - delta_j across all 9 rows (0 violations).

## Equal counts in the window (exact, for the record)

j=3: 139, j=4: 45, j=5: 34, j=6: 23, j=7: 19, j=8: 15, j=9: 9,
j=10: 16, j=11: 5. The j=3 count (139/851 = 16.3%) far exceeds
the 1/N_3 = 10% baseline because the stall run alone contributes
74 points — a graphic demonstration of why the ln-window count
heuristic must fail near crossings (K8541 component 3, L5 of the
rotation log).

## Disclosure

The first attempt ran the two scan lanes in parallel inside one
300-s bash call and was killed at the cap; the subsequent
environment reset wiped the local workspace (nothing published
was affected; the published kit was re-fetched from main, blob
SHA ecb4c36b... re-verified, and the scan rerun sequentially,
155 s + 194 s). "Only time was lost."

## Status labels

- Equal/run data and all per-point invariants: exact (big-integer
  arithmetic, same invariant set as the published K8541 census).
- Crossing positions, eps, stall phase: float analysis layer,
  heuristic labels as in the rotation log.
- Next falsifiable prediction: the e^10 ~ 22026 crossing; a
  window scan around it should show the same structure, with the
  lucky-row stall run of half-width up to sqrt(2 e^10 (1-delta_j))
  (~66 for j=3).
- 11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
  adjudication is the chain owner's exclusive right.
