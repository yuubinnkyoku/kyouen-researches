# 2027-01-02 1300z fast lane: caps m4 equal-band / one-step structure (exit-delta asymptotics + k=4000 census)

Stake-first: `research/log/2027-01-02-1300z-fast-lane-caps-m4-equalband-stake.md`
(stake commit 442f6ae7, 13:08:06Z) claimed the equal-band/one-step
structure mapping — 1000z candidate list item 1, flagged untouched
in the 1000z collision record ba87669, untouched by the 0945z
(K8530/K8532), 1115z (row k−9/10/11 kits, K8533..K8539) and
long-term lanes. Verified against main at 2b8eba4 (13:26Z) before
publishing: no other lane has touched exit-delta asymptotics or the
equal band; K8537 (lattice), K8538/K8539 (row k−11 lane) taken, so
this session mints K8540/K8541 (renumbered from the stake's planned
K8538/K8539 — the 1115z lane minted those at 13:09Z, one minute
after this session's stake; disclosed here).

## What was done

1. Theory (hand, pre-kit): the exit-delta limit
   delta_j -> rho_j = 1 - 2/((j+1)(j+2)) and the first-order
   coefficient beta_j = (j-1) - 1/(2N_j) + (2j+3)/(2N_j^2)
   (j=3: 499/200), derived from the K8524 general staircase identity
   (lead Delta = N-1, a_1 = 2j) and the denominator top coefficients
   (b_0, b_1) = (N, -Nj+(j+2)); beta_j > 0, so delta approaches rho
   from ABOVE and the equal threshold rises to 1/N_j from below.
2. Kit `research/experiments/caps-m4row-equalband-j311-20270102/`:
   chunked exact scan (29,465 points: j=3..6 k=201..4000, j=7..11
   k=C(j)..4000, all beyond the K8532 last-gap-possible bounds) +
   fail-closed verify (P0 blob pins, P1 441-row closed-form anchor
   j=3..11 at base k+12, G1 identity, G3 asymptotics incl. two-route
   beta and the exact delta-vs-rho sign map, G4 join against the
   pinned K8527/K8531 census tables, G2 census extension with
   frozen aggregate tables, G5 structure, G6 tamper 7/7).
3. Kit run: ALL PASS, 448,929 checks; fresh-cold rerun from an empty
   parts directory byte-identical (report + parts; report md5
   53316be1ea05281c47ab397839058504). Scan ~2.5 min on
   2 lanes, verify ~45 s.

## Headline results

- **Exit-delta asymptotics theorem (proved, K8540)**:
  delta_j(k) = rho_j + beta_j/k + O(k^-2) for all j >= 3 under the
  family closed forms, beta_j > 0. Machine echo: exact sign
  delta_j(k) > rho_j verified at ALL 29,465 scan points (0
  exceptions), beta by independent series extraction j=3..11.
- **Census extension (computed, K8541)**: class law
  prediction == integer exit difference at every scan point (0
  mismatches); classes exactly {equal, one-step}; per-point exact
  Q_j<0, Q2_j<0, A>0, no tie, floor(delta)=0 both routes.
- **Equal-band map**: 1,110 equal points total
  (335/248/157/126/86/58/53/34/13 for j=3..11); densities all
  below 1/N_j (consistent with the theorem); CONSECUTIVE-EQUAL RUNS
  (max 6 at j=3: 2930-2935, 3028-3033) with a k~2900-3100 cluster
  appearing in every row j=3..9; max one-step runs 92..455.
- **ln-window heuristic bounded**: the first-order count prediction
  errs by up to ~25-46% (j=3: 372.5 predicted vs 335 observed;
  j=9: 42.8 vs 53; j=11: 19.0 vs 13) — {A_{j-1}(k)} is a
  rotation-like orbit, not equidistributed; recorded as heuristic,
  NOT a theorem.
- **Join**: published censuses (K8527 j=3..6 k=9..200, K8531
  j=7..11 k=12..C(j)-1) re-derived with this kit's machinery and
  matched byte-for-byte against the pinned frozen tables.

## Connection to other lanes

- The 1115z lane's machine-verified Delta_12/Delta_13/Delta_14
  staircase identities (K8533/K8534/K8539) are instances of the
  K8524 general identity used as input here; their j=15
  preregistration (c_15=17, e_15=2) gives the prediction
  rho_15 = 1 - 2/272 = 135/136 and
  beta_15 = 14 - 1/272 + 33/(2*136^2) for their row k−12 kit.
- The k~2900-3100 consecutive-equal cluster and the exact
  delta-vs-rho sign map give the long-term lanes a cheap
  post-processing target (equal points are exactly the sign
  condition {A_{j-1}} > delta_j; no dictionary queries needed).

## Not claimed

- The family closed forms remain machine-verified (j<=14); the
  theorems are conditional on them, same caveat class as K8524.
- No equidistribution claims; density quantification beyond
  "density < 1/N_j on the scanned range" is heuristic.
- 11x11 empty board UNKNOWN, verdicts NOT consumed, WIN/LOSS
  adjudication is the chain owner's exclusive right.
- check.py / build.py not run (PC unreachable in this session).
