Session start: main at 7ebb2a3e (the parabola n=37 random
greedy commit, after a race merge).  Scope: s0 fast lane,
6-ray template universal proof; no branch/PR, direct main;
11x11 lane untouched; user's computer unreachable (scheduled
task).

## Main result (machine-verified, 2 runs byte-identical)

Kit: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t6-
universal-1550z-20261214/ (verifier scripts/l3_b4t6.py,
B4T6PROOF_OK checks=3,668, < 1 s; K item K2341, status proved;
K2331 step 13 appended).

Theorem B4T6 (8th-largest template of the K2331 4-block
leftover decomposition, 6 groups = 5 clean rays + 1 quasi ray;
5 of the 226 clean affine m-rays and 1 of the 3 quasi rays):
for every wedge pair b >= e+1 >= 2 (census lattice relation
c = b taken as the family definition, K2335 precedent) and
every m >= m0 = 2b+e+7, the grammar
T(b,e) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e completes
on W(m) and reaches
G(b,e,m) = ((-1-b,-b),(1-e,1-e),(3,m-4-2b-e),(m-2-2b-e,4m)).

1. inc closed form (4b+2e+6)m - 2(b+2)(b+2e+3), verified by
   the D1 telescope AND the D2 norm identity (per-step incs
   t-independent in BOTH (1,2) loops; every step inc >= 4).
2. Cap algebra FULLY FACTORED, the SECOND consecutive
   fully-factored template after K2340:
   20m-inc = 2[(7-2b-e)m + (b+2)(b+2e+3)].
   Immortal iff 2b+e <= 7: exactly 2 wedge pairs (2,1),(3,1)
   (one-line positive-monomial algebra + per-pair oracles).
   Death law death_m = floor(Q/D)+1, Q = (b+2)(b+2e+3),
   D = 2b+e-7; exact death points verified for all 848
   windowed wedge pairs with m0 <= 110 (844 empty windows).
3. Window classification (D3b, universal integer algebra):
   Gfun = -3b^2-2be-e^2+5b+4e+55 strictly decreasing in b
   and in e on the wedge; Gfun(5,1) = -2 kills b >= 5;
   exactly 4 windowed pairs ((3,2) len 36, (4,1) len 12,
   (4,2) len 6, (4,3) len 2 -- the 2-point window of (4,3)
   is the SHORTEST of the series) and NO one-point window
   (closest (4,3): Gfun = 6 = 1.5*D).  Census footprint:
   exactly the 6 published groups, 0 further singletons,
   0 off-lattice groups.
4. HEADLINE -- the FIRST quasi ray of the K2331 decomposition
   fully explained by a universal proof.  The quasi group
   (2,1) (kind quasi, mlo=10, mhi=110, holes=[11],
   inc=[16,-56], n_ray=99):
   - the anomalous prefix at m = m0-2 = 10 is EXACTLY the E1b
     regime-exit state X(2,1,10) = ((-3,-2),(0,0),(4,39),
     (41,41)), byte-equal to the published anomalous_prefix
     record, replay-verified; its inc 180 is predicted by the
     E1c2 identity (X-total == INC + 6m+4b+2e+6; all
     pre-final pushes follow the regime per-step formulas at
     m0-2, only the final push deviates with inc 8m+2e-2);
   - the prefix is UNIQUELY (2,1), universally: the
     anomalous-prefix visibility function
     f(b,e) = cap(m0-2) - X-inc = -6b^2-4be-2e^2+2b+4e+46 is
     strictly decreasing in b (increment -12b-4e-4) and in e
     (increment -4b-4e+2), f(2,1) = 20 >= 0, f(3,1) = -12
     (D3b(vii); R2b: visible for exactly 1 of 66 pairs);
   - the hole at m = m0-1 = 11 is the E1 edge: the grammar
     completes but the final (1,2) push annihilates BOTH
     block 1 and block 2 (singletons at the corner), reaching
     the 3-block ((-1-b,-b),(1-e,1-e),(4,4m)) OUTSIDE the
     4-block universe; the identity 2e+4 == 2m-4b-8 at m0-1
     (E1c) puts the total inc ON the ray law (at (2,1):
     120 = 16*11-56) -- the hole state is inc-on-law (in the
     census for 7 of 66 pairs, BFS inc == closed form);
   - the ray body is [m0,110] (n_ray = 99 = 110-m0+1): the
     census edge law mlo(ray) == m0 extends to the quasi
     group's ray body (structural via E2/W2, 6/6 groups).
