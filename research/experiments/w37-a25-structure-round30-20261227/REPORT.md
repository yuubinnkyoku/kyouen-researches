# Round 30 / task-142 — Structure of the tracked a25 partial-spread sides and 2-cover routes

Date: 2026-12-27 (Asia/Tokyo). Owner: `a25-structure30`. Scratch only:
`scratch/a25-structure-round30/` (gitignored); no tracked edits, no commits.
Timeboxed ~25 min; lead requested wrap at ~19:24.

## 1. Bottom line

* **The a25 sides are maximal partial spreads of size 25, and much more
  structured than generic maximal partial spreads.** All eight tracked sides
  (`hint_P`, `hint_N`, `T0_P/N`, `T1_P/N`, `T2_P/N`) have 25 pairwise-skew
  lines covering the same support type: 200 points once each. Each has
  **zero** candidate completion lines. Stronger, for each side the support
  `S` (200 points) is a **2-fold blocking set**: every one of the 400 lines
  meets `S` in at least 2 points, never 0/1. The exact line-intersection
  vector is `||L∩S||` = `{2,3,4,5,6,8}` counts
  `{75,150,50,50,25,50}` (hint, T0, T1) or `{100,100,50,100,50}` on
  `{2,3,4,5,8}` (T2). Exactly 50 lines lie entirely in `S`, namely `P∪N`.
  Thus `S` has **exactly two resolutions** into 25 skew lines, `P` and `N`;
  each side is uniquely determined by its support.
* **Not a hemisystem/ovoid/spread.** P/N have size 25 and point-load
  histogram `{0:200,1:200}`, not the 50-line uniform spread, not an m-ovoid or
  hemisystem point set. The supports are non-uniform 2-fold blocking sets, not
  m-ovoids: their line-intersection vectors are nonconstant. The complement
  `T` (200 points, not 150) contains no full line at all and meets lines in
  at most 6 points; it is not an ovoid either.
* **Exact stabilizer of the normalized hint is dihedral `D25` of order 50
  inside `PSp(4,7)`.** `Stab(P)=Stab(N)` has order 50, element projective
  orders `{1:1, 2:25, 5:4, 25:20}`, is transitive on P (25 lines), N (25
  lines), and on all 200 support points. Every one of the 50 color-preserving
  automorphisms of the P–N incidence graph lifts to a unique projective
  symplectic similitude, and all 50 lie in `PSp(4,7)` (multiplier in
  `{1,2,4}` = squares mod 7). The graph is a D25-transitive bipartite
  `(25,8)` configuration (two sides 25+25, 200 edges, 8-regular, girth 4,
  650 four-cycles for hint/T0/T1 and 600 for T2; not a generalized quadrangle incidence
  graph).
* **No 2-cover contains any full side.** For each of the eight sides, a
  100-line 2-cover containing all 25 side lines is **INFEASIBLE** by OR-Tools
  CP-SAT, independently confirmed **INFEASIBLE** by SciPy/HiGHS MILP. Hence
  no new explicit cover was found and no membership walk was needed. Because
  collineations preserve 2-covers, this also proves **no PGSp(4,7) image of
  any side is contained in any 2-cover at all**, not merely in the known
  10,080 covers. The known10080 overlap maxima are only 19 (hint_P), 17
  (hint_N), 18,18,17,16,17,18 (T0_P,T0_N,T1_P,T1_N,T2_P,T2_N); 0 covers
  contain all 25 or the 50-line union, and every known cover meets the union
  (no union-avoiding cover).
* **P∪N cannot be extended to a 2-cover, by a one-line proof.** P∪N is 50
  lines with loads 2 on S (200 points) and 0 on T. Every one of the remaining
  lines meets S (zero skew candidates, in fact at least 2 points of S).
  Adding any line makes some point of S have load ≥3. So P∪N is a maximal
  50-line partial 2-cover and no superset is a 2-cover. (Incidence counting
  alone already rules out 50 lines as a full 2-cover: 50*8=400 incidences,
  whereas a 2-cover needs 800.)
* **Even near-containment by 24 of 25 lines is impossible for the hint
  sides.** CP-SAT proves no 2-cover contains the 24 lines of hint_P omitting
  its line 0, nor the 24 lines of hint_N omitting line 7. Since `D25` is
  transitive on the 25 lines of P and on the 25 lines of N, every 24-subset
  is equivalent; hence any 2-cover meets hint_P in at most 23 lines and
  hint_N in at most 23 lines. Known10080 achieve 19 (hint_P) and 17
  (hint_N); a 60 s overlap-optimization only confirmed 19 achievable, with
  best bound 25 (UNKNOWN exact maximum, interval [19,23]).
