# task-103 REPORT — partial-backtrack-round23

Scope: NEW scratch only (`scratch/partial-backtrack-round23/`, about 3.1 MB,
gitignored). No commits, no tracked edits. Tracked round22 experiment files
were read only. Timebox: finish around 04:27 JST; heavy run ~10 minutes plus
bug-fix rerun ~100 s.

## 1. Headline

1. **Partial-spread trade a=20 is exhaustively INFEASIBLE under the rigorous
   round22 WLOG normalization** (`P0=line0`; `N` contains lines `1,13,19`
   crossing line0 at points 0,1,2). The search covers all 16,807 completions
   of the remaining five crossing lines. No FOUND, no capped node limit, no
   skipped tuple: `progress_final.tsv` has 16,807/16,807 rows, `missing=[]`.
2. Final sound aggregate (see provenance in §5):
   - C-side DFS nodes **13,200,615,552**; per-tuple nodes 730,146 .. 1,461,072.
   - C-side covers/leaves **54,306**: k=16: **126**, k=18: **8,820**,
     k=19: **45,360** (no other k).
   - completion tries **54,306**; D-enumeration leaves **161,532**;
     `exactCalls=0`; `exactNodes=0`; `capped=0`; `found=0`.
   - 6,342 tuples had at least one C cover; 1,890 tuples had a k<19 leaf
     (the only tuples entering the D-enumeration path).
3. Positive control: the same solver parameterised to TARGET=24 / NN=16
   (`pback_ctrl.exe`) **FOUND** a valid 24-line partial trade at tuple 7,890
   (crossers `[1,13,19,25,31,36,43,51]`). Independently re-verified by
   `verify_control24.py` using `common.verify`: sizes 24/24, incidence
   {0:208, 1:192}, `partial_spread=true`, `disjoint=true`, crossing pairs
   `(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7)`.
4. Three real implementation bugs were found and fixed; one (`dmask`) required
   rerunning 1,890 affected tuples with the fully fixed binary. Details are
   recorded transparently in §4; final coverage is sound by explicit
   unreachable-bug checks plus full affected rerun (§5).

## 2. Verified geometry and normalization (confirming task message)

`geom.txt` is dumped from `common.get_geom()` (canonical
`quotient.geometry(7)` ordering used by round22). Explicit checks
(`explore.py`):

- `lines[0] = (0,1,2,3,4,5,6,7)`; `lines[1] = (0,57,58,59,60,61,62,63)`,
  `lines[0] ∩ lines[1] = {0}` (point0).
- `lines[13] = (1,13,20,27,34,41,48,55)`, `lines[13] ∩ lines[0] = {1}`
  (point1) and `lines[13] ∩ lines[1] = ∅`.
- `lines[19] = (2,355,363,371,372,380,388,396)`, `lines[19] ∩ lines[0] = {2}`
  (point2), skew to lines 1 and 13.
- Pencils through line0's points:
  point0: lines 0..7; point1: 0,8..14; point2: 0,15..21;
  point3: 0,22..28; point4: 0,29..35; point5: 0,36..42;
  point6: 0,43..49; point7: 0,50..56.
- Hence after fixing lines 1,13,19 at points 0,1,2, the remaining crossers are
  7 choices at each of points 3..7: `(22..28, 29..35, 36..42, 43..49, 50..56)`,
  total 7^5 = **16,807** tuples. All candidates were verified skew to
  lines 1,13,19 and pairwise skew across different points (GQ triangle-free).
- The tracked `a24_hint_normalized.json` indeed has N-crossers
  `[1,13,19,25,31,36,43,51]` at points 0..7, which is tuple index 7,890 in the
  mixed-radix enumeration (`a=22+(idx/... )`; concrete crossers output in
  every progress row). Its P has line0 + 23 positive-r lines.

Any normalized partial trade must appear in exactly this tuple set, so the
enumeration is WLOG complete for all partial-spread trades with a>=8 via the
round22 stabilizer-chain proof (G order 138,297,600; transitivity flags).

## 3. Exact decomposition and completeness proof

Fix a tuple of 8 N-crossers. Let Z0 be the 56 points on crossers off line0
(8 crossers x 7 off points; crossers pairwise skew so disjoint).

First, N has exactly 8 crossers (one per line0 point); its remaining 12 lines
`N_extra` are skew to line0 and to all 8 crossers. P has P0=line0 plus 19 lines
skew to line0 and pairwise skew.

Define for each P-candidate line `l` (line skew to line0, 343 candidates)
`r(l) = |points(l) ∩ Z0|`.

