# task-114 REPORT — independent audit of partial-spread crosser backtracking (round24 a21/a22, round23 controls, concurrent a23)

Date: 2026-12-27. Scratch-only audit: new files only under
`scratch/audit-backtrack-round25/` (273 KB, under 100 MB). No commits and no
tracked edits were made by this auditor.

## 1. Verdict

**No soundness defect, numeric discrepancy, mislabelled row, missing tuple, or
hidden capped/found row was found in the tracked round24 certificates or in the
completed scratch a23 certificate.**

Independent evidence:

- Geometry was regenerated from the F7 symplectic form; it equals `geom.txt`
  byte-for-byte in line content and ordering (and the a23 scratch copy).
- The round22 WLOG normalization was re-derived independently with explicit
  symplectic transvections and sympy: all stabilizer orders and candidate-set
  orbits match exactly (section 2).
- The C/D/N decomposition is exact in both directions under the stated
  partial-spread-trade assumptions; the C++ implements it correctly. The two
  early tests in `exactCoverN` are necessary conditions, the recursion uses the
  local remainder, `dmask` is zeroed, `foundP` includes line0, and the counters
  are as documented (sections 3–4).
- A new, independent single-thread C++ enumerator (`indep_enumerator.cpp`,
  `std::bitset`, geometry-derived tuples, no worker code copied) reproduces
  **all eight reported fields** (`crossers`, `nodes`, `leavesByK`,
  `completionsTried`, `Dleaves`, `exactCalls`, `exactNodes`, `found`) for
  12 selected tuples on each of a21, a22 and a23: 36/36 rows, zero mismatches.
  It also reproduces the fresh a24 positive control counts and exact P/N line
  lists, and three a20 fixed-binary regression rows (section 5).
- All aggregates for a21/a22 (and separately a23) were re-derived from raw
  per-tuple TSVs and match the summaries, stdout logs and README/REPORT tables.
  All 21 SHA256 entries in round24 `results_summary.json` match the files, as do
  the headline hashes. a23 raw/final/binary/source hashes match its summary
  (section 6).

Scope caveat: this is a computational/source audit, not a formal proof. The
full 16,807-row negatives were not independently re-enumerated from scratch in
this timebox; the independent enumerator covers 12 tuples per target (chosen
including the reported maximum, minimum and positive-control tuples plus five
seeded random tuples), while the full certificates are validated by complete
raw-row re-aggregation, invariants, source review, hashes and controls.

## 2. WLOG normalization and geometry

`normalization_check.py` rebuilt the 400 points (canonical nonzero F7^4
vectors) and 400 isotropic lines for
`bilin(x,y)=x0*y2-x2*y0+x1*y3-x3*y1`, without importing `common.py` or
`quotient.py`. Its 12,320-byte dump has SHA256
`2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`, identical
to tracked `geom.txt`, a23 `geom.txt`, and regenerated output. Independent
checks: 400 points, 400 lines of 8 points, 8 lines per point, any two lines
meet in at most one point, all listed lines isotropic.

Concrete ordering (independently confirmed, matching round23/24 text):

- `line0 = [0,1,2,3,4,5,6,7]`.
- `line1 = [0,57,58,59,60,61,62,63]`, meets line0 only at point 0.
- `line13 = [1,13,20,27,34,41,48,55]`, meets line0 only at point 1.
- `line19 = [2,355,363,371,372,380,388,396]`, meets line0 only at point 2.
- Lines 1,13,19 are pairwise skew.
- Pencils through line0 points (excluding line0): point0 1..7, point1 8..14,
  point2 15..21, point3 22..28, point4 29..35, point5 36..42, point6 43..49,
  point7 50..56.

Normalization chain (`normalization_check_result.json`, `normalization_check.log`,
sympy 1.14.0; 138.6 s):

| fixed set | group/stabilizer order | relevant orbit | check |
|---|---:|---|---|
| G = &lt;5 symplectic transvections&gt; | 138,297,600 | lines: 400 = all | transitive on lines |
| stab(line0) | 345,744 | ordered intersecting line pairs: 22,400 = 400·56 | transitive on (line0, any crosser) |
| K1 = stab(line0,line1) | 6,174 | K1 orbit of line13 = 49 = candidate set C1 | equal sets, so transitive on second crosser |
| K2 = stab(line0,line1,line13) | 126 | K2 orbit of line19 = 42 = candidate set C2 | equal sets, so transitive on third crosser |
| stab(line0,line1,line13,line19) | 3 | residual symmetry not used | — |

