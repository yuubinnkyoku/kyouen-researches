# 2027-01-02 1300z fast lane stake: equal-band / one-step structure mapping (exit-delta asymptotics + exact census extension to k=4000, j=3..11)

Claim (before any computation): the EQUAL-BAND / ONE-STEP
STRUCTURE work named as candidate 1 by the 1000z fast lane
session (untouched by both lanes at that time; K8531 froze the
equal tables as data and explicitly deferred the structure;
K8532 explicitly provides "Q2-limit tools only, no tools for
the trichotomy break"):

1. EXIT-DELTA ASYMPTOTICS THEOREM (hand proof, pattern family,
   general j >= 3):
   delta_j(k) = log(R_{j-1}/R_j)/log(k/(k-1)) converges to
   rho_j = 1 - 1/(c_j c_{j-1}) = 1 - 2/((j+1)(j+2)),
   because lead(Delta_j) = c_j c_{j-1} - 1 (from the published
   parity constants c_j e_{j-1} = j+2, c_{j-1} e_j = j+1 and
   the published staircase family form Delta_j =
   (N_j - 1) k^{j-1} + 2j (k^{j-2} + ... + k^2) + (3j+2) k
   - (j^2 - 1), N_j = c_j c_{j-1}).
   First-order coefficient (exact rational, hand-derived):
   delta_j(k) = rho_j + beta_j/k + O(k^-2) with
   beta_j = (j-1) - 1/(2 N_j) + (2j+3)/(2 N_j^2) > 0 (j >= 4;
   j = 3 variant), so delta_j approaches rho_j FROM ABOVE and
   the post-gap equal threshold 1 - delta_j(k) rises to
   1/N_j = 2/((j+1)(j+2)) FROM BELOW.
   Corollary (carrier): for k > K(j)-1 (published sharp gap
   window), equal <=> {A_j(k)} < 1 - delta_j(k), so the equal
   density is governed by the shrinking deficit
   1/N_j - beta_j/k; this quantitatively explains the observed
   equal-count deficits (e.g. j=7 census 3 equals in 272
   post-gap points vs 7.6 = 272/36 naive, but 2.8 predicted
   with the beta_7 ln-window correction).

2. EXACT CENSUS EXTENSION (computed, fail-closed kit):
   the K8527 (j=3..6, k=9..200) and K8531 (j=7..11,
   k=12..C(j)-1) class-law censuses extended to k = 4000:
   - j = 3..6: k = 201..4000 (3800 points each)
   - j = 7..11: k = C(j)..4000 (C = 495/745/1067/1470/1963)
   all decisions exact integer comparisons (dictionary
   prediction floor(delta)+1-[{A_{j-1}}>{delta}] == integer
   exit difference N_{j-1}* - N_j* at every point; Q_j < 0,
   Q2_j < 0, A > 0, no-tie verified per point; the whole scan
   is in the published gap-free region so the classes are
   exactly {equal, one-step}).

3. EQUAL-BAND MAP (computed): extended equal tables for
   j = 3..11 to k = 4000, one-step run-length structure,
   consecutive-equal pairs, per-window densities vs the
   1/N_j - beta_j ln-window prediction, and the EXACT
   delta-vs-rho sign map (delta_j(k) > rho_j verified as an
   exact integer comparison (R_{j-1}/R_j)^{N_j} vs
   (k/(k-1))^{N_j - 1} at every scan point).

Scope (kit + K-items + log to follow in this lane):
- research/experiments/caps-m4row-equalband-j311-20270102/
- two knowledge items (next free K numbers at push time;
  K8537 is the current maximum on main)
- research/log/2027-01-02-1300z-fast-lane-caps-m4-equalband.md

Basis: 1000z session candidate list item 1 named this exact
work (equal-band/one-step structure, "both lanes not
started"); main checked at f6c22458, 2027-01-02T13:01:29Z -
no overlapping kit, item, or stake exists (the 1115z fast
lane is on row k-10/k-11 exit laws, the 0945z lane closed at
K8532, long-term lanes are on n11 batteries).

11x11 empty board UNKNOWN
Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right.
