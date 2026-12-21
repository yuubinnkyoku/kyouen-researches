Session start: main at 454bcc55 (the n11 dup-pair cross-lane
consistency audit).  Scope: s0 fast lane, 7-ray template
universal proof; no branch/PR, direct main; 11x11 lane
untouched; user's computer unreachable (scheduled task).

## Main result (machine-verified, 2 runs byte-identical)

Kit: research/experiments/parabola-ddim-moment-curve-s0-l3-b4t7-
universal-1515z-20261214/ (verifier scripts/l3_b4t7.py,
B4T7PROOF_OK checks=5,139, < 1 s; K item K2340, status proved;
K2331 step 12 appended).

Theorem B4T7 (7th-largest template of the K2331 4-block
leftover decomposition, 7 of the 226 clean affine m-rays):
for every wedge pair b >= d+1 >= 2 (census lattice relation
c = d = f taken as the family definition, K2335/K2338/K2339
precedent) and every m >= m0 = b+3d+9, the grammar
T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d,(2,2),
(2,3)^d completes on W(m) and reaches
G(b,d,m) = ((-1-b,-1-b),(-d,2-d),(4,m-b-3d-5),(m-b-3d-3,4m)).

1. inc closed form (2b+6d+8)m - 6bd-6b-6d^2-30d-24, verified
   by the D1 telescope AND the D2 norm identity (per-step incs
   t-independent in ALL FOUR loops; every step inc >= 4).
2. Cap algebra FULLY FACTORED (the K2334/35/36 pattern
   returning after K2337/K2339 irreducible and K2338
   semi-factored):
   20m-inc = 2[(6-b-3d)m + 3(d+1)(b+d+4)].
   Immortal iff b+3d <= 6: exactly 2 wedge pairs (2,1),(3,1)
   (one-line positive-monomial algebra + per-pair oracles).
   Death law death_m = floor(Q/D)+1, Q = 3(d+1)(b+d+4),
   D = b+3d-6; exact death points verified for all 1,223
   windowed wedge pairs with m0 <= 110 (1,218 empty windows).
3. Window classification (D3b, universal integer algebra):
   G = -b^2-3bd-6d^2+6d+66 strictly decreasing in b and d;
   G(7,d) < 0 kills b >= 7, the wedge corner G(d+1,d) =
   -10d^2+d+65 < 0 kills d >= 3; exactly 5 windowed pairs
   ((4,1) len 39, (5,1) len 14, (6,1) len 5, (3,2) len 10,
   (4,2) len 4) and NO one-point window (closest (4,2):
   G = 14 = 3.5*D).  Census footprint: exactly the 7 published
   rays (2 immortal + 5 windowed), 0 singletons, 0 off-lattice
   groups (perfect match with the published b4-log, the same
   grade as K2339).
4. New structure: the loop-relative no-merge link d_minus_s
   (d >= t+2, DomWD) guards TWO loops of the same grammar for
   the first time (the first (2,3) loop L6 and the second
   (2,3) loop L9); both final merges are TIGHT adjacency
   identities; the L9 domain m >= b+2d+t+10 comes from the
   OUTPUT block-3 nonemptiness (the initial +9 was wrong by
   one, caught by the oracle and fixed; the worst corner
   t = d-2 is exactly m0-1, used TIGHTLY by E1).
5. Edges: m0-1 completes to the 3-block state (block 3
   annihilates, last inc 2d+4, E1); m0-2 NO stall, two cases
   (d=1: the second (2,2) push empties block 2; d>=2: the
   t=d-2 push empties the block-3 singleton (4,4)) converge
   to Y and the final push exits the regime to X with last
   inc 8m+2d-4 (E1b, the same exit shape as K2338's E1b X).
   E2: G valid iff m >= b+3d+9 (the m-b-3d-9 block-2 length
   identity)
   AND b >= d+1 (W2 structural wedge); census edge law
   mlo == m0 structural, 7/7.
6. Finite tie-ins (disclosed): R1 replay grid 2,244 points
   (0 mismatches), R1b 66 edge + 66 exit points, R2 census
   biconditional 41,025 points (265 visible states over
   exactly 7 visible pairs, matching D3b), R3 b4-log tie-in
   (7 groups, all on-lattice rays, mlo==m0 7/7, mhi ==
   predicted), R4 off-lattice probe 78 grammars (12 stalled,
   66 completed outside the regime, 0 reached G).

Cumulative: 158/226 clean rays and 60/83 immortal rays now
proved (7 of the 45 family templates; 38 templates remain).

## Provenance notes

All dependencies are byte-exact copies of the published kits
(0930z scripts + 1145z b4-log.json, pins re-verified against
the b4t12 MANIFEST before use).  L1-L7 re-prove the K2338
state chain self-contained.  Two verifier bugs were caught and
fixed by the oracle before publication (L9 domain off-by-one;
E1b L6 margin arithmetic), both disclosed here.  Composition
argument is the human-readable README step (each stage
machine-checked).  11x11 empty board: UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention).
