# task-108 REPORT — partial-general-round24

Scope: NEW gitignored scratch only (`scratch/partial-general-round24/`, about 7.2 MB).
No commits, no tracked edits. Tracked round23 experiment files and prior tracked
knowledge were read only. All solver runs and deliverables are in this scratch directory.
**Both targets completed in full as homogeneous runs of one fully fixed binary; neither
result is partial or timeboxed.** Host CPU was shared with a concurrently running a23
pool (per lead), so wall times include contention.

## 1. Headline

1. **Partial-spread trade a=21 is exhaustively INFEASIBLE under the rigorous round22
   WLOG normalization** (`P0=line0`; `N∋{1,13,19}` crossing line0 at points 0,1,2).
   One homogeneous run of `pback_general.exe` (mode `a21`, TARGET=21, NN=13) covered all
   16,807/16,807 crosser tuples: `found=0`, `capped=0`, `missing=[]`, `exactCalls=0`.
2. **Partial-spread trade a=22 is exhaustively INFEASIBLE under the same normalization.**
   One homogeneous run of the same binary (mode `a22`, TARGET=22, NN=14) covered all
   16,807/16,807 tuples: `found=0`, `capped=0`, `missing=[]`, `exactCalls=0`.
3. Final aggregates (re-derived from raw per-tuple TSV by `finalize_results.py`; stdout
   logs independently matched by `audit_round24.py`):

   | quantity | a=21 (NN=13) | a=22 (NN=14) |
   |---|---:|---:|
   | tuples completed / expected | 16,807 / 16,807 | 16,807 / 16,807 |
   | threads | 16 | 16 |
   | wall elapsed | 1,008.82 s | 892.773 s |
   | C-side DFS nodes | 14,270,914,021 | 15,270,782,727 |
   | C leaves k=16 | 126 | 126 |
   | C leaves k=18 | 8,820 | 8,820 |
   | C leaves k=19 | 45,360 | 45,360 |
   | C leaves k=20 | 215,712 | 215,712 |
   | C leaves k=21 | — | 1,075,788 |
   | total C leaves = completionsTried | 270,018 | 1,345,806 |
   | D-enumeration leaves (Dleaves) | 2,050,902 | 14,218,344 |
   | exactCoverN invocations (d=0 leaves + Dleaves) | 2,266,614 | 15,294,132 |
   | exactCalls (passed early checks, entered recursion) | 0 | 0 |
   | exactNodes (recursion nodes) | 0 | 0 |
   | tuples capped | 0 | 0 |
   | FOUND | 0 | 0 |
   | rows with any leaf | 11,046 | 16,758 |
   | rows with a leaf k<a−1 (D path eligible) | 6,342 | 11,046 |
   | rows with Dleaves>0 | 6,342 | 11,046 |
   | max nodes tuple | 1,854,350 at idx 9219 | 2,321,980 at idx 9219 |
   | min nodes tuple | 789,639 at idx 6320 | 844,862 at idx 6320 |
   | raw progress SHA256 | `519c977f0848f4054c04e6027229306d318111dbdac498d8c6566cdc43e9a787` | `a91c54b8f79ac29390704bd258e0d7033cd70edb3d8828fc84e289561829f147` |
   | final certificate SHA256 | `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2` | `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736` |

   Combined C-side nodes for both new runs: **29,541,696,748**.
   Combined Dleaves: **16,269,246**. Combined found/capped: **0 / 0**.
4. **No FOUND certificate exists for a21 or a22.** The only `*.FOUND.json` in the
   directory is the fresh a24 positive control.
5. **Fresh positive control on the same generalized binary**, mode `a24`
   (TARGET=24, NN=16), tuple index 7,890: **FOUND** a valid 24-line partial trade;
   counts identical to tracked round23 control; independently verified with
   `common.verify` (see §7).
6. **a20 regression**: mode `a20` (TARGET=20, NN=12) of the same generalized binary
   reproduces the tracked round23 final certificate exactly on the 13 sampled rows
   `0..11` and `7890` (all fields; including formerly dmask-affected idx4 and idx7 with
   Dleaves 7, and idx7890 with nodes 808,803, Dleaves 588), found0/capped0 (see §8).
7. **Independent audit** (`audit_round24.py` → `audit_report.json`, `"ok": true`)
   rechecked geometry, all tuples, control, regression, raw-vs-final progress, log vs
   summary totals, single-thread determinism and cross-target structure (see §6).
