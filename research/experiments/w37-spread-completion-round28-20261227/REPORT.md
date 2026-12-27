# Round28 REPORT — exact spread-completion census of the two explicit a=24 trades

Date: 2026-12-27 (local). Owner: `spread-completion28` (claimed task-130).
Scratch-only: every file written by this task is under
`scratch/spread-completion-round28/` (about 0.3 MB). No tracked edits, no commits.

## 1. Verdict

**Exact, complete negative: none of the four 24-line sides of the two explicit
a=24 trades extends to a full line spread of W(3,7).**

| trade | side | candidates skew to all 24 side lines | remaining points candidate-covered | remaining points on 0 candidates | completions | max pairwise-skew candidate subset |
|---|---|---:|---:|---:|---:|---:|
| first (`a24_normalized_hint.json`) | A | 16 | 112 / 208 | 96 | **0** | 14 lines, at most 112 points |
| first | R | 16 | 112 / 208 | 96 | **0** | 14 lines, at most 112 points |
| second (`a24_second_trade.json`) | A | 2 | 16 / 208 | 192 | **0** | 2 lines, at most 16 points |
| second | R | 2 | 16 / 208 | 192 | **0** | 2 lines, at most 16 points |

Each side needs **26 distinct completion lines**. The first trade only has 16
candidate lines in total (and 96 of the 208 remaining points lie on no
candidate at all); the second only has 2 (and 192 remaining points lie on no
candidate). This is an unconditional finite obstruction, not a timeout or a
bounded search: both complete exact-cover enumerators stop at the root with a
zero-option point and report zero solutions.

Consequently, for both trades the set of R-completions and the set of
A-completions are empty; there are **0 completion pairs**, no intersection
values `c`, no trade volumes `50-c`, **no new trades of volume >24**, and no
`c=0` union 2-cover from this route. Any claim of a trade of volume 25..49 or a
new 2-cover obtained by spread-completing these explicit sides is impossible.

The original a=24 trades themselves are re-verified: both sides are disjoint
24-line partial spreads with identical point-incidence vector on the same 192
points (`signed_incidence_l1 = 0` for both). No new positive object exists.

## 2. Geometry and input validation

Geometry is `wplane.build(7)["iso_lines"]` from tracked
`w37-3ovoid-plane-20261205`, and is asserted **order-sensitively equal** to
`quotient.geometry(7)` from tracked `w37-quotient-exact-20261206`:

* 400 points, 400 distinct isotropic lines, 8 points per line; every point on 8 lines.
* Pairwise line intersection-size histogram over all `C(400,2)=79,800` pairs:
  `{0: 68,600, 1: 11,200}`, i.e. every two distinct lines meet in 0 or 1 point,
  never in 2. (`400*56/2 = 11,200` adjacent pairs; each line is skew to 343 others.)

Inputs were read unchanged from tracked `w37-trades25-20261226/output/`.
SHA-256:

* `a24_normalized_hint.json` (first): `ae5910e087fa483bbad741f1a49f9eecfe9984f78b6f9243420747df752fb2b2`
* `a24_second_trade.json` (second): `b317696a82c713ece2ebe09926dc226ee2777acd9b557a4c022db7fd0544a0f5`

Independent input audit (`source/census.py`, results in
`results/census_results.json`):

| trade | sizes | disjoint | partial spread each side | incidence hist | support | signed L1 | A/R bipartite degrees | edges | components |
|---|---|---:|---|---:|---:|---:|---|---:|---|
| first | 24,24 | true | true | `{0:208, 1:192}` | 192 | 0 | both `[8]*24` | 192 | `[[24,24]]` (single) |
| second | 24,24 | true | true | `{0:208, 1:192}` | 192 | 0 | both `[8]*24` | 192 | `[[24,24]]` (single) |

Here `signed L1 = sum_p |inc_A(p)-inc_R(p)| = 0`, directly checking the signed
incidence equality `N(1_A-1_R)=0`. Both trades are therefore indecomposable
partial-spread a=24 trades, as previously tracked.

## 3. Why candidates are the only possible completion lines

Let `L` be one 24-line side and `U` its 192-point support. Since `L` is a
partial spread (pairwise skew, each point of `U` on exactly one line of `L`),
a line `m` is skew to every line of `L` iff `m` is disjoint from `U`.
(`=>`: every point of `m` outside `U` would still have to avoid every line of
`L`; since `L` covers `U` exactly once, `m` cannot meet `U` at a point because
that point lies on a line of `L`. `<=`: if `m` is disjoint from `U`, it is
disjoint from each line of `L`.)

