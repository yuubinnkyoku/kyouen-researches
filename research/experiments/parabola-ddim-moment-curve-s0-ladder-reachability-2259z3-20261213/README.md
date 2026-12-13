# Theorem R + Theorem T: universal reachability of the ladder L_k and the truncation family T_t (s0, 2259z3)

Kit date: 2026-12-13 late session (fast lane, s0 parabola moment
curve), continuation of the 2259z2 oneoff-ladder session (K2297).
Main at session start: ca42dbbb (n11 lane addendum; latest s0 items
K2296, K2297 published earlier this run).

## What this kit closes

K2297 residual task 1: "ladder reachability, universal proof
(canonical chain construction)".  K2297 proved inc(L_k(m)) =
(m+k)(m+k+2)/2 as an algebraic identity and computed the presence
interval of L_k at cap 20m on [1, 111) (absence outside proved by
inc > cap), but reachability -- whether some unit-exchange path
from the initial state W(m) actually ends at L_k(m), and with what
cumulative increment -- was open.  This kit closes it universally
and, in the process, proves the reachability side of the published
rho-achiever family B415 as a corollary of a new theorem.

1. **Theorem R (proved, universal)**.  For every k >= 0 and every
   m = k (mod 2), m >= k+2, the explicit chain

       C_k(m) = (0,0), (0,1) x k, (1,1), (j,j) x (h-2),
                j = 1 if k = 0 else 2,  h = (m-k)/2

   (k+h steps; h = 1 truncates after the (0,1) run, h = 2 drops the
   (j,j) tail) is a legal unit-exchange path W(m) -> L_k(m), every
   step has inc >= 4 > 0, and the cumulative increment telescopes
   to exactly (m+k)(m+k+2)/2.  Hence

       r(L_k(m)) = inc(L_k(m)) = (m+k)(m+k+2)/2

   for ALL valid (k, m) -- ">=" because inc is a state function
   (any path ending at L_k pays at least inc), "<=" by the chain --
   and therefore for EVERY cap C:

       L_k(m) in reachable(m, C)  <=>  C >= (m+k)(m+k+2)/2.

   Proof method: every intermediate state is an exact affine form
   in (h, k, u); every merge/non-merge and empty/nonempty decision
   along the path is verified to be (h, k, u)-uniform on its exact
   step domain by polynomial identities plus sign checks at domain
   corners (Poly3 machinery); the six lemma kinds (L0 base,
   L1g/L1f (0,1) steps, L2 bridge, L3/L4 (j,j) steps/final) stitch
   by induction; the telescope is asserted as a polynomial identity
   in (h, k) per h-case.  14 lemma instances in total (k = 0 and
   k >= 1 split wherever a merge decision depends on k, e.g. the
   L2 bridge merges {0} into {-1} iff k = 0).
2. **Corollary R1 (cap c*m presence region, proved)**.  For integer
   c >= 1: L_k(m) in reachable(m, cm) iff k <= kmax(c) :=
   floor((c-1)^2/(2c)) and k+2 <= m <= mmax_c(k) :=
   (c-1-k) + isqrt((c-1)^2 - 2ck) adjusted down to parity k.
   c = 20 reproduces the K2297 presence intervals exactly
   ([2,38], [3,35], ..., [11,11]; kmax(20) = 9): the K2297
   presence side upgrades from computed (finite enumeration on
   [1,111)) to PROVED at every m.  c = 24: kmax = 11, intervals
   [2,46], [3,43], [4,40], ..., [13,13] (12 rows, table in
   output).  kmax(c) scanned for c = 0..40.
3. **Corollary R2**.  U4 of K2296 (r(X) = inc(X), computed on
   [1, 110]) holds for ladder states at EVERY m (all k), not just
   m < 111.