5. New structure: the two (1,2) loops are guarded by the
   IDENTICAL published r_minus_s link (b >= t+2, Dom plan) --
   the first identical-link pair in the series (K2339: the
   same link 3 times over three same-kind loops; K2340: a new
   link kind d_minus_s over two loops).  The wedge is DOUBLY
   structural (W2 + D4b): the L7 merge fires exactly at e = b
   and the L6 loop range t <= e-2 sits inside the link with
   margin b-e-1 >= 0; the L4a corner t = b-2 is link-tight
   (the L4b merge).  Both merges are TIGHT adjacency
   identities.
6. Edges: m0-1 completes to the 3-block state (E1, last inc
   2e+4, inc-on-law via E1c); m0-2 NO stall, two cases
   (e=1: the second (1,1) push empties block 1; e>=2: the
   t=e-2 push empties the block-2 singleton (3,3)) converge
   to Y and the final push exits the regime to X with last
   inc 8m+2e-2 (E1b, the same exit shape as K2338/K2340's X).
   E2: G valid iff m >= 2b+e+7 (the m-2b-e-7 block-2 length
   identity) AND b >= e+1 (W2 structural wedge).
7. Finite tie-ins (disclosed): R1 replay grid 2,244 points
   (0 mismatches), R1b 66 edge + 66 exit points, R2 census
   biconditional 29,036 points (252 visible states over
   exactly 6 visible pairs, matching D3b), R2b edge census
   biconditional (X prefix visible 1/66 only at (2,1); E1
   hole state visible 7/66, inc-on-law), R3 b4-log tie-in
   (6 groups: 5 rays with mlo==m0 5/5, mhi == predicted,
   PLUS the quasi group with the anomalous prefix byte-equal
   to the E1b X and its E1c2 inc 180; 0 off-lattice), R4
   off-lattice probe 24 grammars (15 stalled, 9 completed
   outside the regime, 0 reached G).

Cumulative: 163/226 clean rays and 62/83 immortal rays now
proved (8 of the 45 family templates; 37 templates remain),
and 1 of the 3 quasi rays fully theorematized.

## Provenance notes

All dependencies are byte-exact copies of the published kits
(0930z scripts + 1145z b4-log.json, pins re-verified against
the b4t7 MANIFEST before use).  One verifier bug was caught
and fixed by the oracle before publication (the D3b(vii) f
increments were first written +2/+4, corrected to
-12b-4e-4 and -4b-4e+2 by the run), disclosed here.
Composition argument is the human-readable README step (each
stage machine-checked).  11x11 empty board: UNKNOWN; verdicts
not consumed; check.py/build.py not run (no repo checkout,
fast-lane convention).

## Second result (same session): the 3 quasi rays are structurally
uniform (computed)

Kit: research/experiments/parabola-ddim-moment-curve-s0-l3-quasi-
uniform-1605z-20261214/ (verifier scripts/quasi_uniform.py,
QUASIUNIFORM_OK checks=79, < 1 s; K item K2342, status computed;
K2331 step 14 appended).

After publishing the B4T6 kit, the remaining 2 quasi rays of the
K2331 decomposition were derived by exact replay:

* quasi #1 (groups[1], canon [[0,1],[1,2]], m[1,110] holes[2],
  inc law 16m) is the e=1 member of the SEED-LESS family
  T''(e) = (0,1),(1,2)^e:
  G''(e,m) = ((-1,e-1),(e+1,m-1),(m+1,4m-1-e),(4m-e+1,4m+1)),
  inc = (e+1)(8m+2-2e), m0 = e+2 (block1 length identity).
  The (1,2)^e loop is a MERGE-EVERY-STEP loop (each push's
  singleton merges into block 0) -- the structural opposite of
  the K2334-K2341 no-merge loops, and the smallest
  universal-proof candidate of the series.  Census footprint:
  e=1 ONLY (immortal, cap diff 4m).  Prefix@1 inc 18 (dev +2e,
  margin 2), hole@2 3-block inc-on-law (32 = 16*2), ray [3,110].
