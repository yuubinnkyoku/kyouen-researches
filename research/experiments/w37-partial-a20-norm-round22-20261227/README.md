# partial-a20-round22 — stronger WLOG normalization + CP-SAT/SAT portfolio (task-98)

Scratch-only deliverable (`scratch/` is gitignored). No tracked edits, no commits.
All new artifacts are in `scratch/partial-a20-round22/` (well under 200 MB; no
large logs/caches retained beyond a 7.3 MB DIMACS control CNF).

## Headline

- **Flag normalization verified and strengthened rigorously.** Using explicit
  symplectic transvections of W(3,7) and exact permutation-group orders, the
  following WLOG assumptions are proved for partial-spread trades (any a>=8):
  `P0 = line 0`, `N` contains `line 1` (the unique N-line crossing line0 at
  point p0=0), and in fact `N` also contains `line 13` and `line 19` (crossing
  line0 at points 1 and 2). Thus for a normalized solution P,N are completely
  fixed on the pencils through points 0,1,2 of line0.
- **Positive controls accepted**: the tracked valid a=24 partial trade,
  conjugated into the normalized frame, is accepted both by the normalized
  full CP-SAT model (OPTIMAL, certificate_valid=true) and by the normalized
  PySAT/CaDiCaL CNF encoding (SAT, certificate_valid=true). The model is not
  overconstrained.
- **a=20 remains UNKNOWN** in the runs below; no FOUND, no INFEASIBLE. This is
  a resource limit, not a negative result and gives no bound.

## 1. Geometry and verified normalization

Geometry is `common.get_geom()` (byte-identical copy of the tracked round21
`common.py`, itself reading tracked `w37-quotient-exact-20261206/quotient.py`):
points = canonical nonzero vectors in F7^4, lines = isotropic projective lines
for `bilin(x,y)=x0*y2-x2*y0+x1*y3-x3*y1`, 400 points / 400 lines, 8 points per
line, 8 lines per point, 56 lines meeting a fixed line. In this ordering
**line0 ∩ line1 = {point 0}** (`symmetry_stage1.json`); lines through point 0
are exactly `[0,1,2,3,4,5,6,7]`.

Group action: for each nonzero vector v the symplectic transvection
`T_v(x) = x + bilin(x,v) v` is checked to preserve the symplectic form and to
permute the 400 lines. Five such transvections generate a group G acting on
lines; sympy 1.14.0 gives |G| = 138,297,600 (an index-2 subgroup of
Sp(4,7)=276,595,200, still flag-transitive as shown below).

Symmetry chain (`symmetry.py`, `stage2.py`, `symmetry_stage1.json`,
`symmetry_stage2.json`, logs):

| statement | orbit / order | consequence |
|---|---|---|
| orbit of line0 under G | 400 = all lines | P0 may be mapped to line0 |
| orbit of ordered pair (line0,line1) | 22,400 = 400*56 | after P0=line0, the N-line crossing line0 at p0 may be mapped to line1; also P1=N0=0 |
| stabilizer K1 of (line0,line1) order | 6,174 | |
| K1 orbit of candidate line 13 | 49 = 7 points * 7 lines | 13 meets line0 at point1 and is skew to line1; any second N-crossing line may be mapped to 13 |
| stabilizer K2 of (line0,line1,line13) order | 126 | |
| K2 orbit of candidate line 19 | 42 = 6 points * 7 lines | 19 meets line0 at point2 and is skew to line1,13; any third N-crossing line may be mapped to 19 |
| stabilizer of (line0,line1,line13,line19) order | 3 | residual symmetry left, no further normalization used |

The candidate counts are structural: for a point p of line0 other than the
already-used crossing points, the unique line through p meeting any already
fixed N-crossing line is line0 (GQ axiom: p is collinear with exactly one point
of that line, namely its intersection with line0). Hence the 7 other lines
through p are pairwise skew to all fixed crossing lines, and all candidates at
different points of line0 are pairwise skew. Therefore the orbit sizes 49 and
42 equal the whole candidate sets, proving transitivity at each step.

