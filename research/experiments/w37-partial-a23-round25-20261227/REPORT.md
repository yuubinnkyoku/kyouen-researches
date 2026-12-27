# task-113 REPORT — partial-a23-round25

Scope: NEW gitignored scratch only (`scratch/partial-a23-round25/`, about 4.0 MB).
No commits, no tracked edits. Tracked round24 experiment files (`README.md`,
`REPORT.md`, `pback_general.cpp`, summaries, reference progress files) and tracked
round23 reference certificates were read only. All round25 runs and deliverables are
in this scratch directory. **The a=23 target completed in full as one homogeneous
run of a single fully fixed binary; the result is not partial or timeboxed.**

## 1. Headline

1. **Partial-spread trade a=23 is exhaustively INFEASIBLE under the rigorous round22
   WLOG normalization** (`P0=line0`; `N` contains `1,13,19` crossing line0 at points
   0,1,2). One homogeneous run of `pback_general.exe` (mode `a23`, TARGET=23, NN=15)
   covered all 16,807/16,807 crosser tuples: `found=0`, `capped=0`, `missing=[]`,
   `exactCalls=0`.
2. Final aggregates (re-derived from raw per-tuple TSV by `finalize_results.py`;
   stdout log independently matched by `audit_round25.py`):

   | quantity | a=23 (NN=15), this task |
   |---|---:|
   | tuples completed / expected | 16,807 / 16,807 |
   | threads | 16 |
   | wall elapsed | 581.982 s (about 9.70 min) |
   | C-side DFS nodes | 16,191,092,792 |
   | C leaves k=16 | 126 |
   | C leaves k=18 | 8,820 |
   | C leaves k=19 | 45,360 |
   | C leaves k=20 | 215,712 |
   | C leaves k=21 | 1,075,788 |
   | C leaves k=22 | 3,053,484 |
   | total C leaves = completionsTried | 4,399,290 |
   | D-enumeration leaves (Dleaves) | 67,606,812 |
   | exactCoverN invocations (k22 d=0 leaves + Dleaves) | 70,660,296 |
   | exactCalls (passed early checks, entered recursion) | 0 |
   | exactNodes (recursion nodes) | 0 |
   | tuples capped | 0 |
   | FOUND | 0 |
   | rows_with_leaves | 16,806 |
   | rows with a leaf k<=21 (D path eligible) | 16,758 |
   | rows_with_Dleaves | 16,758 |
   | rows with only new k22 leaves | 48 |
   | rows with no leaf at all | 1 |
   | max nodes tuple | 2,983,765 at idx 9219 |
   | min nodes tuple | 895,789 at idx 6320 |
   | raw progress SHA256 | `ca2316bba15681772c5fefec000f9d2698ee56a7191b8248e5b08c93e0962c0a` |
   | final certificate SHA256 | `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9` |

   For context only (tracked round24 reference, **not** recomputed here): a21 elapsed
   1,008.82 s, nodes 14,270,914,021, leaves 270,018, Dleaves 2,050,902; a22 elapsed
   892.773 s, nodes 15,270,782,727, leaves 1,345,806, Dleaves 14,218,344; both
   exactCalls 0. Round25 a23 extends the structure with the new k=22 d=0 leaf size
   and the resulting larger D enumeration (REPORT §6).

3. **No FOUND certificate exists for a23.** The only `*.FOUND.json` in the directory
   is the fresh a24 positive control. There is no capped tuple and no missing tuple.
4. **Fresh positive control on the same round25 binary**, mode `a24`
   (TARGET=24, NN=16), tuple index 7,890: **FOUND** a valid 24-line partial-spread
   trade; counts identical to tracked round23/round24; independently verified with
   `common.verify` (REPORT §7).
5. **Regressions on unused modes of the same binary**: `a20` matches tracked round23
   `progress_final.tsv` on 13 sampled rows `0..11,7890`; `a21` and `a22` each match
   tracked round24's final certificates on the same 13 rows; all found0/capped0
   (REPORT §8).
6. **Independent audit** (`audit_round25.py` -> `audit_report.json`, `"ok": true`)
   rechecked geometry, all tuples, control, regressions, raw-vs-final progress, log
   vs summary totals, single-thread determinism, cross-target structure, and FOUND
   inventory (REPORT §6).