* quasi #3 (groups[55], canon T(2,1)+(2,2),(2,3), m[13,110]
  holes[14], inc law 20m-100) is the (2,1,1) member of the
  PUBLISHED 4-ray template (b,e,f) (one of the 45; census clean
  rays (4,1,1),(3,2,2),(3,1,1),(2,2,1)).  Its e=f=1 slice:
  G'(b,m) = ((-1-b,-b),(0,1),(4,m-7-2b),(m-5-2b,4m)),
  inc = (4b+12)m-2(b+3)(b+8) (FULLY FACTORED), m0 = 2b+11.
  Census footprint: b=2 quasi (IMMORTAL, cap diff the CONSTANT
  100 -- slope exactly 0) + b=3 clean ray [17,33] (=
  groups[124]) + b=4 clean ray [19,21] (= groups[200]) + b>=5
  empty (canon absent, as predicted).  Prefix@13 inc 258 (dev
  16b+66, margin 2), hole@14 3-block inc-on-law (180 =
  20*14-100), ray [15,110].  Prefix visible ONLY at b=2:
  f(b) = -6b^2-14b+54 strictly decreasing, f(2)=2, f(3)=-42
  (the K2341 D3b(vii) pattern; f == the direct cap margin at
  every b in [2,8]).  NEW EDGE TYPE: at m0-3 the (2,2) tail
  push SKIPS (x==y==3) -- absent in the F1/F2 quasi members.

UNIFORMITY (machine-checked, 3/3): mlo == m0-2, holes == [m0-1],
n_ray == 110-m0+1, prefix byte-equal the published
anomalous_prefix (state AND inc), hole 3-block with total
EXACTLY the ray law (inc-on-law in all 3 families), m0 the
structural threshold.  The quasi/clean dichotomy inside each
family is EXACTLY the prefix visibility (a strictly decreasing
function with a single nonneg root).  F2 (the 6-ray family) is
PROVED (K2341); F1/F3 are computed (exact replay at m up to
1000, all published records byte-equal) -- their universal proofs
are the natural next step, with F1 the smallest candidate.

Epistemic: computed grade, disclosed in the kit README and K2342;
11x11 empty board UNKNOWN; verdicts not consumed; check.py /
build.py not run (no repo checkout, fast-lane convention).

## Result 3 (1611z): F1 = T''(e) UPGRADED computed -> PROVED (K2343)

Kit: parabola-ddim-moment-curve-s0-l3-f1-tpp-universal-1611z-20261214
(l3_f1.py, F1PROOF_OK checks=79, two runs byte-identical, <2 s).

The smallest universal-proof candidate of the series is done, with
the published MP-ring single-step machinery (K2318/K2341 pattern,
slots (m,e,-,t)):