Practical meaning. Any partial-spread trade with line0 in P has exactly 8 N-lines
crossing line0, one at each point (P0 covers all 8 points; N covers the same
point set with load 1). Choose the crossing at point0, then one at point1, then
one at point2; the table gives a symplectic element mapping those three to
lines 1, 13, 19 while fixing line0. So the following constraints are WLOG:

```
P0=1, N0=0, P1=0, N1=1, N13=1, P13=0, N19=1, P19=0
P_l=0 for l in through[p] \ {0},  p in {0,1,2}
N_13 excluded on through[1]\{13}, N_19 excluded on through[2]\{19},
N_1 excluded on through[0]\{1}
```

The conjugated a24 hint (`a24_hint_normalized.json`) is obtained from tracked
`w37-trades25-20261226/output/a24_normalized_hint.json` by one transvection
(word `[2]`); it satisfies all these fixes and verifies ok with histogram
{0:208,1:192}. (The original hint already had P0=0 and R crossing line0 at
points 0..7 as lines 7,13,20,27,34,40,48,50; the transvection moves that to
1,13,19,25,31,36,43,51.)

## 2. Encodings

### CP-SAT (`model_v2.py`, model `direct_partial_trade_round22_v2`)

P,N,c Bool (1200 vars). `sum P = sum N = a`; `P_l+N_l<=1`; for every point p
`sum_{l ni p} P_l == c_p == sum_{l ni p} N_l` (this implies pairwise skew per
side and equal common covered set). Normalization fixes as above; explicit
crossing equations `sum_{l ni p} N_l == 1` for the 8 points of line0.
Variant `full` adds only consequences:
- `sum_p c_p = 8a`; for each line l, `sum_{p in l} c_p >= 8P_l` and `>=8N_l`;
- for each line l, the exact adjacency identity
  `sum_{m adjacent l} P_m + 8 P_l == sum_{p in l} c_p`, and same for N
  (each adjacent line meets l in one point; l itself contributes its 8 points);
- `sum_{m adj l}P_m <= 8`, `<=56(1-P_l)` and same for N.
Variant `channel` keeps only the size/channel/cardinality/line-lower-bound part
(no adjacency identities). Variant `minimal` is P,N,c sizes+channel only.
`--no-flag-fix` keeps only P0=1,N0=0 (round21-style generic control).

a24 control: normalized full model with `--hint a24_hint_normalized.json
--extra-n-lines 13,19`, 8 workers, 60 s limit -> **OPTIMAL**, 26.83 s,
49,960 conflicts, 173,645 branches, 1200 vars/4469 constraints,
`certificate_valid=true`, `common.verify` ok, sizes 24/24, disjoint, equal
incidence {0:208,1:192}, partial_spread true, FOUND=false (a=24 not below 24).
So the normalized model accepts a genuine a=24 partial trade; it is not
overconstrained. The extra constraints do make this hinted control slower than
round21's plain channel model (1.86 s), indicating tight LP/heavier propagation.

### PySAT/CaDiCaL CNF (`cnf_v2.py`, model `partial_a20_round22_cnf_v2`)

P_l=1..400, N_l=401..800, c_p=801..1200. Clauses:
- pairwise AMO per point pencil for P and for N (pairwise skew; 22,400 binary
  AMO clauses);
- `P_l+N_l<=1` for all l (disjointness);
- c_p <-> (some P line through p) and c_p <-> (some N line through p):
  `~P_l v c_p`, `~N_l v c_p` for l through p, and
  `~c_p v OR_{l through p} P_l`, `~c_p v OR N_l`;
- exactly a P lines and a N lines via PySAT `CardEnc.equals` totalizer;
- normalization units and at-least-one N crossing clauses for line0 points.
Any SAT model is decoded and independently passed through `common.verify`.
a24 control: normalized encoding with extra fixes 13,19 -> **SAT**, 61.41 s
(60 s timer; solved just at limit), nvars=15152, nclauses=363216 (amortized
AMO+totalizer), certificate_valid=true, common.verify ok {0:208,1:192}.