Each transvection was checked to preserve bilin on a basis and permute the 400
lines. Generators were chosen independently by ordered-pair orbit growth (5
selected, orbit 22,400). Candidate sets were derived only from incidence:
C1 = lines meeting line0 at a point other than 0 and skew to line1 (49 lines);
C2 = lines meeting line0 at a point other than 0,1 and skew to lines 1 and 13
(42 lines). This reproduces round22's recorded numbers exactly and confirms
the geometric claims of round23/24.

**Derivation for any a≥8.** Let (P,N) be a partial-spread trade: P,N are
pairwise-skew line sets of size a with equal point-incidence vectors and
P∩N=∅. Map the unique P-line through a chosen point to line0 (G is transitive
on lines). Since P covers all 8 points of line0 exactly once, equal incidence
and N being a partial spread force exactly 8 N-lines through the 8 distinct
points of line0, one at each point. Ordered-pair transitivity maps the crossing
at point 0 to line1. Given line0 and line1 fixed, incidence/GQ axioms leave
exactly C1 as possibilities for a second crossing; K1 is transitive on C1, so
map it to line13. With line0,line1,line13 fixed, a third crossing has exactly
C2 possibilities; K2 is transitive on C2, so map it to line19. The stabilizer
of the three fixed crossings is free to act on the rest; no further normalization
is needed. Thus `P0=line0`, `N∋{1,13,19}` crossing at points 0,1,2 is WLOG, and
the remaining five crossers range over all 7 choices at each of points 3..7:
7^5 = 16,807. The Python audit checked all 16,807 tuples: each is pairwise skew,
meets line0 at the intended eight points, and agrees with the mixed-radix
index formula. This proves normalization for trades with disjoint sides; see
warning W1 for the disjointness assumption.

## 3. General-a decomposition and completeness

Fix a normalized crosser tuple. Let Z0 be the 56 off-line0 points of the eight
crossers (`|Z0|=8·7`; pairwise skew so distinct).

**Forward direction.** A normalized trade of size a with disjoint sides has:

- P = {line0} ∪ (a−1 other lines skew to line0 and mutually skew).
- N = eight crossers covering line0∪Z0 plus NN=a−8 extra lines, each skew to
  line0 and every crosser, and pairwise skew.

Define for P-candidates `r(l)=|points(l)∩Z0|`.

1. **C = P-lines with r>0.** Z0 is covered once by N (crossers only). Equal
   incidence and P partial-spread force each Z0 point to lie on exactly one P
   line, which has r>0. Thus C is exactly the positive-r P-lines, covers Z0
   once, is pairwise skew, and k=|C|≤a−1. `NC = points(C)\Z0` is disjoint from
   Z0 and line0 and has size 8k−56. (Since C⊂P\{line0}, k≤a−1; pruning at
   k≥a−1 is sound.)
2. **D = remaining non-line0 P lines.** These have r=0 and are skew to line0.
   A line skew to line0 meets Z0 iff it meets some crosser, so r=0 is exactly
   `C12 = skew(line0) ∩ ⋂_{c crossers} skew(c)`. D has d=a−1−k lines, is
   pairwise skew, is disjoint from NC (and automatically from Z0 and line0),
   and covers R=points(D), |R|=8d. C∩D=∅ automatically (C has r>0, D is C12).
3. **Z1=NC∪R.** Disjointness gives |Z1|=(8k−56)+8d=8(a−1)−56=8(a−8)=8NN.
4. **N_extra exact cover.** The NN non-crosser N-lines are in C12. They cannot
   be line0, a crosser or a positive-r P line (all excluded by being C12), and
   P∩N=∅ excludes D lines. Equal incidence at their points, after removing
   line0∪Z0 already covered by both crosser sets, forces every N_extra line to
   lie entirely in Z1. NN pairwise-skew lines cover 8NN points = |Z1|, so
   N_extra exists iff Z1 is partitioned by NN pairwise-skew C12\D lines.

**Converse.** Given C,D,N_extra satisfying these conditions:
P={line0}∪C∪D has 1+k+d=a distinct lines; line0 and C and D are mutually
point-disjoint (C,D pairwise skew; C lines skew line0; D in C12 skew line0;
D avoids NC while C12 avoids Z0; C positive-r cannot be in C12). So P is a
partial spread covering line0∪Z0∪NC∪R. N=crossers∪N_extra has 8+NN=a lines;
crossers cover line0∪Z0; N_extra lines are in C12 (skew to line0/crossers),
avoid D, and partition Z1=NC∪R, so they are pairwise skew and N is a partial
spread covering the same point set. P∩N=∅ by construction. Hence accepted
configurations are exactly normalized partial-spread trades of size a.