7. The exact-cover recursion was **never entered** in the main run (`exactCalls=0`);
   every one of the 70,660,296 exactCoverN invocations was rejected by the sound
   elementary necessary checks of §3. The a23 negative therefore rests on the
   exhaustive C/D enumeration plus those checks, not on the deeper recursion, which
   is positively exercised by the a24 control (`exactCalls=1`, `exactNodes=16`, FOUND).

## 2. Verified geometry and normalization

`geom.txt` is a copy of tracked round24's dump of `common.get_geom()` (canonical
`quotient.geometry(7)` ordering, same as round23/round24). The audit compared all
400x8 entries with independent `common.get_geom()`: equal. Explicit checks (also
verified in rounds 23/24, re-run here by `audit_round25.py`):

- `lines[0] = (0,1,2,3,4,5,6,7)`; `lines[1]` meets line0 at `{0}`, `lines[13]` at
  `{1}`, `lines[19]` at `{2}`; lines 1,13,19 are pairwise skew.
- Pencils through line0 points (non-zero lines):
  point0: 1..7; point1: 8..14; point2: 15..21; point3: 22..28; point4: 29..35;
  point5: 36..42; point6: 43..49; point7: 50..56.
- After fixing lines 1,13,19, the remaining five crossers are one of 7 choices at
  each of points 3..7: `(22..28, 29..35, 36..42, 43..49, 50..56)`, total
  `7^5 = 16,807`. Tuple order is mixed radix base 7:
  `idx = ((((p3)*7+p4)*7+p5)*7+p6)*7+p7`, crossers
  `[1,13,19, 22+p3, 29+p4, 36+p5, 43+p6, 50+p7]`.
- `audit_round25.py` independently decoded all 16,807 indices and verified for every
  tuple: each of the 8 lines meets line0 in exactly the intended point 0..7, and all
  28 pairs of crossers are skew. `loadGeom`/`setup` in C++ additionally assert the
  geometry counts (`adj=56`, `skew=343`, `|Z0|=56`, `ncol` bounds, `nr0==nc12`).
- The tracked a24 hint is tuple index 7,890 (crossers `[1,13,19,25,31,36,43,51]`).
  The crosser loop in `loadGeom` is `for a=22..28`, `b=29..35`, `c=36..42`,
  `d=43..49`, `e=50..56` **inclusive of line 56**; `assert(nTuples==16807)` passes.
- The round22 normalization/WLOG argument (stabilizer chain of G, order
  138,297,600) is size-independent for a>=8; any normalized partial-spread trade must
  appear in exactly this tuple set. That tracked derivation is used as given and not
  reproved here; it remains a computational input to the conditional conclusion.

## 3. General-a decomposition, a=23 specialization and completeness

Round24's general-`a` decomposition (`TARGET=a`, `NN=a-8`) is inherited verbatim in
logic; round25 only adds the `a23` mode. Summary of the proof and its a=23 values:

Fix a tuple of 8 N-crossers. Let Z0 be the 56 points on the crossers off line0
(eight crossers pairwise skew, 8x7=56 distinct points). A normalized trade has:

- P side: line0 plus `a-1` lines skew to line0, pairwise skew.
- N side: the 8 crossers (covering line0 u Z0) plus `NN=a-8` N-extra lines, each skew
  to line0 and all 8 crossers.

For a P-candidate line l (skew to line0) define `r(l)=|points(l) cap Z0|`.

