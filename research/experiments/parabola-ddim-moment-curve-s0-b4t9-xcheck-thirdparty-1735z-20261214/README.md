# XCHECK (third-party, 1735z): independent verification of the B4T9 universal kit (K2339)

Kit: `parabola-ddim-moment-curve-s0-b4t9-xcheck-thirdparty-1735z-20261214`
Verifier: `scripts/xcheck_b4t9.py` -- prints `XCHECKB4T9_OK checks=3814 failures=0 findings=0`;
two runs byte-identical on stdout and stderr (stderr empty); runtime ~1.7 s.

Target: `parabola-ddim-moment-curve-s0-l3-b4t9-universal-1445z-20261214`
(K2339, `B4T9PROOF_OK checks=2603`). With this xcheck every published
B4T template family (K2334-K2344) carries a full third-party
verification layer.

Method: the 1455z/1645z/1715z xcheck protocol. The protocol core
(push, census BFS, replay, Faulhaber norm, valid_state) is
re-implemented from the README protocol description ONLY, zero
import from the published verifier; the B4T9 family algebra (the
T(b,f) word, F state, inc closed form, m0 = 4b+2f+11, the per-step
inc list INCLUDING the first t-dependent loop inc
`2m-8b-4t-20` (t = 0..f-1, the 0-indexed loop variable of
Q(t) -> Q(t+1)), the E1/E1b edge states, Q/D/G window algebra) is
re-derived from the published README claim text and verified by
finite replay + independent census + integer algebra.

## What was checked (X0-X8)

- **X0 transport**: 9/9 sha256 pins byte-exact (the b4t9 kit's 4
  files + the 4 pinned 0930z scripts + the pinned 1145z
  b4-log.json) + the kit MANIFEST's internal consistency (every
  dependency pin it lists matches the transported bytes).
- **X1 R1 replay grid**: 1,666 points (b,f in [1,7]^2, m in
  [m0,m0+30] u {200,500,1000}): completion, final state ==
  F(b,f,m), per-step incs == the published list (seed 2m; b x 2m;
  (1+b) x 2m-2b-4; (1+b) x 2m-4b-8; (1+b) x 2m-6b-12; 2m-8b-16;
  f x 2m-8b-4t-20), total == the closed form
  `(10+8b+2f)m - 12b^2-8bf-44b-2f^2-18f-40`, norm telescope,
  validity, and every step inc >= 4. All OK; the t-dependent
  (2,2) loop incs reproduce exactly.
- **X2 R1b edges + E2**: m0-1 x49 (completes to the 3-block
  `((-1-b,2-b),(3,f+3),(f+6,4m))`, last inc 4, total ON the closed
  form); m0-2 x49 (STALL exactly at the final (2,2) push,
  block-2 singleton `x == y == f+4`, completed steps 4b+f+4 =
  full grammar minus the stalled push); E2 block-2 hi-lo identity
  `m-4b-2f-11` and F valid iff m >= m0 (finite box).
- **X3 cap algebra**: `20m - inc == 2[(5-4b-f)m + Q]` with
  `Q = 6b^2+4bf+f^2+22b+9f+20`; irreducibility re-certified the
  Type-B way (the 1730z Pell audit convention): disc as a
  quadratic in f is `-8b^2-16b+1 < 0` for b in [1,100], as a
  quadratic in b is `-8f^2-40f+4 < 0` for f in [1,100] (negative
  discriminants forbid rational-root factorization on EVERY
  integer slice -- no Pell phenomenon), and the slope factor
  4b+f-5 is a non-divisor (`Q(b,5-4b) = 6b^2-34b+90 > 0`).
