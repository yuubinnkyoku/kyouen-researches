# 2026-12-13 s0 cap threshold curve (2259z fast-lane session)

Session: 2026-12-13 22:59Z fast lane (s0 parabola moment curve), hourly
run.  Repo main at start: 4cc598c7 (n11 4137 residue esc kit, 22:48Z).
No newer s0 session log existed (latest: 2212z capfilter-unification).
K number confirmed free at push time (K2295 was the latest published
item; commit-message scan showed no K2296).

## What was done

K2295 (Theorem U2) left the per-cap tight thresholds open.  This
session closed that question completely and uncovered the structure
behind it.  One new verifier (cap_threshold_curve.py, 6 stages) on top
of the byte-exact q20 2035z machinery (4 verbatim scripts + the
pinned patterns JSON):

1. **Theorem U3 (threshold curve)**: for all 23 cap forms
   (kappa*m, kappa in [0,20]; 14m-70; 14m-14) the sharp threshold
   M(C) with reachable(m, C(m)) = S20(m) ∩ {inc <= C(m)} for all
   m >= M(C).  Closed forms found and asserted:
   M(k*m) = 2k-1 for k in [2,13] (binding: the quadratic family Q at
   m = 2k-2 with inc = k*m exactly), M(k*m) = floor(220/(22-k))+1 for
   k in [14,20] (binding: family B415 = 22m-220 = the [33,111)
   inventory's B119), M(14m-70) = 19, M(14m-14) = 26.  M(20m) = 111
   reproduces the Q20 tight threshold.  Corollary: the K2295
   identifications S41 = S20∩{inc<=14m-70} / S54 = S20∩{inc<=14m-14}
   extend down to the FULL Theorem Q / Q' ranges (m >= 22 / m >= 50).
2. **Theorem U4 (pure value filter at every m)**: minimax analysis
   (Dijkstra, r(X) = minimal reachable cap) over all m in [1,110]:
   r(X) == inc(X) for EVERY inventory state, 0 exceptions.  So
   reachable(m, C) = {X in reachable(m, 20m): inc(X) <= C} for every
   m in [1,110] and ALL caps at once; m >= 111 by U2.  The cap never
   restructures the reachable set at any m; the U2 threshold 111 is
   purely the death of boundary states.  0 missing states over the
   whole scan (the inclusion side never fails, even at m where the
   canonical chains are invalid/non-monotone).
3. **rho (boundary entry spectrum) closed form**: rho(1)=10
   (sporadic); rho(m) = m(m+2)/2 on even m in [2,22] (family Q,
   unique achiever); (m+1)(m+3)/2 on odd m in [3,21] (family Q~,
   unique); 22m-220 on [23,110] (B415, unique); +infinity beyond.
   Master equation M(C) = 1 + max{m: C(m) >= rho(m)} reproduces the
   whole curve (asserted for all 23 forms).
4. **Families Q / Q~ (first NON-AFFINE state families)**: the rho
   achievers on [2,22] are two quadratic-inc families,
   Q(m) = {-1} ∪ [0, m/2-2] ∪ [m/2+1, 4m] (even m, inc = m(m+2)/2,
   chain (0,0)+(1,1)x(m/2-1), present at every even m in [2,38],
   absent for m >= 40 by inc > cap) and Q~(m) = {-2} ∪ [0,(m-5)/2] ∪
   [(m+1)/2, 4m] (odd m, inc = (m+1)(m+3)/2, chain
   (0,0),(0,1),(1,1),(2,2)x(h-2), present at every odd m in [3,35]).
   Both are one-offs in the published 426+833 decomposition (the
   affine pair-fit cannot see single-parity families), so 36 of the
   833 one-offs are members of these two families.  Inc formulas
   proved by algebra (sum-of-squares telescopes, machine-checked
   exactly at every m of the domains).
5. **Lemma M (monotone chains)**: the 1,409 chain step forms are all
   non-negative for m >= 18 (m_mono; min step value at 111 = 186,
   G1 reproduction); concrete scan [1,112]: every chain valid AND
   monotone from m >= 21.  (U4 shows the inclusion holds from m = 1.)

## Verification discipline

- All scripts re-fetched from the published kit and sha256-pinned
  (q20_extract / q20_theorem / q20_boundary / q20_smallm byte-identical
  to the 2035z kit; q20-patterns.json pin 1900c3ea...).
- Boundary decomposition regenerated verbatim (426 families + 833
  one-offs, 0 phantoms, per-m exact) — reproduces K2288 §3b.
- 2 runs byte-identical (logs sha256
  9644977b61d865db25eb79c371725939934217c13c3b597288c3057da3b62923);
  JSON output deterministic.
- U2 corroboration at m = 111, 112 for every cap form (BFS-level
  independent check of the published theorem at these caps).
- Dijkstra vs BFS set-equality spot checks (two independent
  algorithms) at 23 caps x 8 sample m.

## Failures / course corrections during the session

- chain_concrete initially compared the walked state against the
  pattern's FORM schema instead of schema_eval(schema, m): all 207
  chains falsely "invalid" at every m; fixed by evaluating the schema.
- Q_state initially built {−1} ∪ [0, m/2−2] as two separate blocks;
  they are adjacent and merge into (−1, m/2−2) for m >= 4 (canonical
  block tuple); fixed after the m=4 assertion tripped.
- First probe of the odd-m rho achievers guessed the wrong block form
  (3 blocks with the hole at the wrong place); the actual achievers
  merged differently — the correct form Q~(m) was read off the probe
  output and then asserted on the full domain.

## Epistemic status

m >= 111 parts proved (U2); [1,110] parts computed (finite complete
enumeration, byte-exact published machinery); Q/Q~ inc formulas proved
by algebra; presence domains computed-complete with proved absence
beyond; Lemma M proved modulo the published symbolic chain
verification + form-constancy, corroborated concretely on [1,112].
11x11 empty board: UNKNOWN, untouched; verdicts not consumed; n11 lane
not touched; generated regions not touched; check.py/build.py not run
(no repo checkout, fast-lane convention, disclosed); user's computer
unreachable (scheduled task).

## Next candidates (fast lane)

1. One-off pool structuring beyond Q/Q~ (797 remaining states; look
   for further single-parity or quadratic families, e.g. around the
   m=30..38 multi-hit values m(m+2)/2).
2. Symbolic machinery for slope-1/2 affine forms ((m, m+2) lockstep)
   to upgrade Q/Q~ from computed-complete to universally proved
   chains (the intermediate block endpoints carry m/2).
3. Cap > 20m (e.g. 24m): does the inventory exceed S20, and what is
   the analogue of rho?  (K2288's listed follow-up.)
4. Value-spectrum insertion of the quadratic values m(m+2)/2 /
   (m+1)(m+3)/2 at small m (connection to the K2286 §6 block-sporadic
   model).

## Addendum 1 (same session, ~23:59Z): one-off ladder L_k (K2297)

After publication, the session continued with resume candidate (1):
structuring the remaining 797 one-offs.  Results, all machine-
verified (oneoff_structure.py, 2 runs byte-identical, kit
research/experiments/parabola-ddim-moment-curve-s0-oneoff-ladder-
2259z2-20261213/):

- Q/Q~ are the first two rungs of a quadratic ladder
  L_k(m) = {-k-1} u [0,(m-k)/2-2] u [(m-k)/2+1,4m], m = k mod 2,
  with inc = (m+k)(m+k+2)/2 (algebraic identity
  inc = (k+1)^2 + m^2 - (h-1)^2 - h^2, h = (m-k)/2; machine-verified
  for k = 0..12 at every well-formed m with h >= 1).
- Presence (computed, [1,111)): one-off at EVERY m = k mod 2 in
  [k+2, m_max(k)] (cap root of m^2-(38-2k)m+k(k+2) = 0); k = 0..9
  give 108 states (36 Q/Q~ + 72 of the 797).  Absence outside
  PROVED (inc > cap; k >= 10: discriminant 1444-160k < 0, never).
  The k=0/k=1 rows reproduce K2296's Q/Q~ domains exactly.
- Chain census of the remaining 797 (structure-based same-parity
  chains with constant per-block-side shift delta): 785/797 on
  len>=2 chains, 655/797 on len>=3, 28 states reach len 14.  All 66
  chains of len>=5 have EXACT quadratic inc; 57 with leading 1/2.
  Dominant shift (0,..,0,1,1,8) = the Q~ shift type.  Off-ladder
  m^2/2-class families exist (e.g. inc = m^2/2+3m, even [8,34]).
- Negative method lesson (control-verified): canon-path matching
  links NOTHING even for Q itself (its canonical chain length
  grows with m); structure-based clustering rediscovers Q (19) and
  Q~ (16, m=5..35, degenerate m=3 head separate) as the C0 control
  before any claim about the 797.
- Published: K2297 + kit + this addendum.  check.py/build.py not
  run (no repo checkout, fast-lane convention, disclosed).

## Addendum 2 (same session, later): Theorem R + Theorem T (K2298)

The session then closed K2297 residual task 1 (ladder reachability,
universal proof) and found a bonus theorem.  Results, all
machine-verified (ladder_reachability.py, 2 runs byte-identical,
kit research/experiments/parabola-ddim-moment-curve-s0-ladder-
reachability-2259z3-20261213/):

- Theorem R (PROVED, universal): the explicit chain
  C_k(m) = (0,0),(0,1) x k,(1,1),(j,j) x (h-2), j = 1 if k = 0
  else 2, h = (m-k)/2, is a legal unit-exchange path W(m) ->
  L_k(m) for ALL k >= 0, m = k mod 2, m >= k+2; every step inc >= 4
  (symbolic sign checks), cumulative inc telescopes to
  (m+k)(m+k+2)/2 (polynomial identities per h-case).  Hence
  r(L_k(m)) = inc(L_k(m)) for all (k, m), and for EVERY cap C:
  L_k(m) in reachable(m, C) <=> C >= (m+k)(m+k+2)/2.
  Method: Poly3 symbolic machinery (affine-in-(h,k,u) states,
  uniform merge/emptiness decisions asserted as polynomial
  identities + domain-corner sign checks, 14 lemma instances
  stitched by induction); 1908 concrete chains replayed with the
  byte-exact published sym_apply (k = 0..12, m <= 300, spots at
  411/500/1000/1001).
- Corollary R1 (PROVED): cap c*m presence region
  k <= kmax(c) = floor((c-1)^2/(2c)), k+2 <= m <= mmax_c(k).
  c = 20 reproduces K2297's intervals exactly -- the K2297
  presence side upgrades from computed to PROVED.  c = 24: kmax
  = 11, 12 rows [2,46]..[13,13].  Corollary R2: U4 holds for
  ladder states at every m (not just m < 111).
- Theorem T (PROVED, universal, bonus): Part E found B415's
  canonical chain is (0,0),(1,1) x 10 (constant length) at every
  probed m.  Generalized: T_t(m) = [-1,t-1] u [t+1,m-2-t] u
  [m-t,4m] reachable via (0,0),(1,1) x t with inc = 2(t+1)(m-t),
  r = inc, for all t >= 0, m >= 2t+3.  B415 = T_10 exactly
  (asserted on [23,110]): K2296's rho-achiever side is now
  PROVED, and T_10's cap-20m presence interval is [23,110] from
  both ends.  T-family cap-20m region: t <= 9 unbounded, t =
  10..17 finite ([23,110],[25,66],[27,52],[29,45],[31,42],
  [33,40],[35,38],[37,38]), t >= 18 empty (all asserted).
- Unified picture: the single descent chain (0,0),(1,1),(1,1),...
  passes through the affine truncation states T_t (the integer-
  slope regime of the 426-family pair-fit) and ends in the
  quadratic collapse states L_0 (even m) / L_1 (odd m; the pure
  descent stalls at a singleton middle block for odd m, which is
  exactly why the ladder needs the (0,1) k-shift prefix).  The
  426 affine families and the 833 one-offs both emanate from
  this one object.
- Part C k >= 2 canon agreement (9/9) and Part E B415 canon
  lengths: computed observations.  11x11 UNKNOWN, verdicts not
  consumed, n11 lane untouched, check.py/build.py not run (no
  repo checkout, fast-lane convention, disclosed); user's
  computer unreachable (scheduled task).
- Published: K2298 + kit + this addendum.  Main at push: ca42dbbb
  (n11 lane addendum) + this session's pushes.