**Specialization.** a20: NN12; a21: NN13, Z1=104, leaves k≤20 (k20 is d=0);
a22: NN14, Z1=112, leaves k≤21 (k21 d=0); a23: NN15, Z1=120, leaves k≤22
(k22 d=0); a24 control: NN16, Z1=128, leaves k≤23.

## 4. C++ source audit (`pback_general.cpp`; scratch a23 variant)

Read the full 407-line tracked source (and the a23 diff/source). Findings:

- **Geometry/incidence.** `adj[a]` is union of other lines through points of a
  (56 lines); `skew[a]=~(adj[a]&fullLines)` with self cleared (343 lines). Z0
  is OR of crosser point masks minus line0 points; asserts give 56. `C12` is
  intersection of skew(line0) with skew of all crossers; `c12list` and r=0
  list are asserted equal. Positive-r columns `cols[i]` index local 56-bit
  coverage; candidate order is increasing line id.
- **C DFS.** `dfs(covered,forbid,k)` counts every call as a node, then tests
  full Z0 cover and depth cutoff k≥a−1. It chooses the first uncovered Z0 point
  with minimum count of non-forbidden candidate lines, breaks ties by lowest
  index (and early-breaks at count1), then branches in increasing line id.
  `allowed(l)` is correctly membership in the forbid line-id set, not
  adjacency intersection. Selecting l adds `adj[l]` to forbid and `cov[l]` to
  covered. Sound and complete for pairwise-skew covers of Z0. Pruning at
  k≥a−1 cannot remove a trade leaf because C⊂P\{line0}. No leaf with k>a−1 is
  reachable (observed max k=a−1); the `k>TARGET-1` guard in `completeLeaf` is
  a harmless extra safety check.
- **NC and D.** `nc` is OR of chosen C line masks minus Z0 and line0; the
  population assert `8k−56` holds. For d>0, allowed D list is C12 lines with
  empty intersection with NC. Increasing-index `dfsD` starts from `dmask` zero
  and forbids adjacency of chosen D lines; distinctness from index order and
  pairwise skew from forbid are correct. `dlines` is set on entry and cleared
  after recursion. At a D leaf `Z1=nc|rmask` is asserted to have 8NN bits.
- **`exactCoverN` early rejects are sound necessary conditions.** Z1 has 8NN
  points. Candidates are distinct C12\D lines fully contained in Z1. (i) With
  fewer than NN candidates, NN distinct lines (each only 8 points) cannot
  partition 8NN points: reject. (ii) If a point p∈Z1 lies on no candidate line,
  no candidate subset can cover p: reject. These are necessary for any exact
  cover; rejecting cannot hide a valid N_extra. They are not claimed sufficient;
  passed calls enter the complete exact-cover recursion.
- **Recursion fixed and correct.** `Rec::dfs(int depth,const BS* rem)` receives
  the address of local `rem2=*rem & ~Lmask[l]`; it does not reuse original Z1.
  Base: empty remainder succeeds iff depth==NN; nonempty at depth≥NN fails.
  Otherwise it expands (counting an `exactNodes` expansion), chooses the first
  remainder point with minimum count of in-candidate lines contained in the
  current remainder, fails on zero count, and branches over all pencil lines
  through it that are candidates and subsets of remainder. Removing l's 8
  points guarantees later lines are point-disjoint from earlier ones (hence
  pairwise skew) and cannot repeat; all chosen lines cover the remainder
  exactly. `outN` is set on success from chosen lines. No missing branch.
- **`dmask`/`dlines` zeroing.** `dmask.zero()` is present immediately before
  `dfsD`; local `dlines`, `rd`, `outN` are zeroed. Deterministic counts across
  threads and exact match to independent Dleaf counts confirm the round23 bug
  is fixed.
- **`foundP` includes line0.** `foundP[k]=0` in the d=0 branch and
  `foundP[k+d]=0` in the d>0 branch; k+d=a−1 in the latter. 24 slots emitted for
  TARGET24. Independent enumerator output matches the tracked control P and N
  lists exactly, with P ending in line0. a21–a23 had no FOUND, so this output
  path is not part of those negatives.