* No modular linear obstruction: the residual load vector
  `r=2*1-A_S^T` for a 2-cover containing a side lies in the column span of
  the free-line incidence matrix over F_p for p=2,3,5,7,11,13 (rank free =
  rank augmented =225 in all cases). The infeasibility is integral/binary,
  not rational or modular.

No new 2-cover, no new m4 cover, no contradiction to existing knowledge.
Everything below is scratch-only evidence.

## 2. Inputs (tracked, read-only) and geometry

* `research/experiments/w37-quotient-exact-20261206/quotient.py::geometry(7)`
  and `research/experiments/w37-3ovoid-plane-20261205/wplane.build(7)`:
  both load identical ordered 400 isotropic lines on 400 points; checked again
  here (`core.py`, `analyze.py`). Symplectic form
  `<x,y>=x0y2-x2y0+x1y3-x3y1`; point representatives from `wplane.points_lex(7)`.
* a25 sides: `w37-trades25-20261226/output/a25_normalized_hint.json` (P,N)
  and `trades25_verified.json` (T0,T1,T2 P_lines/N_lines).
* known10080: `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`
  `mask_hex` (10080 hex masks). Independently re-parsed bit i=line i,
  bit_count=100, and every cover re-verified to have point loads exactly2
  (`analyze.log`; 10080/10080 valid).
* SHA-256 of the three input files is recorded in
  `results/summary.json:input_sha256`. Hint P/N hashes match the beyond24
  audit: P `931b11ff…`, N `99be68fc…`.

## 3. Maximality, support spectra, complement

All eight sides: 25 distinct lines, 0 same-side intersecting pairs, point
load histogram `{0:200,1:200}`, support 200, zero candidate lines
(`results/analysis.json:sides`). Zero candidates is exact: `|L∩S|=0` occurs
0 times. In fact `|L∩S|>=2` for every line.

Line spectrum by support type (all 400 lines):

| support type | sides | |L∩S|=2 | 3 | 4 | 5 | 6 | 8 | total |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A | hint_P/N, T0_P/N, T1_P/N | 75 | 150 | 50 | 50 | 25 | 50 | 400 |
| B | T2_P/N | 100 | 100 | 50 | 100 | 0 | 50 | 400 |

For type A the 50 lines with `|L∩S|=8` are exactly `P∪N`; outside them the
counts on `k∈{2,3,4,5,6}` are `{75,150,50,50,25}` (sum 350). For type B they
are `{100,100,50,100}` on `{2,3,4,5}`. Since P and N each already give 25
full lines and are disjoint, the full-line set is P∪N and the complement
`T` has no full line. T-intersection spectrum (8−k): type A
`{0:50,2:25,3:50,4:50,5:150,6:75}`, type B `{0:50,3:100,4:50,5:100,6:100}`.
T is a 200-point set with no line inside and max 6 points per line; S is a
200-point 2-fold blocking set. Neither S nor T has constant line
intersection, so neither is an m-ovoid; S has full lines and point loads
0/1, so P/N are not hemisystems (m=4 line covers have 200 lines and every
point on 4).

**Two resolutions only.** Lines contained in S are exactly P∪N. A partial
spread of size25 contained in S must choose lines from P∪N pairwise skew.
Every P-line meets 8 N-lines; so one cannot mix a P-line with N-lines, or
P-lines with N-lines, in a skew set. Hence the only 25-line resolutions of S
are P and N. This is also why the P–N incidence graph is 8-regular: each
point of S lies on a unique P-line and unique N-line.

Distinctness/overlaps: the eight line sets are all distinct and have four
distinct supports (one per pair: hint, T0, T1, T2). Support sizes of pairwise
intersections (off-diagonal, symmetric): hint vs T0 108, hint vs T1 98,
hint vs T2 94; T0 vs T1 100; T0 vs T2 50; T1 vs T2 50. Line overlaps between
different sides are tiny (0–4 lines; see `results/analysis.json`). In
particular literal hint_P/N share only 1–4 lines with tracked T-side lines:
the normalized hint is a different representative, conjugate to a tracked
side rather than literally one of them.

## 4. Bipartite P–N incidence graphs

For each pair P,N the graph has vertices 25 P lines +25 N lines and one edge
per intersection point; simple, bipartite, **200 edges, 8-regular on both
sides, connected** (single component of size 50). Since P,N are partial
spreads, a P-line and N-line meet in at most one point and each edge is a
distinct support point.

