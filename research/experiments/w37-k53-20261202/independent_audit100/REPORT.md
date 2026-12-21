# Independent audit 100 — K1511 / K1512 / K1513

Round: 2026-12-02, `w37-k53`, directory `independent_audit100/`.
All numbers below were recomputed with **fresh code written from the definitions**.
The audited artifacts were read only to learn *what* is claimed; none of their
scripts is imported, called, or transcribed.

Files written here (all new):

| file | role |
|---|---|
| `board.py` | W(3,q) from coordinates: points = 1-dim subspaces of `F_q^4`, `B(x,y)=x0y1-x1y0+x2y3-x3y2`, lines = totally isotropic 2-spaces |
| `audit_moment.py` → `moment_results.json`, `moment_run.log` | K1511 |
| `audit_dp.py` → `dp_run.log` (ILP), `stars_results.json`, `counts_results.json`, `counts_run.log`, `audit_counts.py` | K1512 |
| `audit_k1.py` → `k1_results.json`, `k1_run.log` | K1513 |

Environment: system Python 3.12.13, numpy 2.5.1, scipy 1.18.0 (HiGHS through
`scipy.optimize.milp`). Ran with `-B` (no `__pycache__`), no executables, no
PDF/HTML.

Board self-checks (`board.py`, asserted in code): for q = 2,3,5,7 the number of
points and lines is `q³+q²+q+1` (15, 40, 156, 400), every line has `q+1` points,
every point lies on `q+1` lines, every collinear pair lies on exactly one line,
and the collinearity graph is `srg(v, q(q+1), q-1, q+1)`: (15,6,1,3), (40,12,2,4),
(156,30,4,6), (400,56,6,8).

---

## 1. PASS / FAIL

Legend: **PASS** = claim reproduced exactly; **PARTIAL** = core value right but a
stated detail is wrong; **FAIL** = claim as stated is false / not derivable.

### K1511 — moment identity

| # | claim | verdict | my numbers |
|---|---|---|---|
| 1.1 | `T = (q+1)C(K,2) - C(q+1,2)(v-K) - (q+1)²X + 2qE` | **PASS** | 196 sets (40 random + 9 structured, for each q ∈ {2,3,5,7}): **0 mismatches**, exact integer equality |
| 1.2 | key step `e(u) = d_u + (q+1)x_u - (q+1)` | **PASS** | checked point-by-point on the same 196 sets: 0 mismatches; also `Σ_u e(u) = (q+1)X` in every case |
| 1.3 | `E ≥ 17` at q=7, K=53 | **PASS** | `X = 24`, bound `228/14 = 16.28…` → 17. 40 random 53-sets: `E ∈ [173, 217]`, all ≥ 17 |
| 1.4 | `E ≤ 35` at q=7, K=53 | **FAIL as stated** | 40 random 53-sets: `E ∈ [173, 217]`, i.e. 5–6× the claimed cap; the cited inequality `T ≤ (X²-(2E-X))/2` is violated 40/40 (see §3) |
| 1.5 | `E ∈ [12,14]` at q=5, K=28 | **PARTIAL** | `X = 12`; `T ≥ 0` alone gives only `E ≥ 9` (`84/10`); `E ≥ 12` follows only from `E ≥ X`, which needs *blocking*; `E ≤ 14` uses the same invalid inequality; random 28-sets have `E ∈ [59, 90]` |

### K1512 — double plane, critical f, counts