- **Counters.** `nodes` includes root, pruning calls and complete-cover calls.
  `leavesByK[k]++` on every complete Z0 cover; `completionsTried++` matches
  total leaves when leafCap=0; roots passed `ncap=lcap=ecap=0`. `Dleaves`
  counts depth-d leaves only. `nExactCalls` increments only after both early
  tests pass; therefore invocations = leaves[k=a−1] + Dleaves, with
  exactCalls≤invocations. `exactNodes` counts only expanding nonterminal Rec
  calls. For negative runs found stays false, so no leaf/traversal truncation.
- **OpenMP/indexing.** Geometry, crossList and adjacency are read-only after
  load. Each iteration has a stack-local `Solver`; results go to distinct
  `res[ti-start]`; `static thread_local inCand` is per thread and memset on each
  call. Progress/Found writes happen inside the single `omp critical`; global
  totals are reduced sequentially after the parallel loop. Iteration variable
  `ti` is private in OpenMP; `res` indexing is correct. No data race or
  indexing error found. `nthreads=omp_get_max_threads()` reports actual threads.
- **Overflow.** Per-tuple maxima observed are 2,983,765 nodes (a23 idx9219) and
  per-target totals up to 16,191,092,792 nodes, 67,606,812 Dleaves,
  70,660,296 invocations. Counters are 64-bit (`long long`/`unsigned long long`);
  line/point indices are ints below 400; 56-bit `covered` shifts are within
  64 bits. No overflow found.
- **Output labels.** Raw TSV is completion-order; finalizer sorts idx and adds
  homogeneous source string. Raw and final compared field-by-field for all rows;
  a21/a22/a23 source strings and mode/TARGET/NN values match. No mislabel found.

Minor warning only: the unused local `cm` and inherited one-line fprintf
warnings in the a23 compile log are harmless style warnings. The tracked binary
contains the hardcoded round24 scratch geometry path (see W5).

## 5. Independent enumerator and reproduction

`indep_enumerator.cpp` was written from the geometry/decomposition, using
`std::bitset<400>` for point and line sets rather than the worker's 7-word
bitsets. Tuple order is derived from the geometry's pencils, not hardcoded.
It is single-threaded and computes all full counts (no caps). Search-order ties
follow the documented strategy so counters are comparable; the code does not
include, link or copy `pback_general.cpp`.

**Controls.**

| test | independent result | comparison |
|---|---|---|
| a24 idx7890 positive control | nodes 45,617; k20:4,k21:14,k22:47,k23:75; tried140; Dleaves8,593; exactCalls1; exactNodes16; found1 | equal to fresh tracked control row and round23 reference; P and N line lists equal exactly, including P line0 |
| a20 idx4, idx7, idx7890 (fixed binary) | nodes 826,857 / 820,512 / 808,803; Dleaves 7 / 7 / 588; leaves and all fields as tracked | equal to tracked round23 `progress_final.tsv` rows 4,7,7890; confirms dmask-fixed D counts and exact recursion not involved |
| a23 idx0, idx7890 benchmarks | idx0 nodes 1,057,134, leaves k19:3,k20:20,k21:112,k22:281, D756; idx7890 nodes 1,005,314, leaves k18:26,k19:108,k20:366,k21:920,k22:1802, D231,106 | equal to scratch `bench_a23_idx0.tsv` / `bench_a23_idx7890.tsv` and final rows |

**Main sample.** Fixed indices {0,4,7,6278,6320,7890,9219} (includes reported
round24 max nodes idx9219, min idx6320, control/hint idx7890, and dmask-affected
idx4/7) plus five from `random.Random(20261227).sample(range(16807),5)` =
{4079, 2264, 12042, 3917, 7323}. All eight fields named in section 1 were
compared programmatically (`compare_rows.py` → `independent_row_comparison.json`):
**a21 12/12, a22 12/12, a23 12/12 rows identical, zero mismatches.** All
sampled rows had exactCalls=exactNodes=found=0. Selected counts:

| idx | a21 nodes; leaves; Dleaves | a22 nodes; leaves; Dleaves | a23 nodes; leaves; Dleaves |
|---:|---|---|---|
| 0 | 927,404; k19:3,k20:20; 12 | 994,707; k19:3,k20:20,k21:112; 118 | 1,057,134; k19:3,k20:20,k21:112,k22:281; 756 |
| 4 | 893,755; k18:1,k19:2,k20:8; 25 | 956,165; k18:1,k19:2,k20:8,k21:45; 69 | 1,013,465; k18:1,k19:2,k20:8,k21:45,k22:194; 289 |
| 7 | 887,628; k18:1,k19:2,k20:8; 25 | 950,327; k18:1,k19:2,k20:8,k21:45; 69 | 1,008,144; k18:1,k19:2,k20:8,k21:45,k22:194; 289 |
| 6278 | 794,153; k19:3,k20:20; 12 | 855,048; k19:3,k20:20,k21:112; 118 | 912,127; k19:3,k20:20,k21:112,k22:281; 756 |
| 6320 (min) | 789,639; k20:5; 0 | 844,862; k20:5,k21:22; 21 | 895,789; k20:5,k21:22,k22:71; 112 |
| 7890 (control) | 877,895; k18:26,k19:108,k20:366; 7,618 | 943,753; k18:26,k19:108,k20:366,k21:920; 51,960 | 1,005,314; k18:26,k19:108,k20:366,k21:920,k22:1802; 231,106 |
| 9219 (max) | 1,854,350; none; 0 | 2,321,980; none; 0 | 2,983,765; none; 0 |
| 4079 random | 864,809; k18:1,k19:2,k20:8; 25 | 925,822; k18:1,k19:2,k20:8,k21:45; 69 | 982,052; k18:1,k19:2,k20:8,k21:45,k22:194; 289 |
| 2264 random | 870,698; k19:1,k20:13; 4 | 931,794; k19:1,k20:13,k21:73; 67 | 987,938; k19:1,k20:13,k21:73,k22:240; 447 |
| 12042 random | 834,468; k20:5; 0 | 892,715; k20:5,k21:22; 21 | 946,117; k20:5,k21:22,k22:71; 112 |
| 3917 random | 815,717; k19:8,k20:10; 52 | 872,298; k19:8,k20:10,k21:32; 160 | 924,413; k19:8,k20:10,k21:32,k22:112; 304 |
| 7323 random | 825,944; k19:8,k20:10; 52 | 883,112; k19:8,k20:10,k21:32; 160 | 935,572; k19:8,k20:10,k21:32,k22:112; 304 |

`completionsTried` equals the sum of leaves on every row; invocations equal
leaves[k=a−1]+Dleaves. Raw outputs are in `indep_a21_rows.tsv`,
`indep_a22_rows.tsv`, `indep_a23_rows.tsv`; noEarly runs in
`indep_a21_noearly.tsv`, `indep_a22_noearly.tsv`.

**Empirical early-reject bypass (sample only).** The independent enumerator's
`--noearly` mode deliberately sends invocations rejected by the early tests
into the full exact-cover recursion. On the 12 sampled tuples: a21 had 8,298
such rejected invocations, 8,904 expansion nodes and 0 solutions; a22 had 54,292
rejected invocations, 58,295 expansion nodes and 0 solutions. This is consistent
with the mathematical necessity proof and is not a substitute for it.

**What was not rerun.** No full independent 16,807-row run was performed. The
independent enumerator reproduces 36 target rows plus controls; the full
tracked/scratch certificates' completeness is established by source inspection,
per-row invariants, raw-to-summary aggregation, determinism samples and hashes.
No formal verifier or DRAT/LRAT proof was produced by round24 or by this audit.

## 6. Independent certificate, hash and aggregate audit

`audit_assets.py` regenerated geometry and re-aggregated every raw row without
importing worker code. Results (`audit_assets_report.json`):

| quantity | a21 tracked | a22 tracked | a23 scratch (addendum) |
|---|---:|---:|---:|
| rows / missing | 16,807 / 0 | 16,807 / 0 | 16,807 / 0 |
| C-DFS nodes | 14,270,914,021 | 15,270,782,727 | 16,191,092,792 |
| leaves k16 / k18 / k19 / k20 / k21 / k22 | 126 / 8,820 / 45,360 / 215,712 / — / — | 126 / 8,820 / 45,360 / 215,712 / 1,075,788 / — | 126 / 8,820 / 45,360 / 215,712 / 1,075,788 / 3,053,484 |
| total leaves = completionsTried | 270,018 | 1,345,806 | 4,399,290 |
| Dleaves | 2,050,902 | 14,218,344 | 67,606,812 |
| exactCoverN invocations = d0 leaves + Dleaves | 2,266,614 | 15,294,132 | 70,660,296 |
| exactCalls / exactNodes | 0 / 0 | 0 / 0 | 0 / 0 |
| capped / found | 0 / 0 | 0 / 0 | 0 / 0 |
| rows with leaves | 11,046 | 16,758 | 16,806 |
| rows with any k&lt;a−1 leaf = rows with Dleaves | 6,342 | 11,046 | 16,758 |
| max nodes tuple | 1,854,350 @9219 | 2,321,980 @9219 | 2,983,765 @9219 |
| min nodes tuple | 789,639 @6320 | 844,862 @6320 | 895,789 @6320 |