* L1 seed W ->(0,1)-> S(0) on m>=2 (inc 8m+2).
* L2 loop S(t-1) ->(1,2)-> S(t) on m>=t+2, t>=1 (STEP-LOCAL
  domain; inc 8m-4t+2, the series' first t-DEPENDENT loop inc).
  MERGE-EVERY-STEP: singleton (t-1,t-1) merges into block 0
  TIGHTLY (t-1=(t-2)+1) and singleton (4m-t+1,4m-t+1) into block
  3 TIGHTLY (4m-t+2=(4m-t+1)+1) on EVERY step -- NO no-merge
  domain link needed, the structural dual of the K2334-K2341
  no-merge loops.
* E1 hole S(m-2) ->(1,2)-> D(m)=((-1,m-2),(m+1,3m),(3m+2,4m+1))
  on m>=2 (block 1 (m-1,m-1) annihilates; inc 4m+6).
* E1b prefix D(m) ->(1,2)-> P(m)=((-1,m-2),(m,m),(m+2,3m),
  (3m+2,4m),(4m+2,4m+2)) on m>=2 (NO merge -- the singleton
  (m,m) misses block 0 by exactly 1; inc 6m+2; the 5-block
  regime-exit state).
* W1 G''(e,m) valid iff m>=e+2 (block 1 length identity m-e-2);
  with G1 (replay states always valid) the census edge law
  mlo==m0-2 / hole==m0-1 is structural.
* D1 telescopes: ray (8m+2)+SUM(8m-4t+2) == (e+1)(8m+2-2e);
  hole cumulative 6m^2+4m; prefix cumulative 6m^2+10m+2.
* D2 norm identity; D3 cap 20m-inc = 2[(6-4e)m+(e-1)(e+1)]
  (FULLY FACTORED, 3rd consecutive); e=1 IMMORTAL (gap 4m,
  oracle), e>=2 ray window EMPTY (slope + gap(m0) algebra).
* D3b family footprint (universal): prefix margin
  g(e)=-6e^2+10e-2=2-(e-1)(6e-4) strictly decreasing
  (increment -12e+4<0 on e>=1), g(1)=2, g(2)=-6; hole margin
  h(e)=-6e^2+4e+10, h(1)=8, h(2)=-6; prefix total == law+2e and
  hole total == ray law (inc-ON-law) as exact identities.
* E2 sub-prefix m<=e-1 NEVER kept (m>=3: cumulative 6m^2+4m >
  20m at the E1 push since 2m(3m-8)>0, later steps add >= 6;
  m=2: 46>40; m=1: 24>20 -- the seed degenerates, block 0 (0,0)
  annihilates and the e=1 prefix state appears mid-path).
* R1 272 replay points (all intermediate states valid, all
  incs >= 6 -- G1 machine-verified); R1b edge points; R2
  footprint grid e in [1,12] x m in [1,110] (e=1 kept at EVERY
  m, e>=2 NEVER kept); R3 published groups[1] byte-equal +
  T''(e) canon ABSENT for e in [2,12] (prediction confirmed).

So the family footprint is EXACTLY {e=1} and the quasi/clean
dichotomy is EXACTLY the prefix visibility, ONLY at e=1: quasi
ray groups[1] is FULLY PROVED (the 2nd quasi-ray theorem after
K2341's F2).  K2342's uniformity thesis now has proved members
F1+F2; F3 (the 4-ray template (b,e,f), e=f=1 slice derived in
K2342) is the natural next step.

Epistemic: universal grade for L1/L2/E1/E1b/W1 + D1/D2/D3/D3b +
E2 + composition; G1 hand argument machine-verified on the R1
grid; finite grids disclosed; 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention).

## Result 4 (1700z): F3 = the 4-ray template UPGRADED computed -> PROVED (K2344), with the FIRST off-lattice singleton theorem

Kit: parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214
(l3_b4t4.py, B4T4PROOF_OK checks=228, two runs byte-identical,
< 1 s; K item K2344, status proved; K2331 step 16 appended).

The 9th-ranked template of the K2331 decomposition (6 groups =
3 clean rays + 1 quasi ray + 2 off-lattice singletons; the
K2342 quasi #3 family): for every wedge pair b >= e+1 >= 2
(lattice relations c = b, g = e taken as the family definition)
and every m >= m0 = 2b+2e+9, the grammar
T(b,e) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^e,(2,2),
(2,3)^e completes on W(m) and reaches
G'(b,e,m) = ((-1-b,-b),(1-e,2-e),(4,m-5-2b-2e),
(m-3-2b-2e,4m)).

1. inc closed form (4b+4e+8)m - (2b^2+8be+2e^2+14b+22e+24),
   D1 telescope + D2 norm identity.  The prefix is the K2341
   6-ray prefix re-proved self-contained (L1-L7); the tail is
   new: L8/L9 inc 2m-12-4b-2e (t-independent) + the L10 merge
   (TIGHT on m0, margin 0).
2. Cap algebra NON-FACTORED (the third of the series, after
   K2337/K2339): 20m-inc = 2[(6-2b-2e)m + Q], Q =
   b^2+4be+e^2+7b+11e+12 (discriminant 12e^2+12e+1, not a
   square), BUT the e=1 slice factors as (b+3)(b+8) --
   SLICE-DEPENDENT factorization (first of the series),
   upgrading K2342's computed slice to universal.  Immortal
   iff 2b+2e <= 6: the unique pair (2,1), CONSTANT gap 100
   (slope 0).  Death law death_m = floor(Q/(2b+2e-6))+1.
3. Window classification (D3b): Gfun = -3b^2-4be-3e^2+b+5e+66
   strictly decreasing in b and e on the wedge; Gfun(5,1) =
   -22 kills b >= 5; exactly 3 windowed pairs ((3,1) len 17,
   (3,2) len 5, (4,1) len 3) and NO one-point window (closest
   (4,1): Gfun = 2D).
4. HEADLINE 1 -- the THIRD quasi ray fully theorematized; the
   quasi-ray problem of the K2331 decomposition is COMPLETE
   (F1 = K2343, F2 = K2341, F3 = this kit).  The quasi group
   (2,1) (= K2342 quasi #3, groups[55], mlo=13, mhi=110,
   holes=[14], inc=[20,-100], n_ray=96):
   - the anomalous prefix at m = m0-2 = 13 is EXACTLY the E1b
     regime-exit state P(2,1,13) = ((-3,-2),(0,1),(3,51),
     (53,53)), byte-equal to the published record, inc 258 by
     the E1c2 identity (P-total == INC'+6m+4b+4e+8);
   - the prefix is UNIQUELY (2,1), universally: f(b,e) =
     -6b^2-8be-6e^2-6b+2e+58 strictly decreasing, f(2,1)=2,
     f(3,1)=-42 (D3b(vii); R2b: 1 of 66 pairs);
   - the hole at m0-1 = 14 is the E1 edge (the final push
     annihilates the 4-block singleton [4,4]; 3-block state),
     inc-on-law via E1c (180 = 20*14-100); in the census for
     exactly the 4 ray-visible pairs;
   - NEW: the m0-3 layer classified universally (E3a-E3e):
     e=1 STALLS (the identity m0(b,1)-3 = 2b+8 = K2341's
     m0(b,1)), e>=2 completes through 2 exit pushes but the
     cap difference 6b^2+8be+6e^2+18b+10e-12 is strictly
     increasing (increments 12b+8e+24 / 8b+12e+16) with
     corner (3,2) = 188: universally invisible (R2b: 0/55).
5. HEADLINE 2 -- the FIRST OFF-LATTICE SINGLETON THEOREM of
   the series (OL1-OL3; K2338 disclosed 4 as out-of-scope).
   For every wedge (b,e), e >= 2, 1 <= f <= e-1 the
   off-lattice grammar completes at the corner
   m = 2b+e+f+8 to the 4-block state
   ((-1-b,-b),(1-e,1-e),(2-f,2-f),(5,4m)) with total
   6b^2+4be+4bf+2e^2+2ef+2f^2+34b+14e+12f+40 (OL2); the
   visibility function V(b,e,f) = -6b^2-4be-4bf-2e^2-2ef-
   2f^2+6b+6e+8f+120 is strictly decreasing in b, e AND f;
   V(5,2,1) = -54 and V(4,3,1) = -16 kill everything except
   EXACTLY (3,2,1)@17 inc 286 and (4,2,1)@19 inc 374 -- the
   two published off-lattice singletons, byte-equal (R2c:
   2690 completed replays, 220 corner states byte-equal, the
   only visible 4-block completions in the box).  The
   off-lattice corner and the on-lattice L10 share ONE merge
   identity split by the lattice relation f = e vs f <= e-1.
6. New link type e_minus_t (dual of K2338's d_minus_s: the
   wandering singleton merges into a block HI, not LO); the
   wedge is QUADRUPLY structural (W2 gap + L7 no-merge at
   e=b + L9 range link margin b-e+2 >= 3 + L10 block-0
   no-merge at b=e-1).
7. Finite tie-ins (disclosed): R1 2,244 replay points (0
   mismatches), R1b 66+66+55+11 edge/exit/layer points, R2
   census biconditional 20,200 points (121 visible states,
   exactly 4 visible pairs, matching D3b), R2b edge census
   biconditional (prefix 1/66 at (2,1); hole 4/66 inc-on-law;
   E3 layer 0/55), R2c off-lattice sweep (2690 completed, 210
   stalls, 0 bad; 220 byte-equal corners; visible 4-block
   completions exactly the 2 singletons; disclosed
   observation: the (3,2,1) grammar's 5-block states at
   m in [18,25] are census-visible (8 points) but carry
   other canons in the published extraction), R3 b4-log
   tie-in (6 groups: 3 rays mlo==m0 3/3 + the quasi with the
   prefix byte-equal + 2 singletons byte-equal to OL2; 0
   first-relation violations), R4 off-lattice probe 348
   grammars (264 stalls, 84 non-family finals).

Cumulative: 166/226 clean rays (9 of the 45 family templates;
36 remain), 62/83 immortal rays, and ALL 3 quasi rays fully
theorematized (F1 = K2343, F2 = K2341, F3 = K2344) -- the
quasi-ray problem of the K2331 decomposition is COMPLETE,
and the K2342 uniformity thesis is proved in all 3 families.

## Provenance notes (Result 4)

All dependencies are byte-exact copies of the published kits
(0930z scripts + 1145z b4-log.json, pins re-verified against
the b4t6 MANIFEST before use).  Three verifier bugs were
caught and fixed before publication, disclosed here: (1) the
DomOL plan lacked the f := 1+S' substitution, so the oracle
could not decide le(4-f,3) (the f >= 1 domain constraint);
(2) the D4 L7 margin was first written 2e+2 (a K2341
leftover; the correct value for this template's prefix
domain m0P = 2b+e+7 is e+2); (3) the E3-layer increments were
corrected (sign and direction) to 12b+8e+24 / 8b+12e+16
during development.  Composition argument is the
human-readable README step (each stage machine-checked).
11x11 empty board: UNKNOWN; verdicts not consumed; check.py
/build.py not run (no repo checkout, fast-lane convention).

## Result 5 (2026-12-14 ~1730Z): the 26-singleton census fully accounted + the K2338 off-lattice CORNER LAW (computed) -- K2345

Scope: continue from Result 4 (K2344 published at af4d3b52).
Next-highest-value task per the handoff: the 26-singleton
census + the K2338 off-lattice corner law, as a computed kit.
Kit published:
`research/experiments/parabola-ddim-moment-curve-s0-l3-singcensus-1715z-20261214/`
(verifier `scripts/singleton_census.py`, **SINGCENSUS_OK
checks=4,946**, two runs byte-identical on stdout/stderr/JSON,
< 1 s; deps re-pinned: 0930z q20_extract.py de8329e2,
1145z b4-log.json c32c178b).  K item: K2345 (status:
computed).  K2331 step 17 appended.

Findings, all machine-checked:

1. **The 26 singleton groups are fully accounted (26 = 9 +
   4 + 13).**  9 are proved-theorem members (K2334 x2,
   K2336 x2, K2337 x3, K2344-OL x2): family-grammar replay
   at the singleton's m is byte-equal, in state AND inc, to
   the published closed forms and to the b4-log records,
   and in all 9 cases the published canon IS the grammar
   path.  4 are the K2338 off-lattice corners (below).  The
   remaining 13 get a descriptive shape taxonomy only
   (sporadic-small 3, tail-(3,4) 2, loop-(2,3) 4,
   alt-chain 3, mixed 1) -- no family membership claimed;
   they are the natural next proof targets.
2. **The K2338 off-lattice CORNER LAW (computed, 220
   points).**  For every wedge b >= d+1 >= 2 and 1 <= f <=
   d-1 with m_corner = b+d+f+6 <= 110, the K2338 grammar
   with independent f completes at the corner with state
   ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m)) and total inc the
   exact m-independent quadratic form
   QF = 2(b^2+d^2+f^2+bd+bf+df)+14b+12d+10f+24
   (normal-equations fit over all 220 points, rank-saturated,
   0 mismatches).  The grammar with f=d reproduces K2338's
   own E1/E1b edge claims byte-equal, so the corner law is
   the off-lattice extension of the same walk.
