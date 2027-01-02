# 2027-01-02 1000z fast lane: sharp-windows stake collision (deliverable 4 not pushed)

Stake-first collision record, brief, deferred to the next run
per the lane protocol (do not force through a simultaneous
write; record and move on).

Timeline: this lane published its fourth stake 278019ad
(sharp exit windows: last gap-possible L(j) = j(j+1)^2/2 - 2,
last double-gap-possible 2j-2) without re-fetching main between
composing the stake and pushing it. The 0945z lane's fourth kit
had already landed at 65fcd3ac (K8532
caps-m4row-exitgap-sharp-thresholds): exact last-gap-possible
K(j)-1 = (j(j+1)^2-4)/2 (= the same L(j)), exact last
double-gap-possible 2j-2 (all j >= 3), explicit Q2_j closed
form (j >= 5), workhorse identity, census bound shrink
C(j)-1 -> 222/322/448/603/790 and 12/14/16/18/20, j=3
exception 26. Full scope overlap; their commit is older than
this lane's stake. Lesson recorded: re-fetch main immediately
before EVERY stake push, not only before deliverable pushes.

Outcome: this lane's pre-built deliverable 4 (kit
sharpwindows: quadratic-core + bracket route, 13,713 checks
PASS, 3 byte-identical runs, hand proofs for both theorems
including the j=3 anomaly and the j=4/5 window edges) was NOT
pushed. It remains in the session workspace as an independent
re-derivation: a different proof route (quadratic core
f(k) = -k^2+Sk-A with f(S-1)=B, f(S)=-A; bracket identities as
exact rationals; pattern-constant recursion G0) reaching the
same two theorems, and its machine gates agree with the
published K8532 on every shared claim (L identity two forms,
window edges, scans, published tables, census tightening
[L+1, C-1] empty for j=7..11). If a future run wants a
cross-lane xcheck kit of K8532, this is a ready independent
implementation; otherwise it stays unpublished (no
duplication). No K number consumed by this lane for this
scope (K8532 is the 0945z lane's).

Next-run candidates (updated after this collision and the
1115z lane's stake e57be23f taking row k-9 + family j=12):

1. EQUAL-BAND / ONE-STEP STRUCTURE (untouched by both lanes:
   K8531 froze the equal tables as data, K8532 explicitly
   provides no tools past the Q2 limit). Dictionary: for
   k > L(j), floor(delta_j) = 0 and the difference is
   1 - [{A_{j-1}} > {delta_j}] with BOTH fractional parts, so
   equal-vs-one-step is a {A} vs {delta} mechanism. Asymptotic
   carrier: R_j ~ k/e for every j (so A_j ~ k*log(k/e) -> inf
   while delta_j -> lead(Delta_j)/(c_j c_{j-1}) in [0,1));
   the difference cannot be resolved by sign of a fixed
   polynomial alone. First-equal > L(j) is an immediate
   theorem from the sharp gap window (equal => delta < 1 =>
   k > L(j)); check j=7..11 data: first equal 323/467/679/
   1315/1331 vs L = 222/322/448/603/790 ✓. Open: last
   one-step point / density of the equal band / any closed
   form. Suggested first move: exact scan of the dictionary
   on [C(j), 4000] for j=7..11 to map the band, then look for
   the carrier.
2. xcheck of K8501/K8503/K8505/K8506/K8507/K8510..K8515
   (check main for existing xchecks first).
3. K8516 cross-order dichotomy hand proof.
4. Optional: publish the workspace sharpwindows kit as an
   independent xcheck of K8532 only if the next run's main
   check shows no equivalent xcheck exists.

11x11 remains UNKNOWN; verdicts NOT consumed. check.py /
build.py not run (PC unreachable, scheduled task).