A full spread `S` containing `L` has 50 lines; its other 26 lines must be
distinct lines outside `L` that are skew to every line of `L`. Hence they all
belong to the **candidate set** `Cand(L) = {m line : m disjoint from U}`.
Moreover `Cand(L)` depends only on `U`, not on which side covers `U`. The A and
R sides of each trade share the same support `U`, explaining why both sides of
the first trade yield exactly the same 16 candidates, and both sides of the
second exactly the same 2 candidates. (This was checked explicitly; the
candidate lists below are identical per trade.)

The remaining 208 points must each be covered exactly once by 26 pairwise-skew
candidate lines. We test two independent necessary conditions, then enumerate
exact covers directly.

### First trade (both A and R sides, support U24 of 192 points)

Candidates (16 lines):

```
61, 72, 74, 81, 114, 127, 204, 206, 214, 246, 261, 279, 317, 327, 360, 398
```

* Candidate count `16 < 26`: cardinality obstruction already rules out choosing
  26 distinct completion lines.
* Candidate point-degree histogram on the 208 remaining points:
  `{0: 96, 1: 96, 2: 16}`. Sum `96 + 32 = 128 = 16*8`.
  **96 remaining points lie on zero candidates**, so they can never be covered.
  Candidates cover `112` distinct remaining points (`96` once, `16` twice);
  `112 < 208`.
* Candidate intersection graph (simple, since lines meet in ≤1 point):
  16 vertices, **16 edges**, degree histogram `{0: 6, 2: 8, 8: 2}`. The 16
  pointwise incidences at the 16 degree-2 points correspond exactly to those 16
  intersecting candidate pairs; the two degree-8 candidates meet every other
  non-isolated candidate.
* Brute-force enumeration of all `2^16 = 65,536` candidate subsets gives
  **16,576 pairwise-skew subsets**, size histogram:
  `{0:1, 1:16, 2:104, 3:400, 4:1056, 5:2052, 6:3030, 7:3440, 8:3004, 9:2002, 10:1001, 11:364, 12:91, 13:14, 14:1}`.
  The **maximum pairwise-skew subset has size 14** (unique), e.g.
  `[61,72,81,114,127,206,214,246,261,279,317,327,360,398]`, and covers at most
  112 points. Thus even after dropping the coverage requirement entirely, one
  cannot select 26 pairwise-skew candidate lines; the largest possible partial
  extension is 14 lines, far short of 26 (and its 14*8=112 incidences do not
  cover the 208 remaining points).
* Complete exact-cover enumeration (208 columns, 16 candidate rows): both
  algorithms return **0 solutions**; OR-Tools CP-SAT reports infeasible via a
  degree-zero column.

### Second trade (both A and R sides, support U24 of 192 points)

Candidates (2 lines):

```
257, 263
```

* Candidate count `2 < 26`.
* Candidate point-degree histogram on the 208 remaining points:
  `{0: 192, 1: 16}`. Candidates cover only `16` distinct remaining points;
  **192 remaining points lie on zero candidates**.
* Candidate intersection graph: 2 vertices, 0 edges; the two candidates are
  skew to each other (both cover 8 distinct points of a 16-point set).
* Pairwise-skew subsets: sizes `{0:1, 1:2, 2:1}` (4 total); maximum size 2,
  covering at most 16 points.
* Complete exact-cover enumeration (208 columns, 2 candidate rows): both
  algorithms return **0 solutions**; CP-SAT infeasible via a degree-zero column.

### Exact-cover algorithms and counts (targets)

`source/census.py` implements (i) Knuth Algorithm X with a doubly linked sparse
matrix (DLX) and (ii) a bitmask backtracking enumerator that branches on the
uncovered point with fewest fully-contained candidate rows. Neither has any
pruning beyond exact cover/conflict removal. Both were run with generous caps
(100,000,000 nodes, 100,000 solutions); caps were not approached and every run
is marked `complete=true`.

| side | columns | candidate rows | DLX solutions | DLX nodes / rows tried / dead columns | bitmask solutions | bitmask nodes / branches / dead points | CP-SAT |
|---|---:|---:|---:|---|---:|---|---|
| first_A | 208 | 16 | **0** | 1 / 0 / 1 | **0** | 1 / 0 / 1 | INFEASIBLE (zero-degree column 3) |
| first_R | 208 | 16 | **0** | 1 / 0 / 1 | **0** | 1 / 0 / 1 | INFEASIBLE (zero-degree column 3) |
| second_A | 208 | 2 | **0** | 1 / 0 / 1 | **0** | 1 / 0 / 1 | INFEASIBLE (zero-degree column 0) |
| second_R | 208 | 2 | **0** | 1 / 0 / 1 | **0** | 1 / 0 / 1 | INFEASIBLE (zero-degree column 0) |

Node 1 is the root call: each algorithm's minimum-degree column choice finds a
remaining point with zero available rows (DLX) / zero fully-contained rows
(bitmask) and returns. This is a complete search-tree exhaustion, not a bound.

