# XCHECK (third-party, 1715z): independent verification of the B4T4 universal kit (K2344)

Kit: `parabola-ddim-moment-curve-s0-b4t4-xcheck-thirdparty-1715z-20261214`
Verifier: `scripts/xcheck_b4t4.py` -- prints `XCHECKB4T4_OK checks=3052 failures=0 findings=2`;
two runs byte-identical on stdout and stderr (stderr empty); runtime ~2.2 s.

Target: `parabola-ddim-moment-curve-s0-l3-b4t4-universal-1700z-20261214`
(K2344, `B4T4PROOF_OK checks=228`, commit af4d3b52, 2026-12-14T17:07:34Z).

Method: the 1645z xcheck protocol. The protocol core (push/sym_apply,
census BFS, replay, Faulhaber norm, valid_state) is re-implemented from
the README protocol description ONLY, zero import from the published
verifier; the B4T4 family algebra (G', INC', m0, the E1/E1b/E3 edge
states, P, the OL corner state/total/visibility, Q/D/Gfun/death) is
re-derived from the published README claim text and verified by finite
replay + independent census + integer algebra.

## What was checked (X0-X9)

- **X0 transport**: 9/9 sha256 pins byte-exact (the b4t4 kit's 4 files +
  the 4 pinned 0930z scripts + the pinned 1145z b4-log.json).
- **X1 R1 replay grid**: 2,244 points (66 wedge pairs, m in
  [m0,m0+30] u {200,500,1000}): completion, final state == G'(b,e,m),
  per-step incs == [2m]^[1+b] . [2m-2b-4]^[1+b] . [2m-4b-8]^[1+e] .
  [2m-12-4b-2e]^[1+e], total == INC', norm telescope, validity. All OK.
- **X2 R1b edges**: m0-1 x66 (3-block E1 state, last inc 2e+4, total ON
  the law), m0-2 x66 (P exit state, last inc 8m+2e-4, total ==
  INC'+6m+4b+4e+8; at (2,1): 258), m0-3: e=1 STALLS x11 (the (2,2)
  push, x==y==3, exactly at word index 2b+e+3; m0(b,1)-3 == 2b+8 ==
  K2341's m0(b,1) confirmed), e>=2 x55 (E3 final state, two exit incs
  8m+2e-6, E3d total 6b^2+8be+6e^2+58b+50e+108). All OK.
- **X3 cap algebra**: 20m-INC' == 2[(6-2b-2e)m+Q] on the grid; the e=1
  slice (b+3)(b+8) for b in [2,49]; plus the FINDING probe below.
- **X4 immortality/death/windows**: immortal exactly {(2,1)} with
  constant gap 100 (m-free, swept m in [15,200]); death law
  m* = floor(Q/D) exact at m* and m*+1 for all 600 R2 pairs;
  Gfun >= 0 exactly on {(2,1),(3,1),(3,2),(4,1)}; window lengths
  exactly {(3,1):17,(3,2):5,(4,1):3}; no one-point window (min 3,
  (4,1) is Gfun == 2D); Gfun strictly decreasing on the wedge (finite
  box b<40); D3b(vii) f(2,1)=2 >= 0, f(3,1)=-42 < 0, f strictly
  decreasing, P-prefix census-visible exactly {(2,1)}.
- **X5 census + R2 + R2b**: independent BFS over m in [1,110]:
  26,954 states == the published census_total. R2 biconditional on
  20,200 points (every wedge pair with m0 <= 110, m in [m0,110]):
  membership ⟺ inc <= 20m, BFS inc == INC' at every visible point;
  121 visible states over exactly {(2,1),(3,1),(3,2),(4,1)}. R2b: the
  P state at m0-2 in the census for exactly 1 of 66 pairs (only
  (2,1), BFS inc == the E1c2 value); the E1 3-block hole state at
  m0-1 for exactly 4 of 66 (the 4 ray-visible pairs, inc-on-law);
  the E3 final state at m0-3 for 0 of 55. All OK.