| invariant | hint/T0/T1 (type A) | T2 (type B) |
|---|---|---|
| edges / degrees | 200 / both sides all 8 | 200 / both sides all 8 |
| girth | 4 | 4 |
| 4-cycles (K_{2,2} count) | 650 | 600 |
| same-side P pair common N neighbours | `{0:25,1:25,2:125,3:75,4:50}` | `{1:50,2:150,3:50,4:50}` |
| spectrum | ±8 once each; all other 24 eigenvalues multiplicity 2 | ±8 once each; 12 other ± pairs each multiplicity 4 |
| graph Aut (color-preserving) | 50 = D25 (hint enumerated completely; T0/T1 isomorphic) | not completed; p5 gives ≥C5; no order claimed |

Type A P-pair common-neighbor histogram is identical for hint, T0, T1
(audit's hint–T0/T1 color-preserving isomorphism is consistent); T2 differs
(min common neighbours 1, more 4-cycles). Type A spectrum: ±8, plus
±3.851445, ±3.567882, ±3.529683, ±3.382168, ±2.871208, ±1.618034,
±1.515031, ±1.288582, ±0.926704, ±0.618034, ±0.544628, ±0.428794 each
twice. Type B spectrum: ±8 once, ±3.985055, ±2.422651, ±2.0, ±1.803613,
±1.696674, ±1.455464 each four times. Both are **not** GQ incidence graphs:
a generalized quadrangle incidence graph is 8-regular only for GQ(7,7) with
400+400 vertices and has girth 8/no 4-cycles, whereas here 25+25 vertices and
650 (type A) or 600 (type B) four-cycles. Type A is a cyclic/D25 highly symmetric bipartite
configuration; its C25 subgroup acts regularly on each side.

## 5. Exact stabilizer/orbits of the normalized hint

`lift_aut.py` enumerated all 50 color-preserving graph automorphisms of the
hint P–N graph with NetworkX `GraphMatcher` (complete, 30.75 s;
`results/aut_hint.json`). Each graph automorphism gives a bijection of the 200
support points (edge intersections). A projective frame of five support
points (general position, found deterministically) was used to solve over F7
for the unique projective map `A∈PGL(4,7)` sending each frame point to its
image; the map was checked on all 200 support points and against the
symplectic form `A^T J A = λ J`.

Result: **50/50 graph automorphisms lift, 0 fail**, multipliers
`{1:15, 2:22, 4:13}` — all are nonzero squares in F7, so every class has a
representative in `Sp(4,7)`; the stabilizer lies in `PSp(4,7)` (index-2
subgroup of `PGSp`). Projective element orders:
`{1:1, 2:25, 5:4, 25:20}`. It is nonabelian of order50 with 20 elements of
order25 and 25 involutions: **dihedral group D25 = C25 ⋊ C2**. Action:
transitive on P (single orbit of 25), transitive on N (single orbit25),
transitive on all 200 support points; order-25 elements act as a 25-cycle on
P and on N; involutions fix one P-line and one N-line and swap the remaining
12 pairs; order-5 elements give five 5-orbits on each side. Group generated
by the lifted matrices on P (and on N) has order50.

**Why this is the full stabilizer of a single side.** For the hint support S,
the full lines contained in S are exactly P∪N (50 lines). If `g∈PGSp`
stabilizes P, then `g(S)=S`, so g permutes the 50 full lines P∪N; as it
stabilizes P setwise, it must stabilize N too. Conversely stabilizing N
stabilizes P. Therefore `Stab(P)=Stab(N)` equals the color-preserving
stabilizer of the pair, which injects into the 50 graph automorphisms. All
50 lift, so `|Stab(P)|=|Stab(N)|=50`. This also gives `Stab(P)=Stab(N)` and
the two resolutions are the unique partner structure. (Stab(S) itself could
additionally contain elements swapping P and N; that extension was not
computed and is irrelevant to Stab(P).)

For tracked T0/T1/T2 sides: K3315 records all three arising as differences of
p5_02-invariant m4 covers, hence each T-side is invariant under the order-5
element p5 (so stabilizer at least C5). The hint is documented as an Sp image
of round5 T0/T1, so its exact D25 stabilizer transports to the corresponding
source side. We did not lift T0/T1/T2 graph autos directly; the T2 graph Aut
enumeration was stopped on wrap request (no order claimed), and T0/T1 only
inherit graph Aut order50 via the tracked hint isomorphism.

## 6. Known10080 intersections and containment

All 10,080 literal B-fixed covers were re-parsed and verified. Overlap
histograms (number of covers with `|C∩side|=k`) are in
`results/analysis.json:known10080:overlap_with_side`. Summary:

| side | min | modal | max | mean | # containing all25 | # avoiding all25 |
|---|---:|---:|---:|---:|---:|---:|
| hint_P | 0 | 6 | **19** | 6.03 | 0 | 35 |
| hint_N | 0 | 5 | **17** | 6.47 | 0 | 9 |
| T0_P | 0 | 6 | 18 | 6.157 | 0 | 52 |
| T0_N | 0 | 5 | 18 | 6.157 | 0 | 58 |
| T1_P | 0 | 6 | 17 | 6.033 | 0 | 28 |
| T1_N | 0 | 6 | 16 | 6.033 | 0 | 22 |
| T2_P | 0 | 5 | 17 | 5.971 | 0 | 35 |
| T2_N | 0 | 5 | 18 | 5.971 | 0 | 57 |

For a random 100-subset of 400, overlap with a fixed 25-set has mean 6.25,
sd 2.10; the observed distributions are broadly of that scale but have
heavier upper tails (hint_P: 5 covers with ≥16, expected ≈0.23; one cover
with 19, expected ≈0). So some known symmetric 2-covers intersect P/N
unusually deeply, yet none comes close to containing even 24. Union P∪N
(50 lines) overlap: hint `min3,max22`, T0 `min3,max22`, T1 `min4,max20`,
T2 `min3,max21`; every cover meets the union (0 avoiding), none contains it
(0 containing all50).

## 7. 2-cover containment / extension tests (decisive negative)

Model: fix a side `P⊂C`. Free binary variables `x_L` for the 376 lines outside
P; for each point p, `Σ_{L∋p, L∉P} x_L = 2 - |P lines through p|`, which is
1 on the 200 support points and 2 on the other 200; add `Σ x_L = 76` (for 24
fixed lines) or 75 (for 25). This is an exact cover / 0-1 MILP; a solution is
exactly a 100-line 2-cover containing the fixed side.

### 7.1 Full side (25 lines): all 8 INFEASIBLE in two independent solvers

| side | CP-SAT status | CP-SAT wall s | conflicts | HiGHS MILP status | HiGHS wall s |
|---|---|---:|---:|---|---:|
| hint_P | INFEASIBLE | 2.36 | 73 | INFEASIBLE | 6.34 |
| hint_N | INFEASIBLE | 2.60 | 64 | INFEASIBLE | 10.26 |
| T0_P | INFEASIBLE | 3.81 | 161 | INFEASIBLE | 9.04 |
| T0_N | INFEASIBLE | 5.06 | 29,864 | INFEASIBLE | 10.85 |
| T1_P | INFEASIBLE | 1.86 | 10,146 | INFEASIBLE | 8.63 |
| T1_N | INFEASIBLE | 1.51 | 24 | INFEASIBLE | 8.21 |
| T2_P | INFEASIBLE | 2.15 | 56 | INFEASIBLE | 23.31 |
| T2_N | INFEASIBLE | 1.94 | 51 | INFEASIBLE | 19.59 |

CP-SAT 9.15.6755, 8 workers, time limits 15 s each (all finished well under);
HiGHS via `scipy.optimize.milp` 30 s limit each, all returned status 2
`model_status is Infeasible`. Logs: `cpsat_quick.log`, `cpsat_others.log`,
`milp_crosscheck.log`; JSON `results/cpsat_quick.json`,
`results/milp_crosscheck.json`, `results/summary.json` (T-side CP-SAT rows
parsed from log). These are solver-reported exact infeasibility certificates,
not DRAT/LRAT proofs; two independent solvers agree. No `chosen` cover exists.

**Human proof for P∪N (no solver):** P∪N is 50 lines with load2 on S and 0
on T. Every line meets S in at least 2 points (so certainly no line lies in
T). Any strict superset within 400 lines adds a line hitting S, producing
load≥3 at a support point, hence cannot be a 2-cover. So no 2-cover contains
both P and N, and P∪N is inclusion-maximal among 50-line partial 2-covers.
Also a 50-line set cannot itself be a 2-cover because its incidence total is
50·8=400 rather than 2·400=800.

**Conjugacy corollary:** Let g∈PGSp(4,7) and C any 2-cover with g(P)⊂C.
Then P⊂g^{-1}(C) and g^{-1}(C) is again a 100-line 2-cover, contradicting
INFEASIBLE for literal P. Hence **no collineation image of P, N, or any of the
eight sides is contained in any 2-cover**, known or unknown. Equivalently the
entire PGSp orbit of each side is disjoint from the "contained in a 2-cover"
set. This closes the "contained / transformed contained" route, not just for
known10080.

### 7.2 Near-containment 24 of 25 lines for hint sides

CP-SAT, same model with 24 fixed lines, 76 free chosen lines, 30 s limit,
seed1: omitting hint_P line0 (line index 0) is INFEASIBLE in 8.93 s
(conflicts296, branches21,562); omitting hint_N line7 is INFEASIBLE in
10.14 s (conflicts341, branches37,276). `results/cpsat_near24.json`.
Because D25 acts transitively on P lines and on N lines, conjugating by the
appropriate stabilizer element maps any other omitted line to these ones;
thus no 2-cover contains any 24-line subset of hint_P or hint_N. Therefore
the maximum possible overlap of any 2-cover with hint_P or hint_N is at most
23. Known10080 achieve 19 and 17 respectively; a 60 s CP-SAT maximization
`max Σ_{L∈P} x_L` with the best literal known cover (overlap19) as hint
returned FEASIBLE objective19, bound25 at timeout (`opt_overlap_hint_P_1.json`),
so exact maximum is UNKNOWN, bounded 19≤max≤23. The optional near-23 subset
probe and T-side near-24 probes were stopped on the lead's wrap request; no
claim is made for them.

### 7.3 Modular span test

For all eight sides, over F2,F3,F5,F7,F11,F13, the 400×375 free-line
incidence matrix has rank225 and appending residual vector r leaves rank225
(`results/modular_span.json`, `modcert.log`). So the integral infeasibility
is not detected by linear algebra over these fields; the rank225 matches the
known point-line incidence rank of W(3,q). This explains why a simple linear
obstruction was not found and is recorded as a bounded structural negative.

## 8. Limits / honest status

* Exact finite verification of structure for all eight tracked sides and all
  10,080 literal known covers done. No new object produced.
* Containment INFEASIBLE is solver-reported (two independent solvers), not a
  DRAT proof. Near-24 INFEASIBLE is CP-SAT only, for the canonical omitted
  line on each hint side (then transported by D25 transitivity).
* T0/T1/T2 exact geometric stabilizers were not independently lifted; only
  hint exact D25 is proved here. p5-invariance gives ≥C5 for tracked T sides.
  T2 graph Aut enumeration was stopped (no order claimed); T0/T1 graph Aut
  order50 is inherited from the tracked isomorphism to hint.
* Stab(S) (including potential P↔N swappers) not computed; Stab(P)=Stab(N)
  exact order50 is proved.
* No exhaustive classification of all size25 maximal partial spreads or all
  a25 trades; only the tracked eight sides and their known/Symplectic-
  transport containment behavior. No non-containment statement for other
  objects; no nonexistence of new2cover/asymmetric covers overall.

## 9. Files and reproduction (scratch)

| file | purpose |
|---|---|
| `README.md` | task, headline results, file index, commands |
| `REPORT.md` | this report |
| `core.py` | read-only geometry + tracked input loader |
| `analyze.py` | maximality, support line spectra, graph invariants/spectrum, known10080 overlap verification |
| `lift_aut.py` | lifts all 50 graph automorphisms to PGL(4,7), tests symplectic multiplier, group orders/orbits |
| `t2aut.py` | optional T2 graph Aut (stopped; no result) |
| `cpsat_extend.py` | CP-SAT full-side containment probes (modes `quick`, `one`) |
| `crosscheck_milp.py` | independent SciPy/HiGHS MILP full-side cross-check |
| `cpsat_near.py` | near-containment probes (24/25 done; 23 stopped) |
| `opt_overlap.py` | bounded overlap maximization (optional, 60 s baseline only) |
| `modcert.py` | F_p rank/column-span test |
| `final_summary.py` | assembles `results/summary.json` from actual outputs |
| `results/summary.json` | compact machine-readable verdict, arrays, invariants, statuses |
| `results/analysis.json` | full side data, overlap histograms, graph invariants |
| `results/aut_hint.json`, `results/stabilizer_hint*.json` | 50 graph autos; lifted matrices and group analysis |
| `results/milp_crosscheck.json`, `results/cpsat_*.json`, `results/modular_span.json` | raw solver/modular outputs |
| `*.log` | captured runs (incl. stopped optional jobs' empty/partial logs) |

Run from repo root with the system `python` (numpy, networkx, scipy, ortools):

```powershell
python scratch/a25-structure-round30/analyze.py
python scratch/a25-structure-round30/lift_aut.py
python scratch/a25-structure-round30/cpsat_extend.py quick 45
python scratch/a25-structure-round30/crosscheck_milp.py
python scratch/a25-structure-round30/cpsat_near.py near24 30 hint_P hint_N
python scratch/a25-structure-round30/final_summary.py
```