- **X4 immortality / death / windows**: immortal pairs with
  4b+f <= 5 == exactly {(1,1)} (the first single-immortal
  template), constant gap `20m - inc(1,1,m) == 124` for m in
  [15,200); a finite death witness for every other pair in
  [1,10]^2; the death law `m* = floor(Q/D)` verified for ALL 575
  windowed pairs with m0 <= 110 (576 total pairs minus the
  immortal), of which 567 have an EMPTY window `m* < m0` -- both
  published counts reproduce exactly; the window classification
  `G = Q - m0*D = -10b^2-8bf-f^2-2b+8f+75` (identity on [1,29]^2),
  `G >= 0` (with D > 0) on exactly the 8 windowed pairs
  {(1,f): f in [2,7]} u {(2,1),(2,2)} with lengths
  60/28/16/10/6/3 and 6/3 (and death/window consistency
  `m*-m0+1 == length`); `G(3,f) = -f^2-16f-21 < 0` kills b >= 3;
  G strictly decreasing in b; NO one-point window (no pair with
  0 <= G < D on the box; closest (1,7) G=14 vs D=6 and (2,2) G=11
  vs D=5); the only D <= 0 pair is the immortal (1,1) (G(1,1)=62,
  window algebra n/a there).
- **X5 census + R2**: independent census BFS m in [1,110] totals
  26,954 == the published `census_total`; R2 biconditional on
  19,000 points (every (b,f) with m0 <= 110 -- 576 pairs, b up to
  24, f up to 47 -- m in [m0,110]): census membership iff
  `inc <= 20m`, BFS inc == closed form, 226 visible states over
  exactly the 9 visible pairs (1 immortal + 8 windowed). All
  published counts reproduce exactly.
- **X6 R3 tie-in with b4-log.json**: exactly 9 canon groups match
  the T(b,f) word (sweep b,f in [1,12]^2 -- no extra groups, 0
  singletons); all 9 kind 'ray'; mlo == m0 9/9 (the census edge
  law); mhi == 110 for the immortal (1,1) and floor(Q/D) for the
  8 windowed; holes empty; n == mhi-mlo+1; inc == the closed
  form slope/intercept (e.g. (1,1): [20,-124]); the schema field
  == the affine form of F; first-relation: census membership of
  F(b,f,m) over m in [1,110] is exactly the contiguous ray
  [mlo,mhi] (rays contiguous, visible set == R2's pairs). The
  deg2-loo anomaly member (1,1) is covered by the same universal
  formula (its b4-log group is a plain ray at mlo = 17 = m0).
- **X7 R4 off-lattice probe**: 234 grammars (b,c1,c2,c3,f) in
  [1,3]^5 with NOT(c1=c2=c3=b) probed at m=100 AND m=87 (robust
  in m; also checked at 50/60/87/110 during development): 213
  stalled, 21 completed to a state outside the family regime, 0
  reached F. All published counts reproduce exactly.
- **X8 published output comparison**: the output JSON fields
  (checks 2603, r1/r2/r3/r4 counts, immortal_pairs 1), the lemma
  table (16 keys L1-L10/E1/E1b/E2; every inc string matches my
  replay-derived per-step formulas; the L10 domain
  `m >= 4b+2t+13` with the corner identity 4b+2(f-1)+13 == m0
  TIGHT), the stdout banner (`checks: 2603`, `B4T9PROOF_OK`),
  the theorem string, and the epistemic disclosure (11x11
  UNKNOWN) all reproduce.

## Findings

NONE. Every published claim checked reproduces exactly; no
DOC-NOTEs. (For contrast, the 1715z B4T4 xcheck carried 2
DOC-NOTEs; the K2339 README's per-step description, window tables
and point counts are all exactly right, including the subtle
19,000-point R2 extent (576 pairs, f up to 47) and the 575/567
death-sweep split.)

## Epistemic status

Independent finite-oracle verification, not a new proof: K2339
remains universal by its own proof machine (B4T9PROOF_OK 2603
checks), now cross-checked end-to-end. The xcheck's algebra
layers (X3/X4) are finite boxes + integer identities; the
negative-discriminant certificates are the 1730z Pell-audit
Type-B argument. Census visibility is relative to the K2310
protocol (cap 20m). 11x11 empty board: UNKNOWN; verdicts not
consumed; check.py / build.py not run (no repo checkout,
fast-lane convention); the user's computer unreachable
(scheduled task).

## Reproduction

```
cd scripts && python3 xcheck_b4t9.py   # ~1.7 s, prints XCHECKB4T9_OK
```

Dependencies: the target b4t9 kit (4 files) and its own pinned
dependencies (4 x 0930z scripts + the 1145z b4-log.json), all
hash-pinned in MANIFEST-sha256.