4. **Theorem T (truncation family, proved, universal -- bonus
   discovery)**.  Part E of the first run showed that B415 -- the
   published rho-achiever family on [23, 110] (inc 22m-220, state
   ((-1,9),(11,m-12),(m-10,4m))) -- has canonical parent chain
   (0,0),(1,1) x 10 at every probed m: a CONSTANT-length prefix of
   the descent whose full collapse is Q.  Generalizing: for every
   t >= 0 and every m >= 2t+3,

       T_t(m) = [-1, t-1] u [t+1, m-2-t] u [m-t, 4m],
       chain (0,0), (1,1) x t   (t+1 steps, m-independent length),
       inc(T_t(m)) = 2(t+1)(m-t)   (affine, slope 2(t+1)),
       r(T_t(m)) = inc(T_t(m)),  and
       T_t(m) in reachable(m, C)  <=>  C >= 2(t+1)(m-t).

   B415 = T_10 exactly (asserted at every m in [23, 110]), so the
   achiever side of K2296's closed form rho(m) = 22m-220 on
   [23, 110] is now PROVED (reachability + inc), and at cap 20m
   the presence interval of T_10 is proved to be exactly [23, 110]
   (both ends).  T-family cap-20m region: t <= 9 unbounded (T_9
   has inc 20m-180 < cap for all m), t = 10..17 finite
   ([23,110], [25,66], [27,52], [29,45], [31,42], [33,40],
   [35,38], [37,38]), t >= 18 empty (all asserted).
5. **Unified picture (structural)**.  The single descent chain
   (0,0),(1,1),(1,1),... passes through the affine truncation
   states T_t (fixed t, integer-slope schemas -- the affine regime
   of the published 426-family pair-fit) and ends in the quadratic
   collapse states L_0 (m even) / L_1 (m odd; for odd m the pure
   descent stalls at a singleton middle block, which is exactly
   why the ladder needs the k-shifted (0,1) prefix).  The 426
   affine families and the 833 one-offs of the published boundary
   decomposition both emanate from this one object.

## Epistemic status

Theorem R (a),(b) and Theorem T: PROVED (symbolic polynomial
verification over exact step domains, induction stitching,
telescope identities).  Concrete cross-check: 1908 ladder chains
(k = 0..12, all valid m in [k+2, 300]) and 5058 T-chains
(t = 0..17) replayed with the published byte-exact
q20_extract.sym_apply, endpoint and cumulative-inc asserted on
every chain; spot checks at m = 411, 500, 1000, 1001.  Corollary
R1: proved (R + algebra), c = 20 row reproduces K2297's published
intervals.  Part C k >= 2 canon agreement (9/9) and Part E B415
canon lengths: computed observations.  K2297's m >= 111 theorem
and K2288 unaffected.  11x11 empty board: UNKNOWN, untouched;
verdicts not consumed; n11 lane not touched; generated regions
not touched; check.py/build.py not run (no repo checkout,
fast-lane convention, disclosed); user's computer unreachable
(scheduled task).

## Files

- scripts/ladder_reachability.py -- the verifier (parts S/B/C/D/E
  for Theorem R, S2/B2/C2/D2 for Theorem T).  Depends on the
  published q20 2035z machinery (byte-exact: q20_extract,
  q20_theorem, q20_boundary, q20_smallm), cap_threshold_curve.py
  (K2296 kit), and q20-patterns.json pinned as in the K2296 kit.
- output/ladder-reachability.json -- symbolic lemma inventory,
  concrete chain counts, cap-region tables (c = 20, 24, kmax
  scan), B415/T bridge data, T-family presence intervals.
- output/ladder-reachability-run1.log, run2.log -- two runs,
  byte-identical (sha256 in MANIFEST), THEOREM_R_AND_T_OK.

## Reproduce

python3 ladder_reachability.py  (in a directory containing the
q20 2035z scripts, cap_threshold_curve.py, and q20-patterns.json
pinned as in the K2296 kit).  Deterministic; two runs must be
byte-identical and end with THEOREM_R_AND_T_OK.