| # | claim | verdict | my numbers |
|---|---|---|---|
| 2.1 | theorem N at q=3, f=3: min = 11 = q²+q-1 | **PASS** | all-Z ILP (`Σ_{p∉D} x_p ≤ 3`, HiGHS `status=0`): **11**; and F = 0..6 all give 11; `\|C∖D\| = 3` exactly: 11 |
| 2.2 | theorem N at q=5, f=5: min = 29 = q²+q-1 | **PASS** | all-Z ILP: **29**; F = 0..5 all give 29; `\|C∖D\| = 5` exactly: 29 |
| 2.3 | all-Z reduction at q=7, F = 0..6 → 55 | **PASS** | ILP: 55, 55, 55, 55, 55, 55, 55 (F=0..6), `status=0` each, `\|C∖D\| = 7` exactly: 55 |
| 2.4 | all-Z reduction itself (min over Z ≡ capacity row) | **PASS** | q=3 exhaustive over **all** Z with `\|Z\| ≤ 2` (172 subsets, independent branch-and-bound solver): min = 11 in every subset class (`\|Z\|=0`: 11; `=1`: 11 over 19; `=2`: 11 over 152). The equivalence `C ⊆ D∪Z ⟺ C∖D ⊆ Z` is also trivially exact |
| 2.5 | star family, all `q(q-1)` members block | **PASS** | q=3: **6/6**, size 11 = q²+q-1, `\|C∖D\| = 3`, all blocking, `F ⊆ Z`, `F` pairwise non-collinear; q=5: **20/20**, size 29, `\|C∖D\| = 5`, all blocking |
| 2.6 | N1 = 2968 (q=7) | **PASS** | 11200 double planes, `\|D\| = 106`; #planes containing a given point = **2968 for all 400 points**; identity `2968·400 = 11200·106` ✓ |
| 2.7 | 420 per line | **PASS** | #planes containing a given line = **420 for all 400 lines** |
| 2.8 | N2 = 763 / 784 | **PASS** | 763 for a collinear pair, 784 for a non-collinear pair; identity `11200·763 + 68600·784 = 62328000 = 11200·C(106,2)` ✓ |
| 2.9 | N3 = 420 / 196 / 448 | **PARTIAL** | 420 (3 collinear points) ✓ uniform; 196 (two-plus-one) ✓ uniform — **and also 196 for exactly one collinear pair**; 448 is only a *special* general-position orbit: the generic value is **203**, and 448 occurs on exactly `1/q²` of the general-position triples (137200 of 6722800). See §4 |

### K1513 — K(1), H, spectrum, spread

| # | claim | verdict | my numbers |
|---|---|---|---|
| 3.1 | 33-point witness is a partial ovoid | **PASS** | 33 distinct points, **0 collinear pairs of 528**; line histogram `{0:136, 1:264}` reproduced from my own board (not from `board.txt`) |
| 3.2 | H = graph on the 343 points non-collinear with p0 | **PASS** | 343 vertices, **48-regular**, **8232 edges** (= 343·48/2), induced subgraph of the collinearity graph |
| 3.3 | spectrum `48¹, 6¹⁶⁸, (-1)⁴⁸, (-8)¹²⁶` | **PASS** | `numpy.linalg.eigvalsh` on the 343×343 adjacency: exactly {48:1, 6:168, -1:48, -8:126}, multiplicities sum 343 |
| 3.4 | H is a Heisenberg Cayley graph | **PASS** | independent affine model: point `⟨(a,1,b,c)⟩ ↔ (a,b,c) ∈ F_7³` (the 343 points are exactly those with `v1 ≠ 0`); with `(a,b,c)(a',b',c') = (a+a'+bc'-cb', b+b', c+c')`, `S = {(0,b,c) ≠ 0}`: `u ~ v ⟺ u⁻¹v ∈ S`, **58653/58653 pairs, 0 mismatch**, `\|S\| = 48`; group axioms hold on the sample tested |
| 3.5 | q=7 spread: 50 disjoint lines partitioning the points | **PASS** | the 50 indices in `independent_dfs/spread_w37.txt`: 50 distinct lines, all of size 8, pairwise **disjoint**, covering **all 400** points; the referenced `w37_board.txt` is a valid W(3,7) (400/400, 8 per line, 8 per point, λ=6, μ=8, 11200 collinear pairs) |
| 3.6 | `33 ≤ K(1) ≤ 43` | **PARTIAL** | 33 verified (3.1); the upper bound 43 is Tallini's literature theorem (`q²-q+1 = 43` arithmetic ✓) and is *not* computationally verified here (nor is the MILP dual bound 45) |

---

## 2. What I did **not** re-run

* The MILP run behind `33`/dual `45` (K1513) — only the witness was re-verified.
* Theorem Q (f₀ = 14) — the ILP part I confirmed only for F ≤ 6 (= 55); F = 7..14
  (their claim: 55 throughout) was not re-run. Everything I did run (F ≤ 6) is
  consistent with it.
* `f`-profile values of theorem O, theorem P counterexample, theorem S.
* The `+f` variant ("minimum exactly 55+f") and the `q=5`/`q=3` calibration sweeps
  of `exact_all_Z.py` beyond F = 5 / F = 2 respectively.