For a23, 48 rows have only k22 leaves and 1 row (idx9219) has no leaf; all
k≤21 leaf counts equal a22 exactly. Every a21/a22/a23 raw row equals its final
row field-by-field (empty leaf field formatting normalized); final files are
sorted idx 0..16806 with the correct homogeneous source string. Every
`capped`, `found`, `exactCalls`, `exactNodes` field is 0; every
`completionsTried` equals the row leaf sum; all leaf k are in valid range; all
crossers equal the mixed-radix tuple. Independent aggregates equal
`results_summary_a21.json`, `results_summary_a22.json`,
`results_summary_a23.json`, the stdout log totals, README/REPORT headline
numbers, and combined-summary totals. a23 stdout: elapsed 581.982 s, threads
16. a21/a22 stdout elapsed 1008.82 s / 892.773 s, threads 16.

**SHA256.** All 21 artifact entries in tracked `results_summary.json` match
their files (`hash_mismatch={}`), including regression/determinism files;
`audit_report.json` matches the hash recorded in the combined summary. Headline
values independently recomputed:

- `pback_general.cpp` tracked: `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`
- `pback_general.exe` tracked: `18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966`
- `progress_a21.tsv` raw: `519c977f0848f4054c04e6027229306d318111dbdac498d8c6566cdc43e9a787`
- `progress_final.tsv` a21: `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2`
- `progress_a22.tsv` raw: `a91c54b8f79ac29390704bd258e0d7033cd70edb3d8828fc84e289561829f147`
- `progress_a22_final.tsv` a22: `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736`

The tracked round23 `progress_final.tsv` was independently re-parsed: 16,807
rows, leaves exactly {k16:126, k18:8,820, k19:45,360}, confirming the a20
cross-target structure. Determinism files (single-thread reruns of idx0..11 and
7890) equal the 16-thread raw rows for a21/a22 in every field (26/26 row
comparisons, zero mismatches). Only `control24_progress.tsv.FOUND.json` exists
in the tracked round24 directory, and only the equivalent control FOUND exists
in scratch a23; no a21/a22/a23 FOUND certificate exists.

**Positive control certificate independently verified** from regenerated lines:
P,N sizes [24,24], distinct line sets, disjoint sides, pairwise skew within each
side, equal point incidence with histogram {0:208,1:192}, P contains line0 and
all other P lines skew line0, crossings of N with line0 exactly
(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7). The certificate P has
24 lines ending in line0. It is a positive control only, not a new trade.

## 7. Concurrent a23 scratch audit addendum

While this audit ran, another worker produced `scratch/partial-a23-round25/`
(gitignored, not tracked). It is complete and was audited separately
(`audit_a23.py` → `audit_a23_report.json`), without modifying its files:

- Source `pback_general.cpp` SHA256
  `a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4`;
  exe `e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee`.
  `pback_general_round24_ref.cpp` is byte-identical to tracked round24 source
  (hash above). Diff from reference changes only comments, geometry path, the
  `a23` mode dispatch (TARGET23/NN15), and the unknown-mode message; no search
  logic change. Compile warnings are style/unused only.
- The raw `progress_a23.tsv` SHA256
  `ca2316bba15681772c5fefec000f9d2698ee56a7191b8248e5b08c93e0962c0a`; final
  `progress_final.tsv` SHA256
  `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9`.
  Both hashes equal the summary. Raw and final rows equal field-by-field, all
  16,807 indices present/sorted, source label correct, no capped/found.
- Independent re-aggregation in section 6 equals `results_summary_a23.json` and
  `run_a23.log` exactly. `geom.txt` hash equals regenerated/tracked geometry.
  Only control24 FOUND exists.