- **X6 R2c off-lattice sweep + OL theorem**: box b in [2,12],
  e in [2,11], f in [1,e-1], corner <= 110, m in [corner-8,corner+8]
  within [1,110]: 2,690 completed replays / 210 stalls, 0 biconditional
  mismatches; 220 corner states byte-equal to the OL1 state with the
  OL2 total; the only VISIBLE 4-block completions are exactly
  (3,2,1)@17 and (4,2,1)@19; exactly 8 other-block visible points
  (the (3,2,1) grammar's 5-block states, m in [18,25]). OL3: V ==
  20*corner - OL2total on the box; V(5,2,1)=-54, V(4,3,1)=-16,
  V(3,2,1)=54, V(4,2,1)=6; V strictly decreasing in b,e,f; visible
  corners in the box exactly the two singletons. All OK.
- **X7 R3 b4-log tie-in**: the template footprint is exactly the 6
  located groups: rays groups[124]/[183]/[200] ((3,1),(3,2),(4,1)):
  canon byte-equal to the grammar words, inc slope/intercept ==
  INC' coefficients, mlo == m0, mhi == floor(Q/D), holes [], n ==
  window length, and the first-relation (my census membership of G'
  exactly on [mlo,mhi]) holds; quasi groups[55] ((2,1)): mlo == 13 ==
  m0-2, holes == [14], n_ray == 96 == 110-m0+1, n == 97,
  anomalous_prefix byte-equal to P(2,1,13) with inc 258, replay OK,
  ray body first-relation on [15,110]; singletons groups[240]/[234]
  ((3,2,1)@17 inc 286, (4,2,1)@19 inc 374): byte-equal to the OL
  corner state/total, in the census, replay OK. All OK.
- **X8 R4 probe replication**: 348 grammars (b in [2,5), c in [1,6),
  e in [1,5), g in [0,6), not (c==b and g==e)) at large m:
  348 probed / 264 stalls / 84 non-family finals -- all three
  published counts reproduced exactly.
- **X9 published output comparison**: every published r1/r1b/r2/
  r2b/r2c/r3/r4 field value (2244; 66/66/55/11; 20200/121/4;
  66/1, 66/4, 55/0; 2690/210/220/2/8; 6/1/3/1/2; 348/264/84),
  checks=228, m0/inc strings: all reproduced.

## FINDINGS (2, both DOC-NOTE; zero machine-check or census impact)

1. **D3 prose overclaim (DOC-NOTE).** The README and the published
   output JSON say the cap intercept Q is "non-factored over Q[b]
   (discriminant 12e^2+12e+1, not a square)". As a polynomial-level
   statement ("not a square in Q[e]", h = ae+c would need a^2 = 12)
   this is correct and the machine check is sound; but as an integer
   statement it is FALSE on infinitely many slices: 12e^2+12e+1 is a
   perfect square exactly for e in {0, 1, 5, 20, 76, 285, 1065,
   3976, ...} (the Pell equation k^2-3u^2 = -2, u = 2e+1), giving
   Q(b,5) = (b+4)(b+23) (disc 361 = 19^2) and Q(b,20) =
   (b+8)(b+79) (disc 5041 = 71^2). So e=1 is NOT the only factored
   slice, and the "first template of the series whose cap intercept
   is non-factored in general yet factored on the census-relevant
   slice" narrative should read "...factored on infinitely many
   Pell slices (e = 0,1,5,20,76,...), including the census-relevant
   one". No census impact: every wedge pair with e >= 5 is
   universally dead (Gfun < 0), so no factored slice beyond e=1
   meets the census. The xcheck adds the Pell classification as a
   positive result: the factored slices are EXACTLY the Pell
   indices.
2. **README typo (DOC-NOTE).** The kit README writes
   "P(2,1,13) = ((-3,-2),(0,1),(3,51),(53,53))"; the correct block-2
   is (5,51) (lo = m-2b-2e-2 = 13-4-2-2 = 5). The verifier's
   want_state, the published b4-log anomalous_prefix record, and my
   independent replay all carry (5,51) with inc 258; only the README
   prose is wrong.

## Epistemic status

Independent finite-oracle verification (replay grids + census
m in [1,110] + b4-log tie-ins + integer algebra on finite boxes),
not a new proof; K2344 remains universal by its own proof machine,
now cross-checked end-to-end by a third-party implementation. The
two FINDINGS are prose-level and do not affect any theorem
statement, machine check, or census result of K2344.

## Reproduction

```
cd scripts && python3 xcheck_b4t4.py   # ~2 s, prints XCHECKB4T4_OK
```

Dependencies: the published b4t4 kit (pinned below) and its pinned
dependencies (0930z scripts, 1145z b4-log.json), all transport-verified
at X0. The verifier reads them from the local checkout of main.

## Scope

On-lattice T(b,e) family + the off-lattice corner theorem (OL1-OL3)
+ the R2c/R4 finite sweeps as published. 11x11 empty board: UNKNOWN,
not consumed; check.py / build.py not run (fast-lane convention).