## 3. Discrepancies, with severity

**D1 (Medium) — K1511: the upper-side bound `E ≤ 35` (q=7, K=53) / `E ≤ 14`
(q=5, K=28) is false as stated, and the inequality it is derived from is not
valid for general point sets.**
The item says the upper bound follows from `T ≤ (X² - (2E - X))/2`. That
inequality fails on ordinary sets:
* q=7, C = one line (8 points): `T = 14112`, right side `0`;
* q=7, 40 random 53-sets: `T ∈ [~2500, ~3100]`, right side `≈ 100`; the
  conclusion `E ≤ 35` fails 40/40 (`E ∈ [173, 217]`);
* q=5, 40 random 28-sets: `E ∈ [59, 90]`, conclusion `E ≤ 14` fails 40/40.

For **blocking** sets the inequality survived every test I made (`q=3` τ-set:
`T = 6 =` right side, tight; `q=3` double plane: 462 vs 1107; `q=5` double
plane: 4160 vs 16000; `q=5` complement of a pencil: 39651 vs 175215), so a
blocking-set-only version may well be true — but the item states the bound with
no such hypothesis and gives no proof of the inequality, so as written it is
unsupported and, unqualified, false. This does not affect K1511's lower bounds
(`E ≥ 17`, `E ≥ 12`-with-blocking) or its "no contradiction" conclusions.
Verdict for the specific audit item "E ≤ 35": **FAIL as stated**; the honest
statement is `E ≥ 17` (proved by `T ≥ 0`) and *no* verified upper bound.

**D2 (Low–Medium) — K1512 N3: `448` is not the value of "general position"; it is
one of two orbits.** Intrinsic triple types are 4 (number of collinear pairs
= 3, 2, 1, 0), not 3. Values I get (uniform within each class except the last):

| q | 3 pairs (line) | 2 pairs | 1 pair | 0 pairs (generic) | 0 pairs (special) |
|---:|---:|---:|---:|---:|---:|
| 3 | 42 | 36 | 36 | 39 (2880) | 48 (360) |
| 5 | 165 | 100 | 100 | 105 (312000) | 180 (13000) |
| 7 | 420 | 196 | 196 | **203** (6585600) | **448** (137200) |

The special class is exactly `1/q²` of the general-position triples, and the
double-counting identity `Σ_triples #D ∋ triple = #D·C(|D|,3)` holds only with
the split (verified by full enumeration at q=3, q=5 and by exact integrality at
q=7). Using 448 as *the* general-position value inflates any double-counting
estimate; 203 is the generic one. (K1512's theorem S conclusion is not affected
in direction — using a larger value only weakens the bound — but the table as
printed is not a type table.)

**D3 (Low) — K1513: "495 対すべて B ≠ 0".** A 33-point set has
`C(33,2) = 528` pairs (496 if the pairs through p0 are excluded). The witness
itself passes: 0 collinear pairs out of 528.

**D4 (Low, bookkeeping) — the spread path in the audit brief
(`w37-k53-20261202/independent_q7_machinery/spread_w37.txt`) does not exist.**
The file is `w37-k53-20261202/independent_dfs/spread_w37.txt` (identical copy
under `tau-q7-and-w35-census-20261202/independent_q7_machinery/`).

**D5 (Info) — K1512 §"定理 Q′" note on q=5 is consistent with my run:** the
29-point minimum persists while individual optimal solutions already use 5
outside points, so "min stays 29" and "+f is sharp" are different statements;
no error, just worth keeping distinct.

## 4. Bottom line

* K1511's identity and its lower-bound consequences are **solid** (exact, 196
  sets, all four q). Its upper-side claim (`E ≤ 35`, `E ≤ 14`) is **not**
  established and is false without a blocking-set hypothesis.
* K1512's theorem N (f = q critical, minimum `q²+q-1`), the star equality family,
  and the counts N1/Nline/N2 are **exactly reproduced** independently. The N3
  row needs the 4-type/2-orbit correction (203 vs 448).
* K1513's witness, H, spectrum, Heisenberg Cayley structure and the q=7 spread
  are **exactly reproduced**; the only errors found are the "495 pairs" count
  and the unverified (literature) upper bound 43.