3. **Visibility is a clean f-split (14 visible corners).**
   The 4 with f=2 are EXACTLY the published K2338
   singletons (state, inc, canon == grammar path, all
   byte-equal).  The 10 with f=1 are NOT singletons: their
   canon is the grammar path itself, and that canon lies
   OUTSIDE the 255 leftover canon set, i.e. on the PROVEN
   side of the published b4 decomposition (K2310 template
   coverage or the six ladder families).  (6,4,1)@17 has
   gap = 0 (inc == cap exactly).
4. **Edge regime (computed, 220 points).**  At m_corner-1
   the walk completes to the pre-corner state
   ((-1-b,-1-b),(-d,-d),(1-f,1-f),(4,4m-5),(4m-3,4m-3))
   with total QF + 6(m_corner-1); at m_corner+k (k=1..5)
   it completes to the open state
   ((-1-b,-1-b),(-d,-d),(1-f,1-f),(3,2+k),(4+k,4m)) with
   total QF + 2(m_corner-3)k: the grammar continues past
   the corner as a ray of slope 2(m_corner-3).  Below
   m_corner-1 the behavior is erratic (no claim).

Next task (set in K2345): the UNIVERSAL promotion of the
corner law (K2338-OL) with the K2344 OL1-OL3 machinery --
completion + corner state + QF polynomial identity +
visibility-function monotonicity kills (visible corners
exactly 14, the f-split) + the X'/open-ray regime.  The
220-point grid is the finite evidence base.

Provenance: all replay semantics are the pinned published
q20_extract.py (W_blocks/sym_apply/bfs/canon_of); the b4-log
invariants (26/255/10,419/26,954/checks 273) re-verified at
S0.  11x11 empty board: UNKNOWN; verdicts not consumed;
check.py/build.py not run (no repo checkout, fast-lane
convention).