8. The exact-cover recursion was **never entered** in either main run (`exactCalls=0`);
   every exact-cover invocation was rejected by the sound elementary necessary checks
   of §3. The search negatives therefore rest on the exhaustive C/D enumeration plus
   those necessary conditions, not on the deeper recursion. The recursion is validated
   positively by the a24 control (`exactCalls=1`, `exactNodes=16`, FOUND).

## 2. Verified geometry and normalization

`geom.txt` is a copy of tracked round23's dump of `common.get_geom()` (canonical
`quotient.geometry(7)` ordering). Independent audit compared all 400×8 entries with
`common.get_geom()`: equal. Explicit checks (also in round23 REPORT §2, re-run here):

- `lines[0] = (0,1,2,3,4,5,6,7)`; `lines[1] ∩ line0 = {0}`,
  `lines[13] ∩ line0 = {1}`, `lines[19] ∩ line0 = {2}`; lines 1,13,19 pairwise skew.
- Pencils through line0 points (non-zero lines):
  point0: 1..7; point1: 8..14; point2: 15..21; point3: 22..28; point4: 29..35;
  point5: 36..42; point6: 43..49; point7: 50..56.
- After fixing lines 1,13,19, the remaining five crossers are one of 7 choices at each
  of points 3..7: `(22..28, 29..35, 36..42, 43..49, 50..56)`, total `7^5 = 16,807`.
  Tuple order is mixed radix base 7:
  `idx = ((((p3)*7+p4)*7+p5)*7+p6)*7+p7`, crossers
  `[1,13,19, 22+p3, 29+p4, 36+p5, 43+p6, 50+p7]`.
- `audit_round24.py` independently decoded all 16,807 indices and verified for every
  tuple: each of the 8 lines meets line0 in exactly the intended point 0..7, and all
  28 pairs of crossers are skew. `loadGeom`/`setup` in C++ additionally assert the
  geometry counts (`adj=56`, `skew=343`, `|Z0|=56`, `ncol` bounds, `nr0==nc12`).
- The tracked a24 hint is tuple index 7,890 (crossers `[1,13,19,25,31,36,43,51]`).
- The round22 normalization/WLOG argument (stabilizer chain of G, order 138,297,600)
  is size-independent for a≥8; as in round23, any normalized partial-spread trade must
  appear in exactly this tuple set. Round23's derivation is used as given and not
  reproved here.

## 3. General-a decomposition and completeness proof

Round23 solved a=20 by fixing TARGET=20, NN=12 and hard-coded 19/12/96. Round24 makes
the same argument for general `a=TARGET`, `NN=TARGET-8` (valid for a in {20,21,22,24}).

Fix a tuple of 8 N-crossers. Let Z0 be the 56 points on the crossers off line0 (eight
crossers pairwise skew, 8×7=56 distinct points). A normalized trade has:

- P side: line0 plus `a-1` lines skew to line0, pairwise skew.
- N side: the 8 crossers (covering line0∪Z0) plus `NN=a-8` N-extra lines, each skew to
  line0 and all 8 crossers.

For a P-candidate line l (skew to line0) define `r(l)=|points(l)∩Z0|`.

