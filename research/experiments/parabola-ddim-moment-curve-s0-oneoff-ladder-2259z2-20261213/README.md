# One-off ladder: the quadratic family ladder L_k behind the 833 one-offs (s0, 2259z continuation)

Kit date: 2026-12-13 23:59Z session (fast lane, s0 parabola moment
curve), continuation of the 2259z cap-threshold-curve session in the
same hourly run.  Main at session start: 8a48735c (n11 lane); latest
s0 items K2295 (2212z) and K2296 (2259z, this session's first push).

## What this kit closes

K2296 discovered the first two non-affine (quadratic-inc) state
families Q (even m, inc = m(m+2)/2) and Q~ (odd m, inc =
(m+1)(m+3)/2) inside the 833-state one-off pool of the published
boundary decomposition (K2288 addendum 3: 426 affine families fitted
over (m, m+1) integer-slope pairs + 833 one-off residuals).  This
kit structures the remaining 797 one-offs and finds the general
phenomenon behind Q/Q~:

1. **The quadratic ladder L_k (k = 0, 1, 2, ...)**:
   L_k(m) = {-k-1} u [0, (m-k)/2 - 2] u [(m-k)/2 + 1, 4m],
   defined for m = k (mod 2), canonical block merge at k = 0
   (Q = L_0, Q~ = L_1; for k >= 2 the singleton {-k-1} is separated
   by a gap >= 3 and no merge occurs).
   **inc(L_k(m)) = (m+k)(m+k+2)/2** -- algebraic identity
   inc = (k+1)^2 + m^2 - (h-1)^2 - h^2 with h = (m-k)/2 (telescoping
   of the block sums against W), machine-verified exactly at every
   well-formed m with h >= 1, for k = 0..12 (49-55 m-values per k).
2. **Presence interval, closed form (computed on [1,111))**:
   L_k(m) is a boundary one-off at EVERY m = k (mod 2) with
   k + 2 <= m <= m_max(k), where m_max(k) is the largest integer of
   parity k with (m+k)(m+k+2) <= 40m (upper root of
   m^2 - (38-2k)m + k(k+2) = 0):
   k=0: [2,38] (19), k=1: [3,35] (17), k=2: [4,32] (15),
   k=3: [5,31] (14), k=4: [6,28] (12), k=5: [7,25] (10),
   k=6: [8,24] (9), k=7: [9,21] (7), k=8: [10,16] (4),
   k=9: [11,11] (1).  Total 108 states (36 of them are the K2296
   Q/Q~ members; 72 belong to the remaining 797).
   **Absence outside the interval is PROVED** (inc > 20m; inc is a
   state function), including k >= 10 where the discriminant
   1444 - 160k < 0 and inc > cap for ALL m.  Presence inside is
   computed (finite complete enumeration, asserted per m).
   The k=0 row reproduces K2296's Q domain [2,38] and proved
   absence m >= 40; the k=1 row reproduces Q~ [3,35].
3. **Chain clustering of the remaining 797** (structure-based
   same-parity chains: X at m links to Y at m+2 with a constant
   per-block-side shift vector delta; endpoints are then affine in
   m with slope delta/2 -- exactly the half-integer-slope regime the
   published (m, m+1) integer-slope pair-fit cannot see):
   - 785/797 states lie on a chain of length >= 2; 655/797 on a
     chain of length >= 3; 28 states reach length 14.
   - All 66 chains of length >= 5 have EXACT quadratic inc
     (machine-fitted, asserted on every member); 57/66 have leading
     coefficient 1/2 (the m^2/2 class of Q/Q~/L_k); the ladder
     chains (inc = (m+k)(m+k+2)/2) are the length leaders for
     k = 2..7 (len 14, 13, 11, 9, 8, 6).
   - The dominant shift type is delta = (0,..,0, 1, 1, 8): a fixed
     singleton block prefix, one block with both endpoints slope
     1/2, and the final block (slope 1/2, slope 4) -- the Q~ shift.
   - Off-ladder quadratic families exist (e.g. inc = m^2/2 + 3m
     at even m 8..34, len 14): the m^2/2 class is wider than the
     ladder itself.
4. **Negative method lesson (control-verified)**: canon-path
   matching (the (m, m+1) pair-fit's cross-m identity) FAILS for
   chain-length-varying families -- Q's own canonical path length
   grows with m (len 1 at m=2, len 2 at m=4, ...), so path matching
   links nothing.  The structure-based shift clustering rediscovers
   Q (len 19, delta (0,1,1,8)) and Q~ (len 16 over m=5..35, delta
   (0,0,0,1,1,8); the m=3 two-block degenerate head is a separate
   singleton) -- this rediscovery is asserted as the C0 control
   before any claim about the 797 is made.

## Epistemic status

inc identity: proved (algebra) + machine-verified at every m of the
scanned domain.  Presence intervals: computed (finite complete
enumeration on [1,111), per-m assertion, 0 phantoms).  Absence
outside: proved (inc > cap).  Chains: computed observations (a chain
is presence within the one-off pool, not a proved presence
interval).  The m >= 111 theorem (K2288) is unaffected.  11x11
empty board: UNKNOWN, untouched; verdicts not consumed; n11 lane
not touched; generated regions not touched; check.py/build.py not
run (no repo checkout, fast-lane convention, disclosed); user's
computer unreachable (scheduled task).

## Files

- scripts/oneoff_structure.py -- the verifier (T1 decomposition
  regeneration verbatim, C0 control, T2 chains, T3 exact fits,
  T4 accounting, S5 ladder + cap-root closure).  Depends on the
  published q20 2035z machinery (byte-exact: q20_extract, q20_theorem,
  q20_boundary, q20_smallm) and cap_threshold_curve.py (K2296 kit,
  Q_state/Qt_state/inc_algebraic).
- output/oneoff-structure.json -- chain inventory (446 chains
  len >= 3 with endpoint forms, shift vectors, exact inc fits) and
  ladder presence lists.  Chain member states are reconstructible
  from the stored affine endpoint forms.
- output/oneoff-structure-run1.log, run2.log -- two runs,
  byte-identical (sha256 fe6de270..., regenerated by the
  2026-12-14 erratum fix below), ONEOFF_STRUCTURE_OK.

## Reproduce

python3 oneoff_structure.py  (in a directory containing the q20
2035z scripts and cap_threshold_curve.py, with q20-patterns.json
pinned as in the K2296 kit).  Deterministic; two runs must be
byte-identical.

## Erratum (2026-12-14, 0110z session): fit_quadratic sign bug, inc_kind relabel

The published verifier had a sign bug in fit_quadratic: the B
coefficient's Lagrange denominator was -d instead of d, so every
exact-quadratic fit failed its own all-points verification and fell
through to fit_cubic (which needs 4 points and returns ASCENDING-order
coefficients [c0, c1, c2]).  Consequences in the previously published
output:

- 131 chains (all len >= 4, exact quadratic inc) were mislabeled
  inc_kind "cubic".  Their inc_form VALUES were correct as polynomials
  (fit_cubic verifies on every member), but stored in ascending
  order; affine/quadratic forms are descending [a, b, c].
- 256 chains of length exactly 3 were labeled "unfitted" (fit_cubic
  cannot close on 3 points).

The erratum was first recorded in K2299 part F (2350z session).  This
kit now carries the fix in place (2026-12-14, 0110z session):

- scripts/oneoff_structure.py: fit_quadratic denominator -d -> d
  (one-line fix, no other change; the pre-fix script reproduces the
  published json byte-exactly, sha256 12f135d8..., 2.1 s).
- output/oneoff-structure.json regenerated: corrected census
  affine=59 quadratic=387 cubic=0 unfitted=0 (T3).  All inc_form
  entries are now descending [a, b, c]; the 131 old "cubic" forms are
  exactly the reversed old values (verified, 0 mismatches).  The 256
  len-3 chains now carry their interpolating quadratic -- 3 points
  always determine one; this is interpolation, NOT evidence of a
  quadratic law (len-3 chains remain weak evidence, listed as
  candidate families only).
- output/oneoff-structure-run1.log, run2.log regenerated
  (byte-identical twins, sha256 fe6de270...); T3 line now reads
  "affine=59 quadratic=387 cubic=0 unfitted=0".
- MANIFEST-sha256 repinned for the changed files.

Unaffected (reconfirmed on the corrected labels): all K2297 prose
claims -- 66 chains of length >= 5 all exact quadratic, 57 with
leading coefficient 1/2; chain counts and size distribution;
presence intervals; the m^2/2-class census.  No other published
artifact consumed inc_kind; the K2299 part F erratum text stands,
with this kit as the in-place fix.

Old pins superseded (provenance): script 34be0d1e...,
json 12f135d8..., run logs f1bf4229....