1. **C = positive-r P lines.** Every Z0 point lies on one crosser, hence is
   covered by exactly one P line; that line has r>0. Thus C is the set of P
   lines with r>0; C covers Z0 exactly once (P lines pairwise skew), and every
   line of C is one of the 343 candidates. `k=|C|`. The C++ DFS enumerates all
   pairwise-skew sets C covering Z0 exactly: choose an uncovered Z0 point,
   branch over the 7 P-candidate lines through it (columns `cols[i]`, size 7),
   forbid all lines adjacent to already chosen lines (`forbid` union of
   `adj[l]`). `covered` is a 56-bit local mask. A cover with k lines has
   sum r = 56 and NC := points(C) \ Z0 has size 8k-56.
2. **D = r=0 P lines.** The remaining P lines have r=0, i.e. are skew to
   line0 and meet none of the 8 crossers; these are exactly the C12 lines
   (`|C12|=96..126`, verified equal to r=0 candidates). There are
   `d = 19-k` of them. A valid D is a pairwise-skew d-subset of C12, disjoint
   from NC (then it is automatically skew to C because C's points are Z0∪NC).
   Enumerate D subsets with `forbid` union of adjacency sets starting from
   empty `dmask`. At a D leaf let R = points(D), `|R|=8d`.
3. **N_extra exact cover.** `Z1 = NC ∪ R`, size `(8k-56)+8d = 8*19-56 = 96`.
   Every N_extra line is skew to line0 and all crossers, hence is a C12 line;
   it cannot be a D line (P/N disjoint line sets); and all its 8 points lie in
   U_P \ (line0 ∪ Z0) = Z1. Twelve pairwise-skew lines have 12*8=96 distinct
   points, so N_extra exists iff Z1 can be partitioned by 12 C12 lines not in D,
   each fully contained in Z1. `exactCoverN(Z1, Dlines)` builds exactly those
   candidate lines and runs exact cover on the 96 points (MRV branch on the
   remaining point with fewest candidate lines contained in the remainder).
   Early exact rejections when `<12` candidates exist or some Z1 point has no
   candidate account for `exactCalls=0` on all leaves.

Conversely, given C,D,N_extra satisfying these conditions:
- `P = {line0} ∪ C ∪ D` has 1+k+d=20 distinct lines; C and D pairwise skew;
  D vs C point-disjoint (D avoids NC and C12 avoids Z0/line0); line0 skew to
  all C∪D (candidates skew line0). So P is a 20-line partial spread.
- `N = crossers ∪ N_extra`: crossers pairwise skew covering line0∪Z0;
  N_extra C12 lines pairwise point-disjoint on Z1 (hence skew), skew to all
  crossers and line0 (C12 definition); so N is a 20-line partial spread.
- P and N share no line: crossers meet line0 so are not P-candidates; C lines
  meet crossers so are not C12; D and N_extra are both C12 but N_extra
  explicitly excludes Dlines. P covers line0∪Z0∪NC∪R, N covers
  line0∪Z0∪Z1 with Z1=NC∪R: equal union of 160 points, each load 1 per side.
Thus the C++ enumeration accepts exactly the normalized a=20 partial-spread
trades; every leaf was tested with full D enumeration (with `dmask.zero()`) and
exactCoverN. `found=0` across all leaves/tuples is therefore an exhaustive
negative for normalized a=20.

## 4. Implementation and audit trail (bugs)

Solver `pback.cpp` uses 400-bit bitsets over 7 uint64 words, fixed 400x8
geometry loaded from `geom.txt`, OpenMP dynamic scheduling over tuples,
per-tuple progress TSV appended under a critical section (fsync/flush),
and writes any FOUND immediately as JSONL. A final `pback_fixed.exe` is built
from the final `pback.cpp` (TARGET a=20, NN=12).

Bugs encountered, in chronological order:

1. **Tuple enumeration** initially used `for(e=50;e<=55;e++)` (6 values,
   16,807 assertion failed). Fixed to `e<=56` before any search run.
2. **`allowed`/`allowedBS` check**: first version tested
   `adj[forbid]` intersection rather than membership of candidate `l` in the
   forbid line-id set, blocking all second choices (8 nodes on hint tuple).
   Fixed to `!forbid.test(l)` before any real run. Hint tuple then explored
   808,803 nodes with 134 C covers, matching expectations.
3. **exactCoverN recursion pointer** (`Rec::dfs`): the recursion used member
   `rem` still pointing at the original Z1 instead of the local remainder
   `rem2`, so once entered it could never empty the remainder -> possible false
   negatives only. Fixed signature `dfs(int depth, const BS* rem)` and call
   `dfs(depth+1,&rem2)`. Critically, `nExactCalls` is incremented only after
   early candidate-count/point-coverage checks; in the entire search
   `exactCalls=0` for all 16,807 tuples, so this defective recursion was
   **never entered** in any retained prefix row. After the fix, a24 control
   finds a solution (`exactCalls=1`, `exactNodes=16`), proving the engine works.
4. **Uninitialized `dmask`** (initial forbid bitset for D enumeration):
   `completeLeaf` passed member `dmask` into `dfsD` without zeroing it, so
   random stack bits excluded arbitrary C12 lines from D candidates; this
   undercounted D-leaves and could cause false negatives for completions with
   d>0, i.e. k<19. Found via fixed-binary differential recheck of prefix rows:
   idx 4 had old Dleaves 3 vs new 6/7; old snapshot row 7 5 vs new 7; same
   tuple gave 3/5/6 depending on run, while after fix `pback_fixed.exe` gives
   Dleaves=7 identically with 1 and 8 threads. Fixed `dmask.zero()` in
   `pback.cpp` and `pback_ctrl.cpp`. Rebuilt binaries. Hint tuple fixed
   Dleaves=588 (old 380/549 unstable).
   **Impact and repair:** D enumeration runs only when a C cover has k<19
   (d=19-k>0). Recomputing from original rows, exactly **1,890 tuples** have
   any k<19 leaf; all were rerun with `pback_fixed.exe` via `list` mode
   (`affected_indices.txt`) -> `progress_fixed_affected.tsv`:
   - 1,890 rows, 1,508,209,174 nodes, 99.36 s / 16 threads;
   - leaves k16:126, k18:8,820, k19:35,784; completionsTried 44,730;
     Dleaves **161,532**; exactCalls 0; capped 0; found **0**.
   - For all 1,890 affected rows, nodes / leavesByK / completionsTried / capped
     are **identical** between old and fixed runs (0 mismatches). Only Dleaves
     changes: old sum 111,852 -> new 161,532; 1,721 rows increased, 169 equal,
     0 decreased. This is exactly the signature of restoring missed D
     branches; no new solutions appeared. Affected tuple example idx4:
     nodes826,857, k18:1,k19:2, completions3, Dleaves7 (old3).
5. **Found-P output omitted line0** and left last slot uninitialized: a24
   control originally emitted 23 valid non-line0 P lines plus garbage at index
   23. Fixed `foundP[k]=0` (or `foundP[k+d]=0`) in both sources. Main a20 run
   had no FOUND, so no effect on final data; the regenerated control certificate
   now emits all 24 P lines including line0 and verifies ok.

## 5. Sound final coverage (two-part + affected rerun; explicitly not a single homogeneous run)

Files combined by `finalize_results.py`; `progress_final.tsv` has one row per
idx 0..16806 with a `source` column.

| source | idx range / set | rows kept | why sound |
|---|---|---:|---|
| `progress_buggy_exactcover.tsv` (first binary) | 0..9364 | 8,294 | only rows with **no k<19 leaf** kept: D path never entered -> dmask uninitialized value never read; all rows `exactCalls=0` -> exactCoverN recursion never entered. Also `capped=0`, `found=0`. |
| `progress_resume.tsv` (`pback_fixed.exe`, exactCover fix, before dmask fix) | 9365..16806 | 6,623 | same: no k<19 leaf -> D/dmask path never entered; exactCover fix present anyway. `exactCalls=0`, `capped=0`, `found=0`. |
| `progress_fixed_affected.tsv` (final `pback_fixed.exe`, `dmask.zero()`) | 1,890 arbitrary indices | 1,890 | full authoritative rerun of every tuple that can reach D path. All leaves with k16/18/19 re-enumerated with correct empty initial forbid. `exactCalls=0`, `capped=0`, `found=0`. |

Totals verified in `results_summary.json`:
- 8,294 + 6,623 + 1,890 = **16,807** = all tuples, missing=[].
- total nodes **13,200,615,552** (unchanged old vs fixed non-D stats).
- leaves {k16:126, k18:8,820, k19:45,360} = **54,306**.
- completionsTried **54,306**; Dleaves **161,532**; exactCalls **0**;
  exactNodes **0**; capped **0**; found **0**.
- Extrema: max nodes 1,461,072 at idx 9219; min 730,146 at idx 6278.
- The first prefix rows are retained only as raw evidence and labelled in
  `progress_final.tsv` as `prefix_exactCalls0_proven`; `progress_buggy…` is not
  by itself treated as a sound a20 certificate for affected rows.
- `Dleaves_final=161,532` consists of affected rerun sum161,532; unaffected rows
  have Dleaves=0 because d=0/never entered (verified by finalize script).
- No `FOUND` file exists; `verify_found.py` reports nothing to verify.

Honest scope: this is not a homogeneous all-fixed rerun of the other 14,917
tuples; their correctness rests on the explicit unreachability of both bugs
(D path never entered for no-k<19-leaf rows; `exactCalls=0` so exactCover
recursion never entered) plus the 1,890-tuple full fixed rerun. The fixed
binary is deterministic on repeated checks (`all fixed-affected` completed in
one run, no nondeterministic count observed; tuple4 Dleaves7 across1/8 threads;
control Dleaves8593 across repeated runs).

## 6. Positive control a=24

`pback_ctrl.cpp` is `pback.cpp` with compile-time globals `TARGET=24, NN=16`
and widened arrays (`sel[24], foundP/N[24], leavesByK[24], chosen[24]`, output
loops use TARGET). Running

```
pback_ctrl.exe control24 7890 7891 0 0 0 control24_progress.tsv
```

on the normalized a24 hint tuple (idx7890, crossers 1,13,19,25,31,36,43,51)
returned: FOUND tuple 7890; nodes45,617; leaves k20:4,k21:14,k22:47,k23:75
(total140); completionsTried140; Dleaves8,593; exactCalls1; exactNodes16;
elapsed0.034s single thread. Certificate
`control24_progress.tsv.FOUND.json`:

- P = [92,202,281,391,74,352,141,301,242,337,114,191,278,218,314,290,129,393,369,183,326,87,166,0]
- N = [1,13,19,25,31,36,43,51,73,88,115,128,163,188,201,221,280,285,297,312,328,355,370,394]

`verify_control24.py`: `common.verify` ok, sizes [24,24], hist {0:208,1:192},
partial_spread true, disjoint true, crossings at points0..7 exactly
(1,0),(13,1),(19,2),(25,3),(31,4),(36,5),(43,6),(51,7); P0=line0 included.
This validates the exact-cover engine and normalization on a genuine positive;
it is a control only, not an a20 solution. (The known a24 hint is not in the
P24 sub-trade: `a24_subcheck.py` checked all C(24,20)^2 subset pairs and found
0 matching 20-sub-trades.)

## 7. Interpretation and limits

- Under WLOG normalization, **no partial-spread trade of size a=20 exists**.
  This task settles a=20 only under its own exact computation; it does not
  reprove statements about a=19 or any other a, and makes no minimum-size claim.
- Do not overclaim: this says nothing directly about non-partial trades
  (n2>0, k_p>=2) or a>20; no claim about general signed-kernel support is made.
- Negative proof is computational/exact, backed by progress TSV and invariant
  argument; no DRAT/LRAT proof log was produced (not requested). The per-node
  audit is the deterministic C++ search + regression/control checks described.

## 8. Artifacts / hashes

- `progress_final.tsv` SHA256 `a9a7d0d8450f3d39c2f5ded10796ee34c915550b465e8a2a674a417a0b19b9d0` (16,807 rows + header).
- `results_summary.json` SHA256 `696a6aad767736910bc0ab9516f1310cb7bc763d5046144311ec0eca736fca54`.
- `progress_buggy_exactcover.tsv` SHA256 `dffdda9045ab0bda8fd48da507000cf5159bf6df850dd89cdf48a8bc0c2211ef` (9,365 rows, raw prefix).
- `progress_resume.tsv` SHA256 `819cba5cd8b1e1c74defdf33cd61aa1cd4de46b5204afe94b5ef0db0809b2ed8` (7,442 rows, resume).
- `progress_fixed_affected.tsv` SHA256 `a7e0965b925e709b5dcf7148c758153acb3051c6bd833c95f5e96f18f98cfe06` (1,890 rows, fully fixed).
- `pback.cpp` SHA256 `406a4f0317cfa52cc11d665364966befb37cbba330a39e812e10391c07335201` (final source, includes `dmask.zero()`).
- `pback_fixed.exe` SHA256 `e97933733bbb975d2e878d56ccc763c92f9470626e1265dcb2263502ddc48505`.
- `pback_ctrl.cpp` SHA256 `d071d77e410153ff64060a054f88b556fcd28b703533233d79dee4b8a6f03845`.
- `control24_progress.tsv.FOUND.json`, `control24.log`, `control24_progress.tsv`.
- `pback_before_dmask_fix.cpp`, `pback_ctrl_before_dmask_fix.cpp` are archived
  snapshots only (not used for final results).