1. **C = positive-r P lines.** Every Z0 point is covered by exactly one P line (P is a
   partial spread and covers Z0); that line has r>0. Hence C is exactly the set of
   P lines with r>0. C covers Z0 exactly once, is pairwise skew (subset of P), and
   consists of candidates skew to line0. `k=|C|`. The C++ DFS enumerates all pairwise
   skew covers of Z0: choose an uncovered Z0 point, branch over positive-r candidate
   lines through it, forbid all lines adjacent to already chosen ones
   (`!forbid.test(l)` membership), mark all Z0 points of l. NC := points(C)\Z0 has
   size `8k-56` (C's k lines have 8k point incidences, 56 are on Z0, no line0 points).
2. **D = r=0 P lines.** The remaining P lines are skew to line0 and hit no crosser,
   i.e. lie in `C12 = skew(line0) ∩ ⋂ skew(crossers)`. There are `d=a-1-k` of them
   (for a valid trade `0≤k≤a-1`, so `d≥0`). Any valid D is a pairwise-skew d-subset of
   C12 point-disjoint from NC (C12 lines cannot meet Z0 or line0; their only possible
   intersection with points(C)=Z0∪NC is at NC). C++ builds the allowed list
   `C12 lines with Lmask[l] ∩ NC = ∅`, then enumerates increasing d-subsets with
   adjacency-forbid `nf = forbid | adj[l]`; a line is skipped exactly if it meets an
   already selected D line. At a D leaf `R=points(D)` has size `8d` (D pairwise skew,
   disjoint NC); `dlines` records the selected D line bitset.
3. **N_extra exact cover of Z1.** Every N-extra line is skew to line0 and all crossers,
   so lies in C12. It shares no line with P: crossers meet line0 so are not in C12;
   C lines meet crossers so are not in C12; D lines are explicitly excluded; line0 is
   not in C12. Every N-extra point must be covered by P as well (equal incidence of P
   and N), and may not lie on line0 or Z0 (N already covers those via crossers, and N is
   a partial spread). P's covered point set is `line0∪Z0∪NC∪R`; subtracting
   `line0∪Z0` leaves exactly `Z1 := NC∪R`, so every N-extra line is fully contained in
   Z1. Conversely all Z1 points need coverage by N: crossers cover only line0∪Z0;
   therefore the NN N-extra
   lines must partition Z1. Sizes: `|NC|+|R| = (8k-56)+8d = 8(a-1)-56 = 8(a-8)=8*NN`
   because D is disjoint from NC. NN lines ×8 points =8NN points, so N_extra exists
   iff Z1 is exactly partitioned by NN pairwise-skew lines from C12\D.
   `exactCoverN(Z1,Dlines)` builds candidates = C12 lines not in D whose full point mask
   is a subset of Z1. It first applies two **sound necessary conditions**:
   (i) `nc < NN` ⇒ impossible (fewer than NN candidate lines cannot cover 8NN points);
   (ii) if any point p∈Z1 has no candidate line containing it ⇒ impossible.
   Only if both pass does it increment `nExactCalls` and run the MRV recursion:
   choose an uncovered point with fewest candidates contained in the current local
   remainder, branch on each such line, remove its 8 points (`rem2 = *rem & ~Lmask[l]`),
   recurse on `&rem2`; success iff remainder empty at depth NN. Pairwise skew is
   enforced by removing selected line points; all candidates are C12 and not D, so
   selected lines are pairwise skew, skew to line0/crossers, and distinct from P lines.
   `outN` records the chosen NN lines.
4. **Converse / exactness.** Given C,D,N_extra:
   - `P={line0}∪C∪D` has `1+k+d = a` distinct lines; line0 skew to all C∪D; C pairwise
     skew; D pairwise skew; D vs C share no point (D avoids NC and C12 avoids
     line0/Z0), so P is a partial spread of size a covering line0∪Z0∪NC∪R.
   - `N=crossers∪N_extra` has 8+NN=a distinct lines; crossers pairwise skew covering
     line0∪Z0; N_extra C12 lines exclude D and partition Z1=NC∪R (hence pairwise skew
     and skew to crossers/line0), so N is a partial spread of size a covering
     line0∪Z0∪Z1 = same point set.
   - P∩N=∅ by construction. Thus accepted configurations are exactly normalized
     partial-spread trades of size a, and the C++ enumeration is exhaustive.

**Target specializations.**

- a=21: NN=13, `Z1=104`, `d=20-k`, allowed leaf sizes k≤20. k=20 leaves use d=0 and
  call `exactCoverN(NC,∅)` directly on NC of size `8*20-56=104=8*13`. k<20 leaves
  enumerate d=20-k D lines and test Z1 size 104 by 13 N-extra lines.
- a=22: NN=14, `Z1=112`, `d=21-k`, allowed leaves k≤21. k=21 leaves use d=0 on NC of
  size `8*21-56=112=8*14`. k<21 leaves enumerate d=21-k D lines and test Z1 size 112
  by 14 N-extra lines.
- Pruning `if(k>=TARGET-1) return;` in the C DFS is sound: P has only a-1 non-line0
  lines, so no valid trade can use a cover with k≥a. All observed leaves satisfy
  k≤TARGET-1. `completeLeaf` increments `leavesByK[k]`, counts `completionsTried` for
  every leaf, and (for k=a-1, d=0) tests exact cover; for k<a-1 it enumerates D.
- Early rejections in exactCoverN are not "capped": they are deterministic logical
  impossibilities. Across all tuples/completions, every one of the 2,266,614 (a21)
  and 15,294,132 (a22) invocations returned false before `nExactCalls++`. Therefore
  `found=0` for a21/a22 is a rigorous exhaustive negative given the enumeration.

## 4. Implementation, parameter audit and bug history

`pback_general.cpp` was derived from tracked round23 `pback_ctrl.cpp` (an unmodified
copy is kept as `pback_ctrl.cpp` for reference; `diff_vs_round23_pback_ctrl.txt` is the
full diff). It was compiled once with
`g++ -O3 -march=native -fopenmp -Wall -Wextra ... -o pback_general.exe pback_general.cpp`
(GCC 15.2.0); the only warnings were `-Wmisleading-indentation` on inherited one-line
`fprintf` statements in the FOUND writer, not logic errors. Binary SHA256
`18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966`; source SHA256
`4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`.

Changes vs round23 `pback_ctrl.cpp` (all shown in the diff):

- Mode dispatch is explicit: `a20`→TARGET20/NN12, `a21`→21/13, `a22`→22/14,
  `a24`/`control24`→24/16; unknown mode exits 2. Previously only `control24` changed
  TARGET from default20, so running a21/a22 correctly requires this generalization.
  `assert(NN==TARGET-8 && TARGET>=8 && TARGET<=MAXT)` with `MAXT=24`.
- All fixed arrays use `MAXT=24`: `TResult::leavesByK`, `foundP/foundN`,
  `Solver::leavesByK/sel/foundP/foundN/chosen`, global/output loops. `dsel[20]` was
  widened to `dsel[MAXT]` for uniform generality (for the observed data max
  `d=TARGET-1-k` is only 5 at min leaf k=16; dsel[20] was already sufficient).
- Sanity asserts: `assert(nc.popcount()==8*k-56)` (replacing a debug-print guard),
  `assert(Z1.popcount()==8*NN)` at D leaves and at exactCoverN entry (never failed in
  any run; a21 NC/Z1=104, a22=112, a24 control NC/Z1=128).
- Removed all `DBG` stderr prints from exactCoverN (they would have been enormous for
  a22 with 15M invocations); added `foundCount` and start line to stdout; geometry
  path points at this scratch copy; debug-only mode removed. The per-row TSV schema
  and critical-section flush are unchanged from round23.
- `complete=true` always (no profile/list modes here); all final runs pass caps
  `ncap=0 lcap=0 ecap=0`, verified from logs and `capped=0` on every row.

**Fixes carried in the source (round23 bug history, confirmed present in
`pback_general.cpp`):**

1. **Tuple enumeration** — round23 originally looped `e=50..55`, omitting line 56;
   fixed to `e<=56` before real runs. Present here (lines `for a=22..28 ... for
   e=50..56`), `assert(nTuples==16807)` passes, and audit verified all tuples.
2. **Adjacency-vs-membership** — round23's first `allowed` tested intersection of the
   adjacency bitset with forbid instead of membership of candidate l in the forbid
   line-id set, blocking second choices. Present version uses `!forbid.test(l)` (and
   `allowedBS`) exactly; a20 regression/hint nodes match round23.
3. **exactCoverN recursion used original Z1 instead of local remainder** — could only
   cause false negatives. Present version `Rec::dfs(int depth,const BS* rem)` and
   recursive call `dfs(depth+1,&rem2)` with local `rem2 = *rem & ~Lmask[l]`. In main
   a21/a22 runs exactCalls=0 so this recursion was never reached anyway; it is
   positively exercised by the fresh a24 control (exactCalls1, exactNodes16, FOUND).
4. **Uninitialized dmask** — round23's `completeLeaf` passed uninitialized member
   `dmask` as initial forbid to `dfsD`, causing nondeterministic undercount of
   D-leaves for k<19 completions (could cause false negatives). Present version calls
   `dmask.zero()` immediately before `dfsD(0,0,dmask,rd)`. Round24 main runs are a
   single homogeneous fixed binary from the first row (no mixed buggy/fixed prefix):
   D path is exercised for 6,342 (a21) / 11,046 (a22) tuples and 2,050,902 /
   14,218,344 Dleaves; counts are deterministic single-thread vs16-thread; a20
   regression reproduces fixed round23 Dleaves (idx4=7,idx7=7,idx7890=588).
5. **found-P output omitted line0 / uninitialized last slot** — present code sets
   `foundP[k]=0` (d=0 branch) and `foundP[k+d]=0` (d>0 branch), emits TARGET lines
   from `foundP/foundN`, and asserts `idx==TARGET`. a21/a22 had no FOUND so this output
   is not used for their negatives; fresh a24 control emits all 24 P lines including
   line0 and 24 N lines, independently verified.

**No new solver defect was found in round24.** `finalize_results.py` re-derived every
aggregate from raw rows and checked per-row invariants (completionsTried equals leaf
sum, no leaf k≥a, Dleaves only when a d>0 leaf exists, exactNodes only if exactCalls>0,
all capped0/found0, canonical crossers for every idx 0..16806, unique indices); all
16,807 rows of both targets pass (`all_rows_invariants_ok=true`,
`invariant_violations=[]`). Auxiliary finalize/audit scripts were debugged before the
final successful pass; no solver source or binary changed after compilation and the
main runs began.

## 5. Run provenance and bounded progress observations

Both main runs used the same executable SHA256 `18e3a1ea…b966`, invoked from repo root
with `OMP_NUM_THREADS=16`, `OMP_DYNAMIC=false`, caps all zero, progress TSV written by
the binary (header + one flushed row per completed tuple). No other a21/a22 runs
contribute rows: each final certificate comes from exactly one process invocation.

- **a21**: started `2026-12-27 04:45:20 JST` (launch record, pid file mtime 04:45:20),
  pid 34052. Progress snapshots: 04:49:07 → 3,557 rows; 04:55:29 → 9,816 rows;
  05:04:14 → process ended, 16,807 rows. `run_a21.log`:
  ```
  start mode=a21 TARGET=21 NN=13 ncap=0 lcap=0 ecap=0 start=0 end=16807
  mode a21 TARGET 21 NN 13 range 0..16807 threads 16 elapsed 1008.82 s
  nodes 14270914021 tuplesCapped 0
  leaves by k: k16:126 k18:8820 k19:45360 k20:215712
  completionsTried 270018 Dleaves 2050902 exactCalls 0 exactNodes 0
  foundCount 0 completedTuples 16807 tuplesCapped 0
  ```
  `run_a21.err.log` empty (0 bytes). `run_a21.log` + raw progress finalized into
  `progress_final.tsv` (2,242,312 bytes) and `results_summary_a21.json`.
- **a22**: started `2026-12-27 05:05:35 JST` (launch record, pid file mtime 05:05:35),
  pid 18472. At +5 s → 30 rows; 05:10:50 → 5,433 rows; 05:20:10 → 16,492 rows;
  05:20:29 sampled → process had ended, 16,807 rows. `run_a22.log`:
  ```
  start mode=a22 TARGET=22 NN=14 ncap=0 lcap=0 ecap=0 start=0 end=16807
  mode a22 TARGET 22 NN 14 range 0..16807 threads 16 elapsed 892.773 s
  nodes 15270782727 tuplesCapped 0
  leaves by k: k16:126 k18:8820 k19:45360 k20:215712 k21:1075788
  completionsTried 1345806 Dleaves 14218344 exactCalls 0 exactNodes 0
  foundCount 0 completedTuples 16807 tuplesCapped 0
  ```
  `run_a22.err.log` empty. Raw progress finalized into `progress_a22_final.tsv`
  (2,368,783 bytes) and `results_summary_a22.json`.
- Raw TSVs are written in completion order (dynamic OpenMP scheduling); final
  certificates are sorted idx 0..16806 with an appended `source` column
  `pback_general.exe <tag> TARGET=<a> NN=<nn> homogeneous fully-fixed single binary`.
  Audit verified raw and final rows are identical field-by-field per idx (only raw
  empty leaf field formatting differs as `""` vs final `","`), and stdout totals equal
  summary totals exactly for both targets.
- Both processes were confirmed ended before finalization; no `pback_general.exe`
  process remains. No FOUND file was ever created for either main run.

## 6. Independent audit evidence (`audit_report.json`, `"ok": true`)

- **Geometry/tuples**: `geom.txt` exactly equals independent `common.get_geom()`;
  all 16,807 tuples pass skew/crossing checks (§2); pencils verified.
- **Fresh a24 control**: certificate equals tracked round23 reference certificate
  byte-for-field; fresh progress row equals tracked round23 control row in all fields;
  `verify_found.verify_obj` (using `common.verify`) passes fresh and reference
  certificates; log contains FOUND and reported counts.
- **a20 regression**: all 13 sampled rows equal tracked round23 `progress_final.tsv`
  canonical records; found0/capped0. (Round23's own mixed provenance remains documented
  in its REPORT; we only compare against its final certificate.)
- **Raw vs final**: per-target parsed rows equal; every final line's first 10 fields
  equal raw row fields for same idx; source column present; all 16,807 idx present.
- **Summary vs stdout log**: nodes, capped, leaves-by-k, completionsTried, Dleaves,
  exactCalls, exactNodes, foundCount, completedTuples, threads, elapsed all match
  `results_summary_a21.json` / `results_summary_a22.json`; binary/source/raw/final
  SHA256 values in summaries match files and audit.
- **Determinism**: independent `OMP_NUM_THREADS=1` reruns of indices 0..11 and 7890 for
  both a21 and a22 match the corresponding 16-thread full-run rows in every field
  (0 mismatches; 13 indices each). Single-thread total node/completion/D counts:
  a21 prefix `nodes 10,443,602 completions 66 Dleaves 66`, hint `nodes 877,895
  completions 500 Dleaves 7,618`; a22 prefix `nodes 11,171,449 completions 434
  Dleaves 362`, hint `nodes 943,753 completions 1,420 Dleaves 51,960`.
- **Cross-target structure** (strong consistency signature):
  - Leaves with k16/18/19 for a21 equal round23 a20's entire leaf distribution
    `{k16:126,k18:8820,k19:45360}`; a21 adds k20:215,712. a22 preserves all k16..k20
    counts of a21 and adds k21:1,075,788. This is exactly the expected effect of
    allowing one larger C-cover leaf as TARGET increases by one, while smaller-k
    leaves count identically.
  - a21 `rows_with_Dleaves=6,342` equals round23 `rows_with_leaves=6,342` (every a20
    leaf had k≤19 and thus becomes D-eligible in a21); a22 `rows_with_Dleaves=11,046`
    equals a21 `rows_with_leaves=11,046` (every a21 leaf has k≤20 and becomes
    D-eligible in a22). a22 has more rows with leaves (16,758) because k21 covers are
    now recorded.
- **FOUND inventory**: only `control24_progress.tsv.FOUND.json`; no a21/a22 FOUND.

## 7. Fresh positive control a=24 (TARGET24, NN16)

Command (single thread, caps0):
`pback_general.exe a24 7890 7891 0 0 0 scratch/partial-general-round24/control24_progress.tsv`

`control24.log`:
```
start mode=a24 TARGET=24 NN=16 ncap=0 lcap=0 ecap=0 start=7890 end=7891
FOUND tuple index 7890
crossers 1 13 19 25 31 36 43 51
P 92 202 281 391 74 352 141 301 242 337 114 191 278 218 314 290 129 393 369 183 326 87 166 0
N 1 13 19 25 31 36 43 51 73 88 115 128 163 188 201 221 280 285 297 312 328 355 370 394
mode a24 TARGET 24 NN 16 range 7890..7891 threads 1 elapsed 0.238 s
nodes 45617 tuplesCapped 0
leaves by k: k20:4 k21:14 k22:47 k23:75
completionsTried 140 Dleaves 8593 exactCalls 1 exactNodes 16
foundCount 1 completedTuples 1 tuplesCapped 0
```

Fresh progress row matched tracked round23 `control24_progress.tsv` exactly
(nodes45,617; leaves k20:4,k21:14,k22:47,k23:75; completions140; Dleaves8,593;
exactCalls1; exactNodes16; found1). Fresh `control24_progress.tsv.FOUND.json` equals
round23 reference certificate. `verify_found.py` independently checks (and printed
`VERIFIED` for both fresh and reference): a=24, distinct P/N, disjoint sides, pairwise
skew within both P and N, equal point incidence, partial spread loads 0/1 with
histogram `{"0":208,"1":192}` (union 192 points), P contains line0 and all other P
lines skew line0, N∩line0 at points 0..7 exactly `(1,0),(13,1),(19,2),(25,3),(31,4),
(36,5),(43,6),(51,7)`, emitted crossers list agrees, ranges valid. This is a control
only (the a24 hint is existing round23 input), not a new a24 result.

## 8. a20 regression and determinism details

- `regress_a20_prefix12.tsv` (indices 0..11, 2 threads, elapsed4.04 s) and
  `regress_a20_hint.tsv` (idx7890, 2 threads, elapsed0.647 s) from mode `a20`.
  Audit compared all canonical fields to tracked round23 `progress_final.tsv`:
  13/13 exact matches, mismatches `[]`. Examples: idx4 nodes826,857 leaves
  k18:1,k19:2 completions3 Dleaves7 (fixed-binary round23 value); idx7 same Dleaves7;
  idx7890 nodes808,803 leaves k18:26,k19:108 completions134 Dleaves588 exactCalls0
  exactNodes0 capped0 found0. Exact prefix12 totals from
  `regress_a20_prefix12.log`: nodes 9,663,560; leaves k18:2,k19:8 (10
  leaves/completions); Dleaves14; exactCalls0; exactNodes0; capped0; found0. This
  regression specifically confirms the generalized
  mode/array changes did not alter a20 semantics and that both fixes are active.
- Single-thread a21/a22 reruns are in `regress_a21_single_prefix12.tsv`,
  `regress_a21_single_hint.tsv`, `regress_a22_single_prefix12.tsv`,
  `regress_a22_single_hint.tsv` with logs; audit compares them to full multi-thread
  rows as described in §6.

## 9. Scope, conditional lower bound and limits

- **Within this task**, exact finite computation with a single fully fixed homogeneous
  binary over all normalized tuples establishes: no normalized partial-spread trade
  with a=21 exists; no normalized partial-spread trade with a=22 exists. This is
  stronger provenance than round23's mixed certificate: every row of both final
  certificates comes from the same fixed binary, no reachability arguments or
  affected-only reruns are needed.
- **Conditional general lower bound a≥23**: round23 exhaustively excluded a=20 under
  the same normalization; prior tracked results (not reproved here) cover smaller
  sizes; this task exhaustively excludes a=21 and a=22. Conditional on that chain,
  no partial-spread trade of size ≤22 exists. The round22/23 verified a=24 hint gives
  a genuine partial-spread trade at a=24. Therefore **the conditional lower bound is
  a≥23, and the only size below 24 still open is a=23**. Nothing in this task decides
  a=23 (a separate a23 pool was running concurrently per lead), a≤19, or any other
  parameter. Do not state an unconditional absolute classification beyond what the
  cited prior exclusions establish.
- No claim is made about non-partial trades (`n2>0`, etc.), other geometries, or
  general signed-kernel support. No DRAT/LRAT proof log was produced; the negative is
  computational/exact supported by the complete enumeration, invariant proof,
  per-row TSV certificates, fresh positive control, a20 regression and determinism
  checks. Negative rows have `exactCalls=0`; exact-cover recursion depth is not part
  of the main negatives' trust surface, but is validated by the control.

## 10. Stable artifact hashes (also recorded in `results_summary.json`)

- `pback_general.exe` `18e3a1eaf6ceed9db0a3835eb6a0567b410bdb3b52ff632decd8929bf124b966`
- `pback_general.cpp` `4b2c6ef3b792cdee99af80c53c8c76f30e97f1df4793098e98d264866ecb3dd4`
- `progress_a21.tsv` `519c977f0848f4054c04e6027229306d318111dbdac498d8c6566cdc43e9a787`
- `progress_final.tsv` `7acc56b6f126ba4413196c673280e9e6f60c6dc393703fe47464d1df118689e2`
- `progress_a22.tsv` `a91c54b8f79ac29390704bd258e0d7033cd70edb3d8828fc84e289561829f147`
- `progress_a22_final.tsv` `ce74adc26df6b5a7bfda32beab77c63a6ff02a1aa331278b3774b536c1664736`
- `results_summary.json` artifacts section records SHA256 of per-target summaries,
  logs, control/regression/determinism TSVs, README.md and REPORT.md as finally built;
  `results_summary_a21.json` / `results_summary_a22.json` record their raw/final/binary/
  source hashes; `audit_report.json` records the same and audit verdict.