## 3. Runs and results

All completed runs used the rigorous normalization with extra N-fixes
`--extra-n-lines 13,19`. Results are in `output/` (full parameters/stats) and
aggregated in `results.json`.

| run | encoding/variant | workers | limit s | seed | status | wall s | conflicts | branches | artifact |
|---|---|---:|---:|---:|---|---:|---:|---:|---|
| a=24 positive control | CP-SAT full normalized + hint | 8 | 60 | default | **OPTIMAL**, certificate_valid=true | 26.83 | 49,960 | 173,645 | `output/control_a24_norm_full.json` |
| a=24 positive control | PySAT/CaDiCaL CNF totalizer norm | 1 | 60 | - | **SAT**, certificate_valid=true | 61.414 | - | - | `output/control_a24_cnf_cadical.json` |
| a=19 control | CP-SAT full normalized | 6 | 80 | 2026122722 | **UNKNOWN** | 80.125 | 390 | 90,227 | `output/control_a19_v2_full_norm4_w6_80.json` |
| **a=20 main** | CP-SAT **full** normalized | 10 | 420 | 2026122722 | **UNKNOWN** | 420.384 | **0** | 4,554 | `output/a20_v2_full_norm4_w10_420.json` |
| **a=20** | CP-SAT **channel** normalized | 6 | 150 | 2026122723 | **UNKNOWN** | 150.111 | 513 | 582,169 | `output/a20_v2_channel_norm4_w6_150.json` |
| **a=20** | PySAT/CaDiCaL CNF totalizer norm | 1 | 330 intended | - | **ABORTED / no result** | started 03:02:23, terminated ~03:09:12 | - | - | `output/a20_v2_cnf_cadical_w1_330_ABORTED.json` (no solver status/artifact) |

Details:
- a20 full CP-SAT: 1200 vars, 4469 constraints; 10 workers; 960 Booleans after
  presolve; solver summary: propagations 108,534, integer propagations 113,088,
  LP iterations 149,897, restarts 0, deterministic time 1789.73. It spent nearly
  all time in LP-heavy search (0 conflicts, 4,554 branches), unlike round21's
  channel model (744 conflicts/170k branches at 4 workers/360 s).
- a20 channel CP-SAT: 1200 vars, 2069 constraints; 513 conflicts/582,169
  branches in 150 s with 6 workers; also UNKNOWN.
- a19 control was run under shared load for only 80 s and returned UNKNOWN
  (390 conflicts/90,227 branches). It is not a negative and does not contradict
  the tracked dedicated round9 partial-a19 INFEASIBLE (2 workers, 46.33 s);
  it merely shows the normalized full model is still hard at a19 under short
  budgets in this environment.
- a20 CaDiCaL: the solve started 03:02:23 after CNF construction; the intended
  330 s timer interrupt did not produce a return status within the deadline.
  The process was terminated by the driver at ~03:09:12 with no JSON result and
  no model. It is recorded as ABORTED / no result, not as SAT/UNSAT/UNKNOWN
  evidence. (The a24 control shows the encoding itself is satisfiable and
  correctly decoded; it does not show a20 runtime behaviour.)
- **No FOUND and no INFEASIBLE for a=20. a20 remains open; these UNKNOWN/aborted
  runs give no lower-bound claim.**

## Files

- `common.py` — byte-identical copy of tracked round21 `common.py`.
- `symmetry.py`, `symmetry_stage1.json`, `symmetry_stage1.log` — transvection
  generation and orbit transitivity for lines/pairs/triples.
- `stage2.py`, `stage2.log`, `symmetry_stage2.json`,
  `a24_hint_normalized.json` — conjugated a24 hint, sympy stabilizer orders.
- `model_v2.py` — normalized CP-SAT model.
- `cnf_v2.py` — normalized PySAT/CaDiCaL CNF encoding.
- `output/` — run JSONs, stdout/search logs, control CNF.
- No tracked file was modified; no commit was made.