An independent C++17 implementation (`source/verify.cpp`, compiled with g++
`-O2`) reads an integer geometry dump and job file, re-derives candidates and
runs its own DLX, bitmask enumerator and brute-force skew-subset census. It
returns the identical candidate lists, histograms, graph data, solution counts
(0), node counts (1), max skew subset (14 / 2), coverage (112 / 16) and full
skew-subset size histograms. `source/crosscheck.py` asserts equality of all
these JSON fields and wrote `results/crosscheck_results.json`
(`crosscheck_passed=true`, 4 targets + 4 controls).

## 4. Completion pairs, intersections, trade volumes, c=0 covers

For each trade:

* R-completions: **0**; A-completions: **0**; pairs `(S_R,S_A)`: **0**.
* Distribution of `c = |S_R ∩ S_A|`: **empty** (no pairs exist).
* Distribution of trade volume `50-c` of the signed difference: **empty**.
* `c=0` pairs / 100-line union 2-covers: **none**.
* Example new trades of volume >24: **none** (nothing to exhibit).
* Volume <24: impossible; empirically vacuous because there are no pairs.

**Conditional volume bound (independent of the empty pair set).** Suppose a
completion pair existed for one trade: `S_R = R ∪ T_R`, `S_A = A ∪ T_A` with
`|T_R|=|T_A|=26`, `T_R` candidate lines skew to all of `R`, `T_A` skew to all
of `A`, and `R∩A=∅`. Every `A`-line has all 8 of its points in the common
support `U`, where each point lies on a unique `R`-line. Since two distinct
projective lines share at most one point, an `A`-line meets 8 distinct
`R`-lines and so is **not** skew to all of `R`; hence no `A`-line belongs to
`T_R`, and `S_R∩A=∅`. Symmetrically no `R`-line belongs to `T_A`, so
`S_A∩R=∅`. We also verified explicitly that all 24 opposite-side lines meet
exactly 8 lines of the given side (histogram `{8:24}` for all four sides).
Therefore
`S_R∩S_A = (R∪T_R)∩(A∪T_A) = T_R∩T_A ⊆ T_R`,
so `0 ≤ c ≤ 26` and `volume = 50-c ≥ 24`. Equality `volume=24` would require
`c=26`, i.e. `T_R=T_A` and would reproduce the original 24-line trade; `c=0`
gives volume 50 and a 100-line union that is automatically a 2-cover; `c=1..25`
gives volumes 49..25. No such pair exists here because the completion sets are
empty. This also agrees with the earlier conditional minimum a=24 for general
trades.

Since symplectic collineations preserve lines, skewness and spreads and act
bijectively on completion sets, nonexistence for the two explicit supports
also implies nonexistence for every `Sp(4,7)` (indeed `GSp`/similarity) image
of these two trades. Other a=24 supports not symplectically equivalent to these
two are outside this experiment and are not claimed either way.

## 5. Positive controls: the enumerators do find completions

To rule out a zero-by-bug or zero-by-trivial-candidate-set artifact, the same
pipeline was run on four 24-line **subsets of explicit full spreads** from
tracked round6 `w37-spread-pack-round6-20261226/exactcover_all.json`
(`spreads`, 1176 explicit 50-line spreads; all were re-verified as full
spreads). The 24-subsets were sampled deterministically (`random.Random(28)`)
to hit candidate counts 26, 28, 30 and 32. Each has a known seeded completion
(the remaining 26 lines of the host spread).

| control | host spread index | candidates | completions DLX | completions bitmask | nodes DLX / bitmask | seeded completion recovered | C++ agreement |
|---|---:|---:|---:|---:|---|---|---|
| `unique_candidate_26` | 231 | 26 | **1** | **1** | 27 / 27 | yes | identical |
| `multi_candidate_28` | 816 | 28 | **1** | **1** | 27 / 27 | yes | identical |
| `multi_candidate_30` | 327 | 30 | **1** | **1** | 27 / 27 | yes | identical |
| `multi_candidate_32` | 1089 | 32 | **1** | **1** | 27 / 27 | yes | identical |

For the 26-candidate control every candidate must be used and the seeded spread
is the unique completion. For the larger candidate counts both algorithms
independently enumerate the full solution set (one completion in each of these
four instances), return exactly the same line sets, recover the seeded host
spread, and every returned 50-set was checked to be pairwise skew and cover
all 400 points once. DLX and bitmask both visit 27 nodes / try 26 rows along
the single solution path; the C++ implementation reproduces these counts.
This also demonstrates that the candidate condition is not overly strong: a
genuine extendable partial spread with 28 or 32 skew candidates still exists,
so target candidate counts 16 and 2 are real structural obstructions.

**Counterexample to an unqualified "`7 | a` for extendable partial spreads".**
The controls are literally extendable partial spreads of size `a=24`, and
`7 ∤ 24`. For example, tracked spread #231 (index into `spreads`) contains the
24-line partial spread