1. **C = positive-r P lines.** Every Z0 point is covered by exactly one P line (P is
   a partial spread and covers Z0); that line has r>0. Hence C is exactly the set of
   P lines with r>0. C covers Z0 exactly once, is pairwise skew (subset of P), and
   consists of candidates skew to line0. `k=|C|`. The C++ DFS enumerates all pairwise
   skew covers of Z0: choose an uncovered Z0 point, branch over positive-r candidate
   lines through it, forbid all lines adjacent to already chosen ones
   (`!forbid.test(l)` membership), mark all Z0 points of l. NC := points(C)\Z0 has
   size `8k-56` (C's k lines have 8k point incidences, 56 on Z0, none on line0).
2. **D = r=0 P lines.** The remaining P lines are skew to line0 and hit no crosser,
   i.e. lie in `C12 = skew(line0) cap (cap skew(crossers))`. There are `d=a-1-k` of
   them (for a valid trade `0<=k<=a-1`, so `d>=0`). Any valid D is a pairwise-skew
   d-subset of C12 point-disjoint from NC (C12 lines cannot meet Z0 or line0; their
   only possible intersection with points(C)=Z0 u NC is at NC). C++ builds the
   allowed list `C12 lines with Lmask[l] cap NC = empty`, then enumerates increasing
   d-subsets with adjacency-forbid `nf = forbid | adj[l]`. At a D leaf `R=points(D)`
   has size `8d` (D pairwise skew, disjoint NC); `dlines` records the selected D line
   bitset.
3. **N_extra exact cover of Z1.** Every N-extra line is skew to line0 and all
   crossers, so lies in C12. It shares no line with P: crossers meet line0 so are not
   in C12; C lines meet crossers so are not in C12; D lines are explicitly excluded;
   line0 is not in C12. Every N-extra point must be covered by P as well (equal
   incidence of P and N), and may not lie on line0 or Z0 (N already covers those via
   crossers, and N is a partial spread). P's covered point set is
   `line0 u Z0 u NC u R`; subtracting `line0 u Z0` leaves exactly
   `Z1 := NC u R`, so every N-extra line is fully contained in Z1. Conversely all Z1
   points need coverage by N: crossers cover only line0 u Z0; therefore the NN
   N-extra lines must partition Z1. Sizes:
   `|NC|+|R| = (8k-56)+8d = 8(a-1)-56 = 8(a-8)=8*NN` because D is disjoint from NC.
   NN lines x8 points =8NN points, so N_extra exists iff Z1 is exactly partitioned by
   NN pairwise-skew lines from C12\D.
   `exactCoverN(Z1,Dlines)` builds candidates = C12 lines not in D whose full point
   mask is a subset of Z1. It first applies two **sound necessary conditions**:
   (i) `nc < NN` => impossible (fewer than NN candidate lines cannot cover 8NN
   points); (ii) if any point p in Z1 has no candidate line containing it =>
   impossible. Only if both pass does it increment `nExactCalls` and run the MRV
   recursion: choose an uncovered point with fewest candidates contained in the
   current local remainder, branch on each such line, remove its 8 points
   (`rem2 = *rem & ~Lmask[l]`), recurse on `&rem2`; success iff remainder empty at
   depth NN. Pairwise skew is enforced by removing selected line points; all candidates
   are C12 and not D, so selected lines are pairwise skew, skew to line0/crossers,
   and distinct from P lines. `outN` records the chosen NN lines.
4. **Converse / exactness.** Given C,D,N_extra:
   - `P={line0} u C u D` has `1+k+d = a` distinct lines; line0 skew to all C u D; C
     pairwise skew; D pairwise skew; D vs C share no point (D avoids NC and C12 avoids
     line0/Z0), so P is a partial spread of size a covering line0 u Z0 u NC u R.
   - `N=crossers u N_extra` has 8+NN=a distinct lines; crossers pairwise skew covering
     line0 u Z0; N_extra C12 lines exclude D and partition Z1=NC u R (hence pairwise
     skew and skew to crossers/line0), so N is a partial spread of size a covering
     line0 u Z0 u Z1 = the same point set.
   - P cap N = empty by construction. Thus accepted configurations are exactly
     normalized partial-spread trades of size a, and the C++ enumeration is
     exhaustive.

**a=23 specialization.** TARGET=23, NN=15. `Z1` has size `8*15=120`; every D leaf
and the d=0 direct path assert `Z1.popcount()==8*NN`. Allowed leaf sizes are k<=22:
k=22 leaves use d=0 and call `exactCoverN(NC,empty D)` directly on NC of size
`8*22-56=120=8*15`; k<22 leaves enumerate `d=22-k` D lines and test Z1 of size 120
by 15 N-extra lines. The C DFS pruning `if(k>=TARGET-1) return;` is sound: P has only
a-1=22 non-line0 lines, so no valid trade can use a cover with k>=23. Observed leaves
have k in {16,18,19,20,21,22}; no k=17 or k>=23. `completeLeaf(k)` increments
`leavesByK[k]`, counts `completionsTried`, and for k<22 enumerates D. Early
rejections in `exactCoverN` are deterministic logical impossibilities, not "capped".

**Evidence that the early checks, not the recursion, closed a23.** The run made
70,660,296 exactCoverN invocations (3,053,484 k22 d=0 leaves + 67,606,812 D leaves).
In every single invocation, `nc<NN` or a Z1 point with zero candidate lines was hit
before `nExactCalls++`; final totals `exactCalls=0`, `exactNodes=0`. The negative is
thus a rigorous exhaustive computational exclusion given the C/D enumeration and
those two necessary conditions, whose soundness follows directly from the exact
partition requirement above. Independently of the recursion, the positive control
validates the full pipeline including the recursive branch on a real a=24 witness.

## 4. Implementation, parameter audit and diff against tracked round24

The round25 source was copied from tracked
`research/experiments/w37-partial-general-round24-20261227/pback_general.cpp`
(SHA256 `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`;
kept verbatim as `pback_general_round24_ref.cpp`). The complete diff
(`diff_vs_round24_pback_general.txt`) contains only:

- header comment updated to round25 and the reference-copy note;
- geometry path `scratch/partial-general-round24/geom.txt` ->
  `scratch/partial-a23-round25/geom.txt`;
- new dispatch branch `else if(mode=="a23"){ TARGET=23; NN=15; }`;
- unknown-mode error text now lists `a20/a21/a22/a23/a24`.

No algorithmic line changed. All round24 fixes are confirmed present in the round25
source:

1. **exactCoverN local-remainder pointer**: `Rec::dfs(int depth,const BS* rem)` and
   recursion `dfs(depth+1,&rem2)` with the local `rem2`; no reuse of original Z1.
2. **dmask.zero()**: called immediately before `dfsD(0,0,dmask,rd)` in
   `completeLeaf`; no uninitialized initial forbid.
3. **foundP line0 / complete N output**: `foundP[k]=0` in the d=0 branch,
   `foundP[k+d]=0` in the d>0 branch; `foundN[idx++]=crossers[i]` then all `outN`
   lines; `assert(idx==TARGET)` and `assert(idx==TARGET && d+k==TARGET-1)`.
4. **Crosser enumeration includes line 56**: loops end at `e=50..56` inclusive;
   `assert(nTuples==16807)`.
5. **Adjacency vs membership**: `allowed()`/`allowedBS()` use `!forbid.test(l)`;
   C DFS forbids `adj[l]` of selected lines, D DFS uses `nf=forbid|adj[l]`.
6. **Arrays/parameter bounds**: `MAXT=24` for `TResult::leavesByK`, `foundP/foundN`,
   `Solver::leavesByK/sel/foundP/foundN/chosen`, `dsel`, `chosen` in exactCoverN and
   global output loops. For a=23 the largest leaf index is TARGET-1=22 (<24); N has
   TARGET=23 lines (indices 0..22); `NN=15` recursion depth uses `chosen[0..14]`;
   observed maximum `d=22-min(k)=6` (even the theoretical max d=22 fits `dsel[24]`
   and unsigned-mask constraints, and k=22 uses d=0 directly).
   `assert(NN==TARGET-8 && TARGET>=8 && TARGET<=MAXT)` passes for TARGET=23, NN=15.
7. **Sanity asserts**: `assert(zi==56)`, `assert(nr0==nc12)`,
   `assert(nc.popcount()==8*k-56)`, `assert(Z1.popcount()==8*NN)` at D leaves and
   exactCoverN entry. None failed in any round25 run (including controls and
   regressions).
8. **No debug stderr**: `exactCoverN` has no debug prints; main run stderr log is
   0 bytes; `complete=true`; all runs pass caps `ncap=0 lcap=0 ecap=0`; every row
   reports `capped=0`.

Round25 was compiled fresh with GCC 15.2.0:
`g++ -O3 -march=native -fopenmp -Wall -Wextra -o scratch/partial-a23-round25/pback_general.exe scratch/partial-a23-round25/pback_general.cpp`.
Exit 0. Inherited style warnings only (unused `cm`, unused `globalLeaves`/
`globalLeafCapHit`, `-Wmisleading-indentation` in the FOUND writer); transcript in
`compile_stderr.log`. No errors. Binary SHA256
`e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee`; source SHA256
`a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4`. The workspace
also contains an ignored/untracked compiled exe in the tracked round24 directory
(hash `18e3a1ea...b966`); `git ls-files` lists only the round24 `.cpp`, and that
prior exe was not used for any round25 run. No solver source or binary changed after
compilation and before/during the main run.

## 5. Run provenance and observed counts

Main run launched from repo root on `2026-12-27 15:00:55.043 JST` (recorded in
`run_start.json`; `run_a23.pid` mtime 15:00:55), pid **29144**. Environment
`OMP_NUM_THREADS=16`, `OMP_DYNAMIC=false`. Command (caps all zero):

```
scratch/partial-a23-round25/pback_general.exe a23 0 16807 0 0 0 scratch/partial-a23-round25/progress_a23.tsv
```

`run_a23.log` (stdout; stderr empty):

```
start mode=a23 TARGET=23 NN=15 ncap=0 lcap=0 ecap=0 start=0 end=16807
mode a23 TARGET 23 NN 15 range 0..16807 threads 16 elapsed 581.982 s
nodes 16191092792 tuplesCapped 0
leaves by k: k16:126 k18:8820 k19:45360 k20:215712 k21:1075788 k22:3053484
completionsTried 4399290 Dleaves 67606812 exactCalls 0 exactNodes 0
foundCount 0 completedTuples 16807 tuplesCapped 0
```

- Single process invocation; raw `progress_a23.tsv` (1,257,102 bytes, SHA256
  `ca2316bb...962c0a`) is written by the binary under the OpenMP critical section,
  flushed per completed tuple, and therefore arrives in completion order (dynamic
  schedule). `run_a23.log` and the raw progress mtime are 15:10:37 JST; the process
  was confirmed ended (`Get-Process` no longer found pid 29144) before finalization.
  The host was shared; wall time includes any contention and is not a benchmark.
- Preliminary single-thread timing before the launch (tiny files kept under
  `bench_a23_idx*`): idx0 0.384 s, nodes 1,057,134, leaves k19:3,k20:20,k21:112,
  k22:281, completions 416, Dleaves 756, exactCalls 0; idx7890 0.467 s, nodes
  1,005,314, leaves k18:26,k19:108,k20:366,k21:920,k22:1802, completions 3,222,
  Dleaves 231,106, exactCalls 0. These are timing calibration only; the certificate
  comes solely from the homogeneous full run.
- `finalize_results.py a23` parsed the raw TSV, rejected duplicates/missing/capped
  rows, verified canonical crossers for every idx 0..16806 and per-row invariants
  (completionsTried equals leaf sum; no leaf k>=a; Dleaves only when a d>0 leaf
  exists; exactNodes only if exactCalls>0; found rows absent), then wrote
  `progress_final.tsv` (2,517,634 bytes, SHA256 `ac34c4fb...1528e9`, sorted
  idx 0..16806, appended source column `pback_general.exe a23 TARGET=23 NN=15
  homogeneous fully-fixed single binary`) and `results_summary_a23.json`.
  `all_rows_invariants_ok=true`, `invariant_violations=[]`, `missing_count=0`.
- `results_summary_a23.json` (SHA256 `35b851353aea1e772b5f68b233e25c3280fed6dd6bb6b44af762076813ed96f0`)
  records binary/source/raw/final hashes; audit confirmed each equals the files.
- FOUND inventory: only `control24_progress.tsv.FOUND.json`. No
  `progress_a23.tsv.FOUND.json` was created; `found_count=0`, `found_indices=[]`.
- Observed row structure: 16,806 rows have at least one leaf; 16,758 rows have a leaf
  with k<=21 and every one of those has Dleaves>0; 48 rows have only the new k22
  leaves; one row has no leaf at all. Max/min node rows are idx 9219 and idx 6320.
  All other aggregates are in the §1 table and machine-readable summaries.

## 6. Independent audit evidence (`audit_report.json`, `"ok": true`)

`audit_round25.py` (run from repo root; transcript `audit_run.log`) re-derived and
checked:

- **Geometry/tuples**: `geom.txt` exactly equals independent `common.get_geom()`;
  pencils and lines 0/1/13/19 checked; all 16,807 tuples pass canonical decode,
  skew and crossing checks (§2).
- **Fresh a24 control**: fresh FOUND certificate equals both tracked round23 and
  tracked round24 reference certificates; `verify_found.verify_obj` (using
  `common.verify`) passes fresh and references (sizes [24,24], hist {0:208,1:192},
  partial_spread, disjoint, equal_incidence, pairwise skew both sides); fresh raw
  row equals both reference rows in all fields; log contains FOUND and the exact
  counts. See §7.
- **a20 regression**: all 13 sampled rows equal tracked round23
  `progress_final.tsv`; idx4/idx7 Dleaves 7, idx7890 nodes 808,803, Dleaves 588;
  found0/capped0.
- **a21/a22 regressions**: all 13 sampled rows for each mode equal tracked round24
  `progress_final.tsv` / `progress_a22_final.tsv` respectively; mismatch lists
  empty; found0/capped0.
- **Raw vs final (a23)**: parsed row dictionaries equal per idx; raw lines have 10
  fields and final 11; every final line's first 4 and fields 5..10 equal raw fields
  (empty leaf formatting `""` vs `","` normalized), source column present and
  homogeneous; all 16,807 idx present; raw and final SHA256 match summary.
- **Summary vs stdout log**: nodes, tuplesCapped, leaves-by-k, completionsTried,
  Dleaves, exactCalls, exactNodes, foundCount, completedTuples, threads16, elapsed
  581.982 s all match `results_summary_a23.json`; binary/source hashes match files.
- **Determinism (a23)**: independent `OMP_NUM_THREADS=1` reruns of idx `0..11`
  (one process, prefix12) and idx `7890` (hint) match the corresponding 16-thread
  full-run rows in every field; 0 mismatches; 13 indices. Single-thread log totals:
  prefix12 nodes 11,840,531, leaves k18:2,k19:8,k20:56,k21:368,k22:1,341, completions
  1,775, Dleaves 2,470, exactCalls0; hint nodes 1,005,314, leaves
  k18:26,k19:108,k20:366,k21:920,k22:1,802, completions 3,222, Dleaves 231,106,
  exactCalls0. Audit asserts these log strings.
- **Cross-target structural consistency** (strong signature): tracked round23 a20
  leaves are {k16:126,k18:8,820,k19:45,360}; a21 preserves them and adds k20:215,712;
  a22 preserves k16..k20 and adds k21:1,075,788; a23 preserves k16..k21 **exactly**
  and adds k22:3,053,484. rows_with_leaves: a21 11,046, a22 16,758, a23 16,806
  (=16,758+48 rows whose only leaves are new k22); rows_with_Dleaves a21 11,046,
  a22 16,758, a23 16,758; a23 rows with a k<=21 leaf exactly 16,758. This is exactly
  the expected one-more-level extension: every a22 leaf has k<=21 and becomes
  D-eligible in a23; a23 additionally records d=0 exactCoverN leaves at k=22 from
  depth-22 completion, including 48 rows where a22 had stopped earlier.
- **FOUND inventory and hashes**: only `control24_progress.tsv.FOUND.json`; no a23
  FOUND; binary/source/reference-source hashes recorded.
- `audit_report.json` SHA256 `948e3d914afd13264ba1e999169926862479ea1266ee30fd3b1b50a37c639843`.

## 7. Fresh positive control a=24 (TARGET24, NN16)

Command (single thread, caps0, from repo root):

```
pback_general.exe a24 7890 7891 0 0 0 scratch/partial-a23-round25/control24_progress.tsv
```

`control24.log` (fresh round25 binary; stderr empty):

```
start mode=a24 TARGET=24 NN=16 ncap=0 lcap=0 ecap=0 start=7890 end=7891
FOUND tuple index 7890
crossers 1 13 19 25 31 36 43 51
P 92 202 281 391 74 352 141 301 242 337 114 191 278 218 314 290 129 393 369 183 326 87 166 0
N 1 13 19 25 31 36 43 51 73 88 115 128 163 188 201 221 280 285 297 312 328 355 370 394
mode a24 TARGET 24 NN 16 range 7890..7891 threads 1 elapsed 0.0190001 s
nodes 45617 tuplesCapped 0
leaves by k: k20:4 k21:14 k22:47 k23:75
completionsTried 140 Dleaves 8593 exactCalls 1 exactNodes 16
foundCount 1 completedTuples 1 tuplesCapped 0
```

The elapsed is lower than round24's shared-host 0.238 s; counts (the control evidence)
are identical. Fresh `control24_progress.tsv` equals tracked round23 and round24
control rows exactly: nodes 45,617; leaves k20:4,k21:14,k22:47,k23:75; completions
140; Dleaves 8,593; exactCalls 1; exactNodes 16; found1. Fresh
`control24_progress.tsv.FOUND.json` equals the tracked round23 and round24 certificates
(byte hash `b80c4cd7...0ccc76`). `verify_found.py` with updated a in
{20,21,22,23,24} printed `VERIFIED` and `checked 1 FOUND certificate(s)`: a=24,
sizes [24,24], incidence {0:208,1:192}, partial_spread=true, disjoint=true,
equal_incidence=true, pairwise_skew_both=true, P contains line0 and all other P
lines are skew to line0, N cap line0 at points 0..7 exactly
`(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7)`, emitted crossers agree,
hex masks `hex_P=02800002...00000001`, `hex_N=04000004...082002` as recorded in
`audit_report.json`. This is a control only (the a24 hint is existing input); it is
not a new a24 result.

## 8. Regressions against tracked round23/round24 certificates and determinism

All regression runs used the fresh round25 binary with `OMP_NUM_THREADS=1`,
`OMP_DYNAMIC=false`, caps0. `audit_round25.py` compares parsed rows field-by-field
against the tracked final certificates on indices `0..11` and `7890`.

| mode | rows compared | reference | mismatches | notable values |
|---|---:|---|---:|---|
| a20 | 13 | tracked round23 `progress_final.tsv` | 0 | idx4 Dleaves 7, idx7 Dleaves 7, idx7890 nodes 808,803 Dleaves 588 |
| a21 | 13 | tracked round24 `progress_final.tsv` | 0 | idx0 nodes 927,404; idx7890 nodes 877,895 Dleaves 7,618 |
| a22 | 13 | tracked round24 `progress_a22_final.tsv` | 0 | idx0 nodes 994,707; idx7890 nodes 943,753 Dleaves 51,960 |
| a23 (determinism) | 13 | round25 16-thread full-run rows | 0 | idx0 nodes 1,057,134; idx7890 nodes 1,005,314 Dleaves 231,106 |

All regression rows have found0/capped0. Single-thread a20 prefix12 log totals: nodes
9,663,560, completions 10, Dleaves 14; hint nodes 808,803, Dleaves 588. a21 prefix12:
nodes 10,443,602, completions 66, Dleaves 66; hint nodes 877,895, completions 500,
Dleaves 7,618. a22 prefix12: nodes 11,171,449, completions 434, Dleaves 362; hint
nodes 943,753, completions 1,420, Dleaves 51,960. These match round24's reported
single-thread totals for the unchanged modes. a23 single-thread totals are in §6.
Logs and TSVs for every sample are kept in the directory. The a23 single-thread rows
also equal the earlier `bench_a23_idx0`/`idx7890` rows.

No new solver defect was found in round25. `finalize_results.py` re-derived every
aggregate from raw rows and checked per-row invariants (all 16,807 rows pass). The
auxiliary finalize/audit/build scripts were written/adapted alongside the run and
did not alter solver source or binary.

## 9. Conditional prior-chain implication and limits

**What round25 itself establishes.** Exact finite computation with a single fully
fixed homogeneous binary over all normalized crosser tuples: there is no normalized
partial-spread trade with a=23. This is an exhaustive computer-assisted exclusion
conditional on the round22 WLOG normalization (a tracked computational result, not
reproved here), the GQ decomposition/completeness argument of §3, soundness of the
two early necessary checks, and correctness of the C++ implementation. No DRAT/LRAT
proof log, no Lean/formal proof and no independent second implementation were
produced. The exact-cover recursion is not exercised by the main negative
(`exactCalls=0`), but is validated by the a24 positive control.

**Combining prior tracked results (cited, not reproved in round25):**

- Partial-spread trades: tracked round9 (`research/experiments/w37-trade-round9-20261226`)
  excludes a15..19 by CP-SAT; K3482 (round23, `w37-partial-exhaustive-round23-20261227`)
  exhaustively excludes a20; K3484 (round24, `w37-partial-general-round24-20261227`)
  homogeneously excludes a21 and a22; round25 here exhaustively excludes a23.
  Therefore **partial-spread a<24 is excluded conditional computationally**
  (a<=14 is in fact ruled out by tracked rigorous combinatorial arguments, with
  strict lower bound a>=15).
- Nonpartial trades: tracked K3476 (a20, 350/350 compact CP-SAT INFEASIBLE),
  K3478 (a21, 630/630), K3480 (a22, 1050/1050 resolved), K3483 (a23, 1650/1650
  resolved) exclude all nonpartial sizes below 24 conditional computationally
  (together with earlier tracked exclusions for smaller a, e.g. K3473 for a19).
- Consequently **all trade sizes a<24 are excluded conditional computationally**.
- Known explicit a=24 partial-spread trades exist in tracked artifacts: the two
  explicit examples of K3390 / `research/experiments/w37-trades25-20261226/output/`;
  the tracked round23 normalized a24 hint; and the fresh round25 control re-finding
  tuple 7890 (control only). Hence **the minimum incidence-trade size is a=24
  conditional computationally**.
- This combined conclusion is **not a rigorous combinatorial proof**; it depends on
  the tracked computational exclusions and reductions in the cited items. The strict
  combinatorial lower bound a>=15 is unchanged. Nothing here classifies a>=25, and
  nothing here implies non-existence of new 2-covers, asymmetric 2-covers, or a
  fixed-Y0 extension. No new a24 trade or new m4 cover is claimed.

**Limits of the a23 certificate.** It does not decide non-partial trades (already
covered by the cited tracked K3476/K3478/K3480/K3483 chain, not by this binary), other
geometries, or general signed-kernel support beyond the cited chain. It is not a
second independent implementation of round24; it is the same exact backtracking
algorithm with the a=23 parameter enabled giving fresh full certificates. The
normalization WLOG and the group-orbit argument are inherited computational inputs.

## 10. Stable artifact hashes

Key files (full SHA256; more in `results_summary.json` artifacts and `audit_report.json`):

- `pback_general.exe` `e78bbcc624d977d7cae939c0d2aae6001ad784e9cdf9b60903666d40375cdfee`
- `pback_general.cpp` `a47c4581bbea741cb91a3e9e310c3eb6a853ca130f616909aeed49fde43a7eb4`
- `pback_general_round24_ref.cpp` `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`
- `progress_a23.tsv` `ca2316bba15681772c5fefec000f9d2698ee56a7191b8248e5b08c93e0962c0a`
- `progress_final.tsv` `ac34c4fba7916097e4b35bb00217603c871b3d9d739847115713590c0a1528e9`
- `results_summary_a23.json` `35b851353aea1e772b5f68b233e25c3280fed6dd6bb6b44af762076813ed96f0`
- `run_a23.log` `285dab60c985c9fcc16736316a5ab333eccb316e74477d158214542d9f46547c`
- `run_a23.err.log` `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty, 0 bytes)
- `control24_progress.tsv` `9f95d057fed47ce1f2fb291ef8512469688aad06d0bb5e5232e31e1cc31ab3cf`
- `control24_progress.tsv.FOUND.json` `b80c4cd701060c8ae096e3fa796ddabd6ff3308b1f673ac8ea9f8f735a0ccc76`
- `control24.log` `b9799f7a6e8a82a3fa95d3800030da3925595bee7e3931147617af2d774bc636`
- `geom.txt` `2678e285910db2c48095f564863e23ef72d566c9ebb955ef51234c5c3fb63d88`
- `common.py` `12b0eff70eb61a6184d3fd31905e4c7d909ba52f5c9b2d61d128ee82379cf048`
- `verify_found.py` `dc1f6386d220b044e1b0dca134534cae05e87851994fda4dc3ef2e650b30a019`
- `finalize_results.py` `c7a10d8a00b921ecbf4e49b6ae443c676db502a94f2e7077f0ad88d18fbb77e8`
- `audit_round25.py` `8f242269a74357ed4329bedeaa2681d31a9b23e5a07416a957fd17bea246d4d9`
- `build_combined.py` `69ef7a6e4d374bb079cbdc47c14ede7978198050f7bbbbd5e44e6e1bd579faa1`
- `audit_report.json` `948e3d914afd13264ba1e999169926862479ea1266ee30fd3b1b50a37c639843`

`results_summary.json` artifacts section records SHA256 of the above compact
artifacts, all regression/control TSVs and logs, and `README.md` / `REPORT.md` as
finally built. `results_summary.json` itself is generated last by
`build_combined.py` from `results_summary_a23.json`, `audit_report.json`, and the
final documents.