- Independent enumerator reproduced 12/12 sampled a23 rows exactly (section 5);
  idx0 and idx7890 also equal scratch benchmark rows. a23 noEarly bypass was not
  run; the early checks are the same sound tests, and full tracked rows report
  exactCalls=0/exactNodes=0.

Thus the scratch evidence supports: no normalized partial-spread trade with
a=23 (under the same disjoint-side partial-spread definition and normalization
as round24). Combined with round24's a21/a22 negatives and prior tracked
a≤20 chain (round23 a20 was only recounted here from its final certificate, not
rerun), the conditional lower bound becomes a≥24, with the independent a24
positive control showing a=24 exists. This addendum is scratch-only and does not
alter any tracked round24 statement; its "a23 still open" wording was accurate
at round24 publication.

## 8. Discrepancies, warnings and limits

No numerical or logical discrepancy was found. The following scope/interpretation
warnings should accompany any citation:

- **W1 — disjoint sides.** Round22/24's definition/model includes `P_l+N_l≤1`;
  the C++ constructs P∩N=∅. If a broader "trade" allowed common lines, the solver
  does not enumerate those directly. Deleting P∩N from both sides gives a
  disjoint-support trade of smaller size with equal incidence, so a minimal
  counterexample has disjoint sides; the global bound then also depends on the
  prior exclusions for all smaller sizes, which this audit did not reprove.
- **W2 — computational, not formal.** There is no DRAT/LRAT/Lean certificate.
  The negative is a finite exhaustive computation whose trust rests on the
  source audit, the validated C++/independent agreement on controls+samples,
  raw per-row certificates, invariant/aggregate reconstruction and hashes. We
  did not independently recompile the tracked binary byte-for-byte nor
  disassemble it; SHA256 confirms the audited source/exe/files match reported
  hashes.
- **W3 — positive control counts are first-hit truncated.** `completeLeaf` and
  `dfs` return immediately once `found` is true, so the a24 control's 45,617
  nodes/140 leaves/8,593 Dleaves are counts up to first solution, not exhaustive
  totals. This does not affect a21–a23 negatives because `found` is always false
  there; the independent enumerator with same first-hit behavior matched all
  control counters and the solution.
- **W4 — counter names.** `exactCalls=0` does not mean `exactCoverN` was never
  invoked; it means zero invocations passed both early necessary tests and
  entered the Rec engine. Invocations are millions (2,266,614 / 15,294,132 /
  70,660,296) and equal d0 leaves + Dleaves. `exactNodes` counts only expanding
  nonterminal Rec calls. README wording is consistent when read this way.
- **W5 — hardcoded geometry path/provenance.** Tracked source/exe loads
  `scratch/partial-general-round24/geom.txt`; a23 loads its own scratch path.
  Reproduction requires those scratch directory names and repo-root cwd.
  `geom.txt` is not among the 21 artifact hashes in the combined summary, but
  tracked, a23 and independently regenerated geometry all have the same SHA256,
  so this is a low-risk provenance gap, not a numerical issue.
- **W6 — bounded independent reproduction.** Only sampled tuples were
  independently enumerated; the complete 16,807-row claims rest on the
  inspected implementation and tracked/scratch rows. The a20 regression was
  checked on three rows independently (plus tracked determinism/regression
  rows); a≤19 is outside this audit.
- **W7 — scratch status.** The a23 certificate lives only under gitignored
  scratch at audit time. All a21/a22/a23 lower-bound statements are conditional
  on the round22 normalization/definition and on the prior a≤20 chain; no claim
  is made about non-partial trades or other geometries.

## 9. Audit artifacts

All under `scratch/audit-backtrack-round25/`:

- `indep_enumerator.cpp` / `.exe`, `indep_a21_rows.tsv`,
  `indep_a22_rows.tsv`, `indep_a23_rows.tsv`, `indep_a21_noearly.tsv`,
  `indep_a22_noearly.tsv`, `indep_a24_control.tsv`, `indep_a20_controls.tsv`.
- `audit_assets.py` → `audit_assets_report.json`; `audit_a23.py` →
  `audit_a23_report.json`; `compare_rows.py` → `independent_row_comparison.json`.
- `normalization_check.py` → `normalization_check_result.json`,
  `normalization_check.log`.
- `geom_regenerated.txt`, `README.md`, this `REPORT.md`.

Final verdict: independently checked evidence is consistent; useful as a strong
computational capstone certificate conditional on the scope above, not as a
formal proof and not as an unconditional classification beyond the stated
normalized partial-spread trade problem.