```
[1,16,25,52,58,70,73,82,95,104,108,199,210,228,255,271,298,303,318,340,362,371,377,388]
```

and is completed by adding

```
[12,35,40,43,118,124,128,147,151,161,163,174,179,194,212,223,243,248,265,275,294,315,327,349,354,394]
```

to a verified full spread. Hence the round28 Muse item-1 headline, if read as a
general theorem about every extendable partial spread, is false. Muse's own
answer carries extra hypotheses (Desarguesian `S0` normalization, graph form,
and a "genuine trade forces `n0=0`" step); only a restricted statement with
those hypotheses might survive. That proof was not audited or formalized here,
and our exact computational negative does **not** rely on it.

## 6. Scope, limits, non-claims

* Only the two explicit tracked a=24 trade sides (first A, first R, second A,
  second R) were completed. No other a=24 trades/supports exist in this
  experiment; conjugates are covered only by the group-action corollary above.
* Result is exact (`COMPLETE` both enumerators and both languages), not a
  time/bound-limited negative. No SAT/DRAT proof was generated; the
  mathematical pigeonhole/coverage proof is contained in this report, and the
  complete search trees are trivially root-only.
* No new trade, no new m4 cover, no new 2-cover/Y0 extension, no volume 25..49
  object was found; in fact none can arise from spread completions of these
  sides.
* Earlier global questions (general a=25+ trades not arising from completing
  these sides, Y0 extension, asymmetric 2-covers) are untouched.
* No tracked files or commits by this worker. `git status` showed only
  pre-existing unrelated `n11-battery` modifications from elsewhere, not made
  or altered here. Scratch total ≈ 0.3 MB, well under 150 MB.

## 7. Reproducibility

From repository root (PowerShell):

```powershell
python scratch/spread-completion-round28/source/census.py
python scratch/spread-completion-round28/source/dump_jobs.py
g++ -O2 -std=c++17 -Wall -Wextra scratch/spread-completion-round28/source/verify.cpp -o scratch/spread-completion-round28/source/verify.exe
.\scratch\spread-completion-round28\source\verify.exe scratch\spread-completion-round28\results\geometry_lines.txt scratch\spread-completion-round28\results\jobs_input.txt scratch\spread-completion-round28\results\cpp_results.json scratch\spread-completion-round28\results\cpp_run.log
python scratch/spread-completion-round28/source/crosscheck.py
```

`source/probe.py` is the initial read-only diagnostic (candidate counts and
degree histograms) kept for traceability; it is not needed for the final
results. Python run wall time for `census.py`: 4.198 s including four positive
controls. C++ cross-check: exit 0 under 1 s.

Key SHA-256 (also stored in `results/census_results.json` /
`results/crosscheck_results.json`):

* `source/census.py`: `b27a47b0b6c610036395af6c7dd99a3f94884875ffbeaad78f57692579ffce28`
* `source/dump_jobs.py`: `1c08c8da0edcb6d5828938eb87accc22e94c459480853fa128d933de8b6536d5`
* `source/verify.cpp`: `a29a8effa653ce4efceb030830c81316cf07bc8f43b0acadbd2be877c887777e`
* `results/geometry_lines.txt`: `bd076dcf7ca58f86d8628acb86e6199010f2025ec24f9d184a94fe873049bfb4`
* `results/jobs_input.txt`: `6abb11a22374bbc8f7bcead345feafc173cf5130912ccfa1c7c8c37d38402d4e`
* `results/cpp_results.json`: `364ef8e4e84333816c02445410404d98261fce6d2ba246197998a7528c7cca48`
* `results/crosscheck_results.json`: `26293989b7b918171a033f8b1761072a2d3620c117bb26f2b2ba863cc1131776`

## 8. Artifact index

| path | contents |
|---|---|
| `README.md` | task, headline result, file index |
| `REPORT.md` | this report |
| `source/census.py` | primary Python verifier, candidates, DLX, bitmask, CP-SAT, skew-subset brute force, controls |
| `source/dump_jobs.py` | exports plain-text job inputs for C++ from tracked files |
| `source/verify.cpp`, `source/verify.exe` | independent C++ DLX/bitmask/skew-subset checker and binary |
| `source/crosscheck.py` | asserts Python/C++ JSON agreement |
| `source/probe.py` | initial diagnostic probe |
| `results/census_results.json` | full detailed per-side/input/control results |
| `results/summary.json` | compact machine-readable summary |
| `results/cpp_results.json`, `results/cpp_run.log` | independent C++ output |
| `results/crosscheck_results.json` | Python vs C++ field equality record |
| `results/census_run.log`, `results/compile.log` | captured Python run / C++ build output |
| `results/geometry_lines.txt`, `results/jobs_input.txt` | C++ inputs derived from tracked geometry/inputs |
