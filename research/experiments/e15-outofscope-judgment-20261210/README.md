# e15-outofscope-judgment-20261210

E15: BigInt shared-cycle-algebra CF judgment machine for the 38 out-of-scope
branches (4*Delta' >= 2^53), plus full re-validation of the 57 in-scope
branches against the pinned e12.log. This is the first machine that judges
principal-ness of classes on branches whose discriminant exceeds the float64
safe range, using exact BigInt period algebra instead of per-class cycle walks.

**Amendment (07:05Z session, same day): snapshot memory redesign + wave-2
(24 branches). See the "Amendment" section below. The neither-orbit
(class-level) bound moves 20432 -> 18060 (wave-1) -> 14788 (wave-2).**

**Amendment 2 (~08:00Z session, same day): wave-3 (26 branches). See the
"Amendment 2" section below. The neither-orbit (class-level) bound moves
14788 (wave-2) -> 13368 (wave-3).**

**Amendment 3 (~09:00Z session, same day): wave-4 (28 branches) under the
streaming per-cycle judgment. See the "Amendment 3" section below. The
neither-orbit (class-level) bound moves 13368 (wave-3) -> 12764 (wave-4).**

## What the machine is

Per branch, every class is switched (phase A+B1) into its reduced CF state
(hp/hq, hit bookkeeping, per-prime mod-l transfer vectors). Classes whose
reduced entry states coincide share one cycle; the machine walks each
**distinct cycle once** in BigInt, matching all pending entry states during
the walk, and records events (|Q|=1 states), per-prime transfer matrices T,
event CP matrices, and 1024-step stride-prefix snapshots. Judgment is then
algebraic: v = CP_j * T^(k+wrap) * CP_pi^-1 * v_r evaluated per event per
prime, over a window of r + 2*lambda + 128. Constructions are pure BigInt
(e15ConstructAt) and are verified in-machine by four checks: the Pell equation
alpha^2 - D*gamma^2 = N, gcd(alpha,gamma)=1, the congruence alpha = z*gamma
(mod M), and aL | g*alpha.

Differential verification: for lambda <= 256 every class is judged both by
direct walk (e13CF semantics) and by the algebra path, and the two must agree
(diffAlg=0/N in the run logs). For 500000 >= lambda > 256 the first class of
each branch is additionally cross-verified by a direct walk (firstClsDirect).

## Provenance

`scripts/make_e15.py` regenerates `e15_outofscope_judgment.js` byte-identical
from the sha256-pinned `e11_corelock.js` (41291ee2, e11-corelock kit) and
`e13_block.js` (118281a6, e13-constructive-points kit), splicing e13 lines
1..382 (boundary asserted: line 381 closes e13CensusCat, line 382 is the
empty separator, line 383 starts S7a) ahead of `e15_block.js` +
`e15_main.js` + `e15_sections.js`. The prefix re-runs e11's S0-S6 verbatim
(all 8 input blob pins, census reproduction, core-lock, point-level checks;
E11_TOTAL_BAD=0) and provides the e13 machinery and the pinned e12.log rows.

Run protocol (wave-1, original publication, ~200 s per run; wave-2 amendment
~10.3 min per run):

```
NODE_NO_WARNINGS=1 node scripts/e15_outofscope_judgment.js <input_dir_with_the_8_pinned_inputs>
```

Wave-1: run1 == run2 byte-identical (sha256 9a014fd6..., 34,216 B each), exit
0 x2, E15_TOTAL_BAD=0. Wave-2 (amendment): run3 == run4 byte-identical
(sha256 1015c7c0..., 55,456 B each), exit 0 x2, E15_TOTAL_BAD=0. A parallel
session also re-executed the wave-1 kit on a second host (746b7551, 8/8 files
byte-exact).

## Results

### S1: in-scope re-validation (57 branches)

57/57 branches reproduce the pinned e12.log machine columns exactly:
classes, DEAD, live, hardFpp, D2, D3, boundD3, principal-live, census
main/flip/both/neither, unrealized-live, unresolved=0. Internal sums: exact
neither 412 (e12: 412), boundD3 5032 (e12: 5032).

**Erratum (carried over from e14, here made explicit in the log line): the
e12 `cycle` column is NOT the machine's max cycle length.** For
pos(12385,109) the e12 row says cycle=1273422 while the true per-branch cycle
census is {635311, 636773, 1270614, 1273422} over 1296 classes (4 distinct
cycles, matched in 1.6 s of BigInt walking); e13CF itself returns lam=26 for
the pos(37,1) class-0 calibration where e12 says cycle=14. The e12 cycle
column corresponds to a sqrt(D)-period-like quantity (often 2x the largest
reduced-cycle lambda, sometimes other multiples) and is not compared by S1.
All *machine* columns match on all 57 branches.

### S2: wave-1 out-of-scope judgment (13 branches)

Selected by the session lambda measurements (data/lambda-measurements.jsonl):
the 13 out-of-scope branches with representative-class lambda <= 1.5M.
7560 classes judged, unres=0, diffAlg=0 everywhere, boundD3 2440 -> exact
neither 68, constructions 33 (125 skipped: firstPrimHit > 25000 cap, kept as
bound). Per branch (pl = principal-live, census main/flip/both/neither):

| branch | classes | boundD3 | pl | neither | maxlam | constr |
|---|---|---|---|---|---|---|
| neg(33973,17876) | 432 | 114 | 1 | 0 | 22 | 1 |
| neg(46804,28013) | 594 | 204 | 1 | 0 | 32 | 1 |
| pos(21865,3074) | 81 | 24 | 1 | 0 | 24 | 1 |
| neg(13108,9113) | 198 | 36 | 10 | 4 | 3650 | 10 |
| neg(10996,7877) | 252 | 54 | 7 | 0 | 51436 | 2 |
| neg(24373,12356) | 1296 | 486 | 21 | 14 | 240124 | 3 |
| pos(28225,1261) | 1296 | 400 | 18 | 6 | 339820 | 1 |
| neg(8465,8356) | 594 | 204 | 30 | 18 | 439764 | 4 |
| pos(53954,5017) | 162 | 4 | 4 | 0 | 681414 | 1 |
| neg(67076,46693) | 144 | 18 | 3 | 0 | 827164 | 2 |
| pos(53353,1405) | 1782 | 688 | 20 | 4 | 1314868 | 3 |
| neg(36037,18721) | 135 | 48 | 2 | 0 | 1313790 | 2 |
| pos(10933,3265) | 594 | 160 | 40 | 22 | 1464192 | 2 |

Nine explicit neither-point certificates (branch, class#, g, z, alpha, gamma,
firstPrimHit) are printed in the run logs with hundreds-to-thousands of
digits; each satisfies the four in-machine checks and is independently
re-checkable from the printed values alone.

### S3: neither-orbit bound arithmetic (wave-1)

neither-orbit (class-level) bound: 20432 -> **18060** = e12 judged-57 exact
neither 412 + wave-1 exact neither 68 + kept boundD3 17580 on the 25
remaining unjudged out-of-scope branches. (The e12-era decomposition was 412
+ 20020 over 38 unjudged branches.)

## Amendment (wave-2 + snapshot memory redesign, 2026-12-10 ~07:05Z)

### Memory redesign: aMod -> stride-aligned state snapshots

The wave-1 machine kept the full per-step a-sequence per prime per cycle
(aTmp JS array + aMod = Int32Array(lambda) x np), i.e. O(lambda * np)
memory. On neg(252601,127513) (6 distinct cycles {15.6M x4, 7.8M x2}, np=5)
this reaches ~1.5 GB and the process was killed by the cgroup limit (exit
137, observed directly in the wave-2 design session; cgroup oom_kill,
not the harness). The amendment removes aMod/aTmp entirely (and the dead
pre-match variant e15WalkCycle): the cycle walk now records
snapP/snapQ[k] = the CF state at position k*1024, aligned with
strideCP[t][k] = CP_{k*1024}, where **index 0 is the entry state pushed
before the loop** (without this initial push, branches with lambda < 1024
crash in e15CPat because base=0 has no snapshot). e15CPat reconstructs the
final <=1023 steps of CP_pi by an exact BigInt re-walk from the snapshot
state. Memory is O(lambda/1024); the former OOM branch now judges fully.

Regression evidence: the redesigned machine (before and after the wave-2
parameter change) reproduces the published wave-1 run1 byte-identically
(sha256 9a014fd6...); in the wave-2 run logs the first 156 lines differ from
the wave-1 log only in the S2 header line, and S1 stays 57/57.

### S2 wave-2: 24 branches (E15_MU_CAP raised 2M -> 20M)

11 mid-lambda branches added (lambda ascending by the session measurements):
neg(128644,98093), pos(9962,6997), pos(11629,1369), neg(54793,38132),
pos(43165,397), pos(46705,24578), neg(142297,72164), pos(121138,35369),
pos(67405,17077), neg(286117,199172), neg(252601,127513). A new in-loop
check requires unres=0 per judged branch. Totals over the 24 branches:
17,757 classes judged, unres=0, diffAlg=0 everywhere, boundD3 6030 ->
exact neither 386 (wave-1 68 + 318 new), constructions 50 (702 skipped:
firstPrimHit > 25000 cap, kept as bound). New branches (pl = principal-live):

| branch | classes | boundD3 | pl | neither | maxlam | constr |
|---|---|---|---|---|---|---|
| neg(128644,98093) | 1296 | 486 | 3 | 0 | 809376 | 1 |
| pos(9962,6997) | 27 | 4 | 6 | 2 | 2272414 | 1 |
| pos(11629,1369) | 1782 | 688 | 180 | 110 | 3427390 | 3 |
| neg(54793,38132) | 2160 | 858 | 24 | 12 | 3982956 | 1 |
| pos(43165,397) | 1734 | 720 | 216 | 118 | 4746006 | 4 |
| pos(46705,24578) | 81 | 24 | 3 | 0 | 4912950 | 1 |
| neg(142297,72164) | 990 | 372 | 40 | 22 | 8177694 | 1 |
| pos(121138,35369) | 27 | 4 | 6 | 2 | 9904942 | 1 |
| pos(67405,17077) | 858 | 272 | 90 | 44 | 11123314 | 1 |
| neg(286117,199172) | 432 | 114 | 2 | 0 | 11548550 | 2 |
| neg(252601,127513) | 810 | 48 | 24 | 8 | 15643248 | 1 |

The former OOM branch neg(252601,127513) judges completely (810 classes, 6
distinct cycles, maxlam 15,643,248, unres=0). Three further explicit
neither-point certificates are printed in the wave-2 run logs (12
neither-point lines total across the 24 branches; every construction is
verified in-run by the four checks).

### Cross-validation vs the parallel direct-walk kit (K2040)

A parallel session published an independently designed direct BigInt
walk machine (e15-bigint-oos-branches-20261210, K2040) judging 18
out-of-scope branches (bound 20432 -> 16968). Its judged set is a strict
subset of this kit's 24 branches, and all 18 overlapping branches agree
exactly on neither counts (110/22/18/14/6/4/4/2/2 on the nine non-zero
branches, 0 on the rest) - a fully independent two-machine agreement on
every overlapping branch. The operative neither-orbit bound is therefore
this kit's 14788 (the superset judgment). The K2040 README's listed
next-step candidates (neg(286117,199172), pos(67405,17077),
neg(142297,72164), pos(43165,397), neg(54793,38132)) are all already
judged by this wave-2.

Wave-2 runs: output/run3/e15.log == output/run4/e15.log byte-identical
(sha256 1015c7c0..., 55,456 B each), exit 0 x2, stderr empty,
E15_TOTAL_BAD=0, ~10.3 min per run (06:43:54Z -> 06:54:15Z -> 07:04:36Z).
The regenerated e15_outofscope_judgment.js is 79,187 B (96bf5911...),
reproduced by make_e15.py from the pinned e11/e13 blocks plus the amended
e15_block/e15_main/e15_sections.

### S3 (amendment): neither-orbit bound arithmetic

neither-orbit (class-level) bound: 18060 -> **14788** = e12 judged-57 exact
neither 412 + wave-2 exact neither 386 + kept boundD3 13990 on the 14
remaining unjudged out-of-scope branches. S3 now asserts remaining == 13990;
the arithmetic is 20020 - 2440 (wave-1) - 3590 (the 11 added branches'
boundD3, independently summed from data/out-of-scope-38-branches.jsonl).
The run log also states the full chain 20432 -> 18060 -> 14788.

### MANIFEST input-pin erratum (fixed this amendment)

The wave-1 MANIFEST note line for e3_search-3.log carried a corrupted tail
(identical to the e10.log pin's last 27 hex chars, a transcription slip).
The correct pin, enforced at runtime by the spliced e11 S0 (and verified by
every run), is
e92bbba886726a1242a1fa193663844205c2b719ca81e31d623645d24f2362ec. The
MANIFEST now carries the correct value; no run ever used the wrong pin.

## Amendment 2 (wave-3, 2026-12-10 ~08:00Z)

### Scope decision from the wave-3 probe

A probe run first (same machine, E15_MU_CAP=400M, 4-branch instrumented
variant with per-cycle timing/RSS logging) measured the four
large-lambda candidates: pos(48281,11237) and pos(247253,18833) judge
completely (unres=0) in 37.8 s / 129.8 s at <= 170 MB RSS, but
pos(823021,1537) exhausted the V8 heap (~528 MB, "Ineffective
mark-compacts") after 13 completed distinct cycles totaling 1,163M
walked steps (census incomplete; np=4, cycle sizes 68.4M..136.9M). Root
cause: the walk-then-judge design retains every cycle's stride-snapshot
data (O(sum lambda/1024)) until the single judgment pass, and this
branch has many more distinct cycles than the wave-2 OOM branch
neg(252601,127513) (6 cycles, ~78M steps total, fixed by the snapshot
redesign). Wave-3 therefore judges the two completed branches;
pos(823021,1537) + pos(45901,40933) move to a wave-4 with per-cycle
streaming judgment (design implemented and regression-verified, see the
session log).

### S2 wave-3: 26 branches (E15_MU_CAP raised 20M -> 400M)

Two large-lambda branches added: pos(48281,11237) (representative
lambda 26,869,039; 4 distinct cycles {26,869,038 / 26,870,372 /
13,425,193 / 13,434,533}, np=3) and pos(247253,18833) (68,046,943; 4
distinct cycles {34,011,715 / 34,023,671 / 68,040,280 / 68,046,942},
np=4). The E15_MU_CAP raise is source-inert for the judged set (its
three use sites are the reduced-walk mu cap with observed mu <= 2, and
two direct-path step caps that only apply to lambda <= 256 classes whose
windows are < 10^3 steps). Machine evidence: run5 differs from the
published wave-2 run3 (1015c7c0) in exactly 8 diff lines - the S2
header, the two new W lines, and the two S3 summary lines; all 156
prefix lines (S0-S6, S7pre, S1 57/57) and all 24 wave-2 branch
judgments with their certificate lines are byte-identical.

Totals over the 26 branches: 21,897 classes judged, unres=0, diffAlg=0
everywhere, boundD3 7726 -> exact neither 662 (wave-2 386 + 276 new),
constructions 53 (1,163 skipped at the 25k firstPrimHit cap, kept as
bound). New branches (pl = principal-live):

| branch | classes | boundD3 | pl | neither | maxlam | constr |
|---|---|---|---|---|---|---|
| pos(48281,11237) | 1386 | 432 | 140 | 70 | 26870372 | 2 |
| pos(247253,18833) | 2754 | 1264 | 324 | 206 | 68046942 | 1 |

No neither class on the two new branches has a construction within the
25k firstPrimHit cap (constrSkip 138 / 323), so no new neither-point
certificate lines appear; the 70 / 206 are exact census counts
(unrealized-live classes failing principal-ness on both parities), not
constructions.

### S3 (amendment 2): neither-orbit bound arithmetic

neither-orbit (class-level) bound: 14788 -> **13368** = e12 judged-57
exact neither 412 + wave-3 exact neither 662 + kept boundD3 12294 on
the 12 remaining unjudged out-of-scope branches. S3 now asserts
remaining == 12294; the arithmetic is 20020 - 2440 (wave-1) - 3590
(wave-2) - 1696 (the two wave-3 branches' boundD3, independently summed
from data/out-of-scope-38-branches.jsonl).

Wave-3 runs: output/run5/e15.log == output/run6/e15.log byte-identical
(sha256 768d8369..., 55,936 B each), exit 0 x2, stderr empty,
E15_TOTAL_BAD=0, ~13 min per run (07:44:38Z -> ~07:57Z -> ~08:12Z,
setsid background pair). The regenerated e15_outofscope_judgment.js is
79,248 B (26a91c57...), reproduced by make_e15.py from the pinned
e11/e13 blocks plus the amended e15_block/e15_sections.

## Data files (session measurements, not part of the run1/run2 artifact)

- `data/out-of-scope-38-branches.jsonl`: all 38 out-of-scope branches
  (4*Delta' >= 2^53), D-ascending, with per-branch hardFpp/D2/D3/boundD3/
  nLive from the e11 dump (95/95 bound match, E11_TOTAL_BAD=0). boundD3 sum
  = 20020, matching e12.log line 156.
- `data/lambda-measurements.jsonl`: representative-class CF period lambda
  per branch, measured this session by a deterministic step-cap BigInt walk
  (feas4 method: walk the reduced CF until state recurrence; ~10M steps/s).
  29 branches attempted, 28 measured (lambda 5 .. 171,635,415), 1 timeout
  (pos(2062141,205), lam=-1). NOTE: these are representative-class periods;
  the per-branch maxlam in the run logs (max over all classes' cycles) is a
  different and generally larger quantity (e.g. neg(24373,12356): measured
  239365, maxlam 240124).
- Session observation (probe_mu): all probed classes enter the reduced
  state within mu <= 2 steps after the switch, motivating the shared-cycle
  design (per-branch BigInt walking cost is a few distinct cycles, not one
  walk per class).

## Scope and status

- Wave-4 covers 28 of 38 out-of-scope branches; 10 remain unjudged (kept
  boundD3 11622): the measurement timeout pos(2062141,205) (boundD3 2144)
  and 9 unmeasured branches (largest boundD3: pos(2026009,53353) 3216,
  pos(471745,99793) 2144, neg(1338397,1020548) 1770). Branches whose
  period exceeds the 400M walk cap need a constructive e16 design rather
  than more walking.
- 11x11 empty-board outcome: UNKNOWN. This kit changes no verdict; verdicts
  are NOT consumed; WIN/LOSS adjudication is chain-owner-only. pn/dn and
  solved counts are not distances or outcomes.
- check.py/build.py not run (no repo checkout in this environment; standing
  disclosure). Author computer unreachable this session.

## Publication record (post-push fetch-back)

Amendment pushed in three commits (27289b08 scripts, 9272700f outputs+docs,
f8d4ddd9 K2039+session log). Post-push fetch-back re-downloaded all 11
amended/published files and verified them byte-exact against the local
staging copies (11/11, cmp-clean; run3/run4 logs re-hash to 1015c7c0...).
This note is itself the only post-push addition; the MANIFEST README line
was re-pinned accordingly.

## Amendment 2 publication record (post-push fetch-back)

Amendment 2 pushed in four commits (ef81a0ed scripts, 3f5adc81
run5/run6 outputs, b00e1731 README+MANIFEST, 9a047b5b K2039+session
log). Post-push fetch-back re-downloaded all 10 amended/published
files and verified them byte-exact against the local staging copies
(10/10, cmp-clean; run5/run6 logs re-hash to 768d8369..., scripts
re-hash to 8bb8b321/62f8a7f1/b0a9df9b/26a91c57..., K2039 to
91c265d2..., session log to eca86638...). The streaming rewrite
(wave-4 design) passed its regression gate after the pushes: its
full-kit stdout is byte-identical to the published run5 (768d8369,
~27 min on 1 core; first attempt environment-killed after 22/26 W
lines already confirmed identical). This note is itself the only
post-push addition; the MANIFEST README line was re-pinned
accordingly.
## Amendment 3 (wave-4): streaming per-cycle judgment of the two largest-lambda branches

**Amendment 3 (~09:00Z session, same day): wave-4 (28 branches). See the
"Amendment 3" section below. The neither-orbit (class-level) bound moves
13368 (wave-3) -> 12764 (wave-4).**

The wave-3 amendment left pos(823021,1537) and pos(45901,40933)
(measured representative lambda 136.9M / 171.6M) unjudged because the
walk-then-judge design retains every distinct cycle's stride-snapshot
data (strideCP/snapP/snapQ/events/CPev/T, memory O(sum-lambda/1024))
until one judgment pass after all walks; the wave-3 probe watched
pos(823021,1537) exhaust the V8 heap (~528 MB) after 13 completed
cycles (1,163M walked steps).

### The streaming design (new scripts, published blocks unchanged)

- `scripts/e15_main_stream.js` (NEW): the wave-4 driver. After each
  cycle walk completes (identical deterministic group order; the cycle
  walker `e15WalkCycleMatch` is the published implementation verbatim),
  all classes of that cycle's groups are judged immediately
  (`judgeOne`, per-class logic identical to the published judgment
  loop) and the cycle object is released before the next walk. Peak
  memory is O(max-lambda/1024): one cycle's snapshots (~65-80 MB for a
  171.6M-step cycle) instead of the sum over all cycles.
- Output equivalence: every W-line aggregate is an order-independent
  sum or max; the neither-point certificate lines are sorted by the
  total order (fph, class-index); each class's judgment depends only
  on its own cycle's data and its entry state. So the judgment schedule
  change cannot alter the output. This is machine-verified by the gate
  below, not just argued.
- `scripts/make_e15w4.py` (NEW): regenerates `e15w4_gate.js` (published
  wave-3 sections: the 26-branch regression gate) and `e15w4_wave4.js`
  (wave-4 sections: 28 branches) from the four sha256-pinned published
  blocks (e11_corelock 41291ee2, e13_block 118281a6, e15_block 8bb8b321,
  e15_sections 62f8a7f1; e13 splice boundary asserted at line 382,
  exactly as make_e15.py). The published wave-3 script and its
  make_e15.py provenance are untouched: run5/run6 remain reproducible
  from the published files.
- `scripts/e15_sections_w4.js` (NEW): S2 extended to 28 branches
  (pos(823021,1537), pos(45901,40933) appended), S3 remaining assert
  updated to 11622 (arithmetic: 20020 - 8398, independently summed from
  data/out-of-scope-38-branches.jsonl).

### Regression gate (streaming vs published run5)

`e15w4_gate.js` re-executed the full kit (S0-S7pre + S1 57/57 + wave-3
26 branches): stdout byte-identical to the published run5
(768d8369..., 55,936 B), exit 0, stderr empty, E15_TOTAL_BAD=0, ~14.5 min wall (09:09-09:24Z, setsid background, 1 core; log re-hashes to 768d8369...).

### Wave-4 results

run7 == run8 byte-identical (sha256 5fcecbdfd12b5e7ef8fddfcad55947e2ee2e66a495156708015dfb20d2210a8f, 56,638 B each, exit 0 x2,
E15_TOTAL_BAD=0; ~38 min per run, 09:24-10:02Z / 10:04-10:42Z, setsid
background pair on 1 core; stderr diagnostics E15_STREAM_DIAG=1 also
byte-identical, 206,164 B each). The wave-4 run differs from the
published run5 in exactly 9 lines: the S2 header, the two new W lines,
one new neither-point certificate line, and the two S3 summary lines;
all 156 prefix lines (S0-S7pre, S1 57/57) and all 26 wave-3 branch
judgments with their certificate lines are byte-identical.

New branch rows (W lines):

- pos(823021,1537): classes 1296, DEAD 486, live 720, hardFpp 438,
  D2 38, boundD3 400, pl 36, census 6/6/0/**24**, unreal 684, maxlam
  136,920,706, maxwin 273,841,554, unres=0, constr 1 / skip 35,
  diffAlg 0/0. Cycle census (16 distinct cycles, 1,643M walked steps):
  68,463,905 / 68,447,753 x2 / 68,455,683 / 136,901,240 x2 /
  136,912,406 (events=1) / 136,888,438 / 68,471,761 x2 / 68,451,643 /
  68,452,747 / 136,918,474 / 136,915,356 x2 / 136,920,706. The
  walk-then-judge design OOMed at 13 cycles; the streaming design
  judged all 16 with peak RSS ~48 MB.
- pos(45901,40933): classes 858, DEAD 234, live 576, hardFpp 284,
  D2 12, boundD3 272, pl 90, census 22/22/2/**44**, unreal 486, maxlam
  171,635,414, maxwin 343,270,970, unres=0, constr 3 / skip 87,
  diffAlg 0/0. Cycle census (4 distinct cycles, 515M walked steps):
  85,790,663 / 85,811,263 / 171,635,414 (events=1) / 171,591,032.
  One neither-class construction within the 25k firstPrimHit cap:
  class#416, g=3, z=46992144606375075,
  alpha=9481384180055859555143593870074221486666607148649905155,
  gamma=1679661652191800918577617095395607598329852193 (fph=37, 55
  digits; Pell/gcd/congruence/aL checks verified in-run).

neither-orbit (class-level) bound: 13368 -> **12764** = 412 + 730
exact neither (wave-3 662 + 68 new) + kept boundD3 11622 on the 10
remaining unjudged out-of-scope branches. S3 asserts remaining == 11622
(arithmetic: 20020 - 8398, independently summed from
data/out-of-scope-38-branches.jsonl).

### Scope and status after wave-4

- Wave-4 covers 28 of 38 out-of-scope branches; 10 remain unjudged
  (kept boundD3 11622): the measurement timeout pos(2062141,205)
  (boundD3 2144) and 9 unmeasured branches (largest boundD3:
  pos(2026009,53353) 3216, pos(471745,99793) 2144,
  neg(1338397,1020548) 1770). Branches whose period exceeds the 400M
  walk cap need a constructive e16 design rather than more walking.
- 11x11 empty-board outcome: UNKNOWN. This kit changes no verdict;
  verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
  pn/dn and solved counts are not distances or outcomes.
- check.py/build.py not run (no repo checkout in this environment;
  standing disclosure). Author computer unreachable this session.

## Amendment 3 publication record (post-push fetch-back)

Amendment 3 pushed in three commits (d1d9d57f scripts, ecaaceae
run7/run8+census+README+MANIFEST, 8d2926a0 K2039 rev 3+session log).
Post-push fetch-back re-downloaded all 10 amended/published files and
verified them byte-exact against the local staging copies (10/10,
string-exact through the same UTF-8 path; run7/run8 logs re-hash to
5fcecbdf... 56,638 B each, census to b5ca1780..., scripts to
626d24c6/38411625/ced3ac8c..., K2039 rev 3 to df6cbd70..., session
log to 8419a387...). The commit chain showed no interleaved parallel
pushes (d1d9d57fa9 -> ecaaceaee1 -> 8d2926a016 directly on top of
5717e6a4c0). This note is itself the only post-push addition; the
MANIFEST README line was re-pinned accordingly.

## Amendment 4 (wave-6a/6b): the wave-4 timeout branch pos(2062141,205) - full period census and exact streaming judgment - plus the census-feasible branch pos(313921,113797)

**Amendment 4 (~1230Z session, same day): wave-6a (the wave-4
lambda-measurement timeout branch) and wave-6b (the census-feasible
branch). The neither-orbit (class-level) bound moves 12764 (wave-4)
-> 10966 (wave-6a) -> 10326 (wave-6b). A companion parallel session
(wave-5b) judges pos(2026009,53353) under an independent accounting;
the two amendments compose.**

### The timeout diagnosis (full period census)

The wave-4 lambda measurement of pos(2062141,205) returned lam=-1
(timeout at the 400M walk cap). `scripts/my_e15census.js` (NEW; sha256
2f6f774b9e1e851336d14a90062934b9f73ac0fe0f2a5e0be2a9a8d0cd6f4e0c =
the pinned e11_corelock.js head-1513 + a lean census tail:
`scripts/base_head.js`, `scripts/my_tail.js`) walks every distinct
cycle of a branch to completion with no matrices or snapshots and
assigns every group (deterministic order, same enum semantics as
e15JudgeBranch; the e11 out-of-scope-38 table cross-checks all
columns, MY_TOTAL_BAD=0):

- pos(2062141,205): classes=4284 DEAD=918 live=3168 hardFpp=2242 D2=98
  D3=0 boundD3=2144 primUnion=4 groups=4284 unresReduce=0.
  **Exactly 4 distinct cycles**: lam=438,332,491 (810 groups) /
  438,216,049 (720) / 876,556,598 (1458) / 876,491,642 (1296);
  sum-lambda 2,629,596,780; all 4284 groups assigned, remaining 0,
  exceeded=false (418.8s, ~6.2M/s lean).
- **Diagnosis**: the timeout was purely the 400M cap - the smallest
  cycle is 438,216,049 > 400M. All periods are finite; maxlam
  876,556,598. No e16 design is needed for this branch:
  E15_WALK_CAP=900000000 suffices for the streaming judge.

### Census of the other unjudged branches (e16 triage)

All 8 unjudged branches were censused by the same script
(`data/census-*.log`; MY_MODE=first walks only each branch's first
cycle, cap 2G):

| branch | boundD3 | period census | judgment class |
|---|---|---|---|
| pos(2062141,205) | 2144 | FULL: 4 cycles {438332491 (810), 438216049 (720), 876556598 (1458), 876491642 (1296)}, sum-lambda 2,629,596,780, all 4284 groups | judged (wave-6a) |
| neg(1338397,1020548) | 1770 | partial: cycle#1 lam=1,107,293,354 (72 grp/75 cls); cycle#2 passed 800M steps at ~50/3857 groups, so sum-lambda is est. tens of G | e16 required |
| pos(301729,60817) | 896 | FULL: 180 cycles, lam in [14,091,095, 28,216,948], sum-lambda 3,807,232,302, all 14,688 groups | feasible (~70 min/run); wave-6c candidate |
| pos(313921,113797) | 688 | FULL: 6 cycles, lam in [154,345,498, 154,371,836], sum-lambda 926,137,584, all 1746 groups | judged (wave-6b) |
| neg(2992580,1533781) | 474 | cycle#1 lam > 2,000,000,001 (EXCEEDED at cap 2G, 54/1050 groups) | e16 required |
| pos(639097,575521) | 152 | cycle#1 lam=484,088,358 (38/624 groups; 16+ cycles, sum-lambda ~8G est.) | e16-class (long) |
| neg(17305348,12046613) | 114 | cycle#1 lam > 2,000,000,001 (EXCEEDED, 22/16882 groups) | e16 required |
| pos(8875105,825266) | 24 | cycle#1 lam > 2,000,000,001 (EXCEEDED; smallest branch, 81 classes) | e16 required |

Triage: 3 of the 8 branches are reachable by the current streaming
judge (2062141 and 313921 judged in this amendment; 301729 a ~70
min/run wave-6c candidate); 5 need the constructive e16 design
(per-cycle or sum-lambda beyond any reasonable walk cap).

### Wave-6a judgment (new scripts, published blocks unchanged)

- `scripts/make_e15w6a.py` (NEW): regenerates `e15w6a_wave6a.js`
  (84,594 B, sha256 9a5dfcd89696ada0bb1fbb32a378299b5d4be2c308a37de0bde7b05fd7e25582)
  from the sha256-pinned published blocks (e11 41291ee2, e13_block
  118281a6, e15_block 8bb8b321, e15_sections_w5-s1src 0b065ea8) plus
  `scripts/e15_main_stream_fast.js` (c1216a87e3aed8ac473ad129847739d3e63188046dc00e88f0e12fcdcec9f3c6;
  the parallel session's fast streaming driver - nested-BigInt-Map
  cycle bookkeeping with a graceful E15_WALK_CAP timeout - whose
  regression gate re-executed the published wave-3 26-branch kit
  byte-identical to run5, 768d8369; splice boundary asserted at line
  382, exactly as make_e15.py).
- `scripts/my_sections_w6a.js` (NEW): S1 = the published 57-branch
  regression verbatim; S2 = the single branch pos(2062141,205) with
  construct=true under E15_WALK_CAP=900000000 (>= maxlam 876,556,598);
  S3 asserts e15WBound===2144 and remaining===9478 (independent
  accounting: 20020 - 8398 published judged - 2144; the 9478 kept
  boundD3 = 5360 wave-5 pending + 4118 six smaller unjudged).
- Cross-validation: the streaming judge's per-cycle census lines
  (lam/groups per cycle) reproduce the lean census exactly
  (438,332,491/810, 438,216,049/720, 876,556,598/1458,
  876,491,642/1296, the last with events=1) - two independent walk
  implementations agree on every cycle.

### Wave-6a results

- pos(2062141,205): classes 4284, DEAD 918, live 3168, hardFpp 2242,
  D2 98, D3 0, boundD3 2144, pl 504, census 78/78/2/**neither 346**,
  unreal 2664, maxlam 876,556,598, maxwin 1,753,113,348, unres=0,
  constr 1 (a non-neither class; neitherConstr is empty, so all 346
  are exact census counts) / skip 503, diffAlg 0/0.
- **neither-orbit (class-level) bound: 12764 -> 10966** = 412 + 730
  published exact neither + 346 + kept boundD3 9478 (9 branches).
  S3 asserts remaining == 9478 (arithmetic: 20020 - 8398 - 2144).

### Wave-6b judgment and results

- `scripts/make_e15w6b.py` + `scripts/my_sections_w6b.js` (NEW):
  same six pins as wave-6a; S2 = the single branch
  pos(313921,113797) (construct=true, E15_WALK_CAP=900000000 >=
  maxlam 154,371,836); S3 asserts e15WBound===688 and
  remaining===8790 (arithmetic: 20020 - 8398 - 2144 - 688), with the
  wave-6a exact neither 346 pinned as a constant from its run pair.
  Generated `e15w6b_wave6b.js` (84,827 B, sha256
  38922e4058eee9c91d219c56447ea6d6ea4258bb142976650c92cc96b5f5db92).
- pos(313921,113797): classes 1782, DEAD 486, live 1152, hardFpp
  756, D2 68, D3 0, boundD3 688, pl 72, census 12/12/0/**neither
  48**, unreal 1080, maxlam 154,371,836, maxwin 308,743,817, unres=0,
  constr 1 (non-neither class; all 48 are exact census counts) /
  skip 71, diffAlg 0/0. All six streaming cycle lines reproduce the
  lean census exactly (154,362,012/307, 154,353,376/236,
  154,371,836/356, 154,350,290/280, 154,354,572/315, 154,345,498/252).
- **neither-orbit (class-level) bound: 10966 -> 10326** = 412 + 730 +
  346 (wave-6a) + 48 + kept boundD3 8790 (8 branches).

### Coordination with the parallel wave-5 lane

- The parallel session's part-1 push (13:49Z) published the wave-5r
  sections (`scripts/e15_sections_w5.js`, 29 branches: wave-4 28 +
  pos(313921,113797), S3 remaining=10934 under an independent
  accounting from the wave-4 baseline that does not subtract
  pos(2062141,205)). **pos(313921,113797) is therefore judged by both
  lanes**: when their run pair lands, its W line cross-validates this
  amendment's neither=48 (their driver is the published wave-4
  e15_main_stream.js, a third independent implementation for that
  branch). The composed accounting after both amendments is the one
  asserted here: 30 branches judged, kept boundD3 8790.
- `scripts/e15_sections_w5-s1src.js` (NEW, sha256
  0b065ea8647e29ed0555f8409c771e5960ee0883b5f93b7ee49f9906d10b7b89,
  5,414 B) restores the 30-branch wave-5 draft sections that
  make_e15w5.py's reconstruction note records as lost to an
  execution-host restart (wave-4 28 + pos(2026009,53353) +
  pos(471745,99793), S3 remaining=6262). This session's staging held a
  byte-exact copy. Its lines 1-21 (S1) are byte-identical to the
  published e15_sections_w5.js, and the wave-6a/6b generators pin it
  as their S1 source.

### Scope and status after wave-6a/6b

- Wave-6a/6b cover 30 of 38 out-of-scope branches (28 published +
  pos(2062141,205) + pos(313921,113797)); 8 remain unjudged (kept
  boundD3 8790): pos(2026009,53353) 3216 and pos(471745,99793) 2144
  (the parallel wave-5b lane, independent accounting), and the six
  census-triaged branches (largest neg(1338397,1020548) 1770,
  pos(301729,60817) 896 - the only remaining walk-feasible one,
  neg(2992580,1533781) 474, pos(639097,575521) 152,
  neg(17305348,12046613) 114, pos(8875105,825266) 24). The five
  e16-class branches need a constructive checkpoint/resume or
  per-cycle decomposition design rather than longer walks.
- 11x11 empty-board outcome: UNKNOWN. This amendment changes no
  verdict; verdicts are NOT consumed; WIN/LOSS adjudication is
  chain-owner-only. pn/dn and solved counts are not distances or
  outcomes.
- check.py/build.py not run (no repo checkout in this environment;
  standing disclosure). Author computer unreachable this session.

## Amendment 5 (wave-5r run pair: third-implementation cross-validation of pos(313921,113797))

The parallel wave-5 lane's run pair, anticipated in the coordination
section of Amendment 4, has landed. wave-5r = the published wave-4 28
branches + pos(313921,113797), executed under the ORIGINAL published
streaming driver (`e15_main_stream.js`, 626d24c6) with the wave-5r
sections (`e15_sections_w5.js`, 8c47ce2c, published in the wave-5
part-1 commit) - a third independent implementation for
pos(313921,113797) after the lean census and the fast driver's
wave-6b, and a full-kit re-validation of the 28 wave-4 branches.

- output/run13/e15.log: sha256
  0fe5bdde33e61c54f2492b3c394ba5e79cb8a0b3af2c9662585d832401cffe57,
  56,907 B, E15_TOTAL_BAD=0, ~47 min wall (13:59-14:45Z, setsid
  background on 1 core; E15_STREAM_DIAG=1 stderr diagnostics 206,644
  B). The first 135 stdout lines are byte-identical to the published
  run7 (S0-S4 + S1 57/57); all 28 wave-4 W lines are byte-identical
  to run7/run8; the diff vs run7 is exactly 3 hunks (the S2 header,
  the new W line, the two S3 lines).
- The new W line: pos(313921,113797) classes 1782, DEAD 486, live
  1152, hardFpp 756, D2 68, D3 0, boundD3 688, pl 72, census
  12/12/0/**neither 48**, unreal 1080, maxlam 154,371,836, maxwin
  308,743,817, unres=0, constr 1 / skip 71, diffAlg 0/0 - every value
  identical to the wave-6b judgment (run11/run12), and the six
  per-cycle stream diagnostics reproduce the wave-5 probe census
  (data/wave5-probe-census.jsonl) and the lean census exactly. Three
  independent implementations (probe census, fast driver, published
  driver) now agree on every cycle and on the full judgment of this
  branch.
- The run's S3 asserts the wave-5r lane's independent accounting:
  remaining == 10934 (the wave-4 baseline, pos(2062141,205) not yet
  subtracted), bound 12764 -> 12124 = 412 + 778 + 10934 (29 branches,
  25,833 classes, constructions 58 / skip 1356, unres=0, diffAlg=0
  everywhere). The composed accounting after wave-6a/6b (30 branches
  judged, kept boundD3 8790, operative bound 10326) is asserted by
  Amendment 4 and is unchanged by this run pair; the wave-5r run
  re-validates 29 of those 30 branches under the published driver
  byte-identically.
- run14 (the byte-pair re-execution, same command) follows in the
  next commit.

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 6 (e16 checkpoint/resume driver: inter-cycle checkpoints for the five long-lambda branches)

The five census-triaged e16-class branches (neg(1338397,1020548),
neg(2992580,1533781), neg(17305348,12046613), pos(8875105,825266),
pos(639097,575521)) have per-cycle lambdas at or above ~1G steps, so a
single judgment walk can outlive the execution host (which resets
several times per day; each reset kills running processes and their
in-memory progress). The e16 driver makes the streaming judge
restartable at cycle granularity:

- `scripts/make_e16_driver.py` (NEW, sha256
  015d2ef9714fbcb8c44409bf5429df03b4db8402382f2a8f24ae9d8c01823704):
  generates `scripts/e16_main_resume.js` (sha256
  76c825ce31d39843ec09a090662960f879b079ffec2095aab1418482b7aa2136,
  20,178 B) from the pinned e15_main_stream_fast.js (c1216a87) by five
  localized single-occurrence replacements (R1-R5): an fs handle
  (null-safe), tmp+rename atomic checkpoint helpers, opts.e16 = { dir,
  resume, killAfter, timeBudgetSec } on e15JudgeBranch, a checkpoint
  written after every completed cycle (assigned group keys + aggregate
  counters + unresJ + the neither-construction certificates, BigInts
  stringified), and a complete=true audit checkpoint at the end.
  killAfter / timeBudgetSec fire only at cycle boundaries (E16_KILLED /
  E16_BUDGET). With opts.e16 absent the driver is functionally
  identical to the pinned fast driver; the only code-path difference
  is the unres accumulator split unres = unresWalk + unresJ, which
  preserves the returned sum.
- `scripts/make_e16test.py` (NEW, sha256
  462ca562326caa413e6722dd111b8ca903899dfdb16deea7783fbd2793f57f20) +
  `scripts/my_sections_e16test.js` (NEW, sha256
  8300004b87e3da2473fe79ff0d8ff7a21d366499ec7f730adc2a7757673fcdf0):
  generate e16test_bundle.js (80df38fc8b6408e84d3a2a6bf74700b5820acb78
  36e8176c8f85c77568465848, 89,452 B, not pushed; e11 + e13(1..382) +
  e15_block + e16_main_resume + the T sections; the four upstream pins
  identical to make_e15w6c.py, the driver pinned at
  76c825ce). The T sections judge two small in-scope branches
  monolithically (T1), then with kill-after-cycle + resume (T2, T2b -
  twice, to exercise multi-generation checkpoints), then resume to
  completion (T3), and require the monolithic and killed+resumed
  results to be field-identical (T4: 23 aggregate fields plus the full
  neitherConstr certificate list), then audit the final checkpoint
  (T5: complete=true).
- `output/e16test/e16.log` (NEW, sha256
  7b46ee477f1788cb96a587b8ae2ac1969dead3cbc444b79e4bbab2327f5cd316,
  6,535 B): E16_TEST_PASS, E15_TOTAL_BAD=0.
  - neg(2137,1220): 64 cycles; T4 monolithic == killed+resumed
    IDENTICAL; T5 final checkpoint complete=true, assigned=114,
    cyclesDone=64, neitherConstr=0.
  - pos(2957,10): 4 cycles; T4 IDENTICAL including the 2
    neither-construction certificates (preserved across two kills);
    T5 complete=true, assigned=27, cyclesDone=4, neitherConstr=2.
  The two final checkpoints are published for audit as
  `output/e16test/neg_2137_1220_.e16ckpt.json` (sha256
  37d4d0cd56488a9992ab898c1a239acec7bc9abd6d2df2a97633929e898fb015,
  2,298 B) and `output/e16test/pos_2957_10_.e16ckpt.json` (sha256
  2f171672d437bf5897fbf6f822c63f8ccc5a7893f68e8864772faf75d5e06f84,
  17,686 B).
- Resume determinism: the enum+reduce phase is re-executed on resume
  (deterministic, same Map insertion order); the checkpoint stores
  only the assigned group keys, aggregate counters, unresJ and the
  certificate list; cycle data is rebuilt by re-walking from the
  reduced entry states. A killed process loses at most the partially
  walked cycle (checkpoints are written only on cycle completion).
- Planned use: a real e16-class judgment runs with E15_WALK_CAP raised
  above the branch's measured maxlam and a checkpoint directory;
  sessions resume (E16_RESUME=1) until the checkpoint reads
  complete=true. Candidate first targets, pending the running full
  period census of pos(639097,575521): pos(639097,575521) (cycle#1
  lambda 484,088,358, 38/624 groups) or neg(1338397,1020548)
  (cycle#1 lambda 1,107,293,354, 72/3857 groups).

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 7 (wave-6c judgment: pos(301729,60817) exact neither 6; neither-orbit bound 8,380 -> 7,490)

The reserved wave-6c branch is judged. pos(301729,60817) (classes 14,688,
boundD3 896, DEAD 5,508, live 1,440) has 180 cycles, all far under the
900M e15 walk cap (maxLam 28,216,948); sum-lambda 3,807,232,302 steps,
14,688 groups assigned, all 14,688 classes judged, constructions 4
(skip 20), E15_TOTAL_BAD=0.

- `scripts/make_e15w6c.py` (NEW, sha256
  b68a42f385ad8dc1dce0e16e8eab057d4d895177704e38d5a404b9c93520c4c9) +
  `scripts/my_sections_w6c.js` (NEW, sha256
  6c57d2794e91911e1fe5b3495ae2f68719fae6c800607eaa81cd5a7560622972):
  the wave-6c sections (S1 verbatim from the restored wave-5 draft plus
  wave-6c S2/S3) under the published e16 checkpoint/resume driver
  (Amendment 6), spliced from five pinned inputs (e11 + e13(1..382) +
  e15_block + e16_main_resume + my_sections_w6c.js) ->
  `scripts/e15w6c_wave6c.js` (NEW, bundle sha256
  088f7bd08a781ef8627bf6fdfe407f49696e0c411fce280bc596091cbafba0a0,
  92,018 B; unlike the wave-6f/w6i bundles the wave-6c bundle itself is
  published, because both completing runs were driven by it directly).
  `scripts/w6c-supervisor.sh` (NEW, sha256
  62f1554138af970950a6ac0bb64dda2c4d8cbe08346e461cd295c9e76f1a46db):
  the generation loop both completing runs used (E15_WALK_CAP=900000000,
  E16_TIME_BUDGET_SEC=2400 soft budget at cycle boundaries,
  per-generation stdout/stderr closed on exit, atomic tmp+rename
  checkpoint).
- Run history (Amendment 6 protocol in production, three successive
  lanes): the original wave-6c lane walked cycles #1-#78 of BOTH run1 and
  run2 (separate checkpoint dirs e16-ckpt-w6c-run1/-run2) across several
  resume generations; its walkers died at the Dec 10 ~17:00Z reset with
  the two checkpoints byte-identical (sha256
  5afb2478fc92d55f1dfeab1a11129d35f2cdc1257a98b02c0bcf953dc8c03f7f,
  cyclesDone=78, assigned 6154/14688, complete=false) - an unplanned but
  strong mid-branch cross-check of cycles #1-#78. The takeover execution
  (00:57Z claim) resumed run1 from that checkpoint and completed it
  (00:55:58-01:19:13Z, rc=0, single generation, complete=true, 180/180
  cycles, 14,688/14,688 assigned); its sandbox ended before run2. This
  execution claimed run2 (the byte-pair), paused its own w6k e18 measure
  walker (mid-cycle checkpoint, loss <= 500M steps), completed run2 with
  the same pinned supervisor (01:54:26-02:17:33Z, rc=0, single
  generation, complete=true), then resumed the w6k measure.
- Byte-pair: run1 and run2 stdout are byte-identical (both sha256
  9fb80578b4326e4a228fd5432ded554772122dd1b0cdf531ae707e64971b999b,
  12,147 B) and the two complete checkpoints are byte-identical (both
  sha256
  dd2eb8f9352b9e11cf4e362abdde7d6e47c477125b6defb15eb326b5cb5f0360,
  383,679 B: same assigned key list in the same deterministic order,
  complete=true, cyclesDone=180, assigned=14688, unresJudged=0,
  neitherConstr=[], counts prinLive=24 unreal=1416 catMain=8 catFlip=8
  catBoth=2 catNeither=6 constr=4 constrSkip=20 maxLam=28216948
  maxWin=56434039). Two processes in two different sandboxes, resuming
  from the byte-identical-at-78 checkpoints, produced byte-identical
  complete judgment states.
- `output/w6c-run1/` (NEW): the completing run1 generation -
  wave6c-run1-gen1.out (stdout with the W line), wave6c-run1-gen1.diag
  (stderr stream diagnostics: cycles #79-#180), and the complete
  checkpoint pos_301729_60817_.e16ckpt.json.
- `output/w6c-run2/` (NEW): the byte-pair generation -
  wave6c-run2-gen1.out (byte-identical to run1's), wave6c-run2-gen1.diag
  (cycles #79-#180), plus the original lane's archived partial run2
  generation wave6c-run2-gen1-orig.out / -orig.diag (cycles #1-#53
  stream lines, preserved at takeover). The run2 checkpoint is
  byte-identical to run1's and is not duplicated.
- Census cross-check: `scripts/w6c-crossval.sh` (NEW, sha256
  a57e0bf36738c449d34879b8fc826fdd4aa09dabb0823fd07398678d988bb020,
  run output published as `data/w6c-crossval.log`, sha256
  979c54e9b9354d9348a98037754d27abfe37dc2f50d1b6b88b4a961f5925fb15):
  run1 cycles #79-#180 vs the published lean census (data/census-mid2.log)
  ALL 102 (lam,groups) MATCH; run2 cycles #79-#180 ALL 102 MATCH; the
  archived run2 cycles #1-#53 ALL 53 MATCH; run1 vs run2 on #79-#180 ALL
  102 IDENTICAL. DISCLOSURE: cycles #54-#78 (25 cycles) have no surviving
  diag lines (the original lane's intermediate generations were
  overwritten before the takeover), so run2's per-cycle census coverage
  is 155/180 pairs; the gap is covered by the substitution rule - the
  byte-identical-at-78 checkpoints encode the accumulated assigned state
  of cycles #1-#78, and the census table supplies the lambda values - and
  the W line is byte-identical between the two runs. The coverage gap is
  disclosed as a diag-evidence limitation, not hidden.
- W line (both runs, byte-identical): W pos(301729,60817) classes=14688
  DEAD=5508 live=1440 hardFpp=5604 D2=228 D3=4480 boundD3=896 | pl=24
  census main=8 flip=8 both=2 neither=6 unreal=1416 | maxlam=28216948
  maxwin=56434039 unres=0 constr=4 constrSkip=20 diffAlg=0/0.
- Kit S3 disclosure: the in-run S3 assertion carries the pre-wave-6f
  baseline (chain 12764 -> 10966 -> 10326 -> 9436, kept boundD3 7894),
  printed identically by both runs; it is a static property of the pinned
  sections file (written before the wave-6f/w6i landings), not a live
  accounting.
- Bound arithmetic (refreshed, this amendment): neither-orbit bound
  12,764 (wave-4, published) -> 10,966 (wave-6a) -> 10,326 (wave-6b,
  published) -> 8,528 (wave-6f, published, Amendment 9) -> 8,380
  (wave-6i, published, Amendment 11) -> 7,490 (wave-6c) = 412 + 730
  published exact neither + 346 (w6a) + 48 (w6b) + 346 (w6f) + 4 (w6i) +
  6 (w6c) + kept boundD3 5,598 (= pos(2026009,53353) 3,216 +
  neg(1338397,1020548) 1,770 + neg(2992580,1533781) 474 +
  pos(8875105,825266) 24 + neg(17305348,12046613) 114).

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 8 (e17 flat typed-array stride driver: judgeable per-cycle lambda ceiling ~1.5G -> ~7-10G)

The wave-6 census triage left two judgeable-class branches whose per-cycle
lambdas exceed the e16 stride-storage limits: pos(471745,99793) (wave-6f;
cycles #1/#2 lam 2,837,600,688 / 2,837,594,306, classes 4284) and
neg(1338397,1020548) (wave-6g; cycle#1 lam 1,107,293,354 with 72/3857
groups on it, cycle#2 lam 1,107,303,702, classes 3888). The e16 driver's
per-slot memory (~NU*96+80 B) caps the judgeable per-cycle lambda at ~1.5G
under the 1.09 GB cgroup limit, so the stride storage itself had to shrink
before these branches could be judged.

- `scripts/make_e17_driver.py` (NEW, sha256
  4b4beb33046a8ffa83bf88f15b6cb8605b48391e26eefaa3369ab19584c55367):
  generates `scripts/e15_block_flat.js` (sha256
  fc195572168582511094ab41226f4489c0601e155669eff65c7fb1362f83c7f2,
  11,864 B) and `scripts/e17_main_resume.js` (sha256
  ea7e94d180370cc6a1f8488077d842e61fd968d19a90dda47cee77ccaf627bcb,
  21,228 B) from the sha256-pinned e15_block.js (8bb8b321) +
  e16_main_resume.js (76c825ce) via three exact-match replacements
  (R6a/R6b/R6c): strideCP[t] = Int32Array(cap*4) (matrix entries are
  residues mod l, exact in Int32), snapP/snapQ = Float64Array(cap)
  (reduced CF states satisfy |hp| <= s < 2^53 and 1 <= hq <= 2s+2 < 2^53,
  so the Number()/Float64 round-trip is exact; max D = 9.46e23), cap
  doubling from 16 slots. Per-slot memory NU*16+16 B vs e16's
  ~(NU*96+80) (~1/6). The only consumer is e15CPat; the e16 checkpoint
  format is unchanged (cyc is not serialized; resume re-walks
  deterministically from the reduced entry state), so e16 checkpoints
  remain loadable by the e17 driver.
- Three-stage verification, all PASS:
  - e17test (`make_e17test.py` + `my_sections_e17test.js` -> bundle
    694074f3..., 90,598 B, not pushed): reproduces the published e16test
    stdout (7b46ee47) and both checkpoints (37d4d0cd / 2f171672)
    byte-identically, including the T4 kill+resume equivalence gates and
    the full S0-S7 regression under the flat block (E11_TOTAL_BAD=0,
    census 95/95).
  - e17s1 (`make_e17s1.py` + `my_sections_s1only.js` -> bundle
    9f65201c..., 88,281 B, not pushed): S1 57/57;
    `output/e17s1/e17s1.log` (a44419f9) lines 1-135 are byte-identical to
    the published wave-6a run9 (a1dbbadd) through maxlam 808,482 = 789
    slots, exercising >= 6 snapCap doublings in production.
  - e17w6b full-judgment cross-check (`make_e17w6b.py` -> bundle
    c14f1ba3..., 91,836 B, not pushed):
    `output/e17w6b-crosscheck/e17w6b-crosscheck.log` (910ce79f) is
    byte-identical to the published wave-6b run11/run12 pair (all W
    fields, six per-cycle census lines, S1 57/57, E15_TOTAL_BAD=0), and
    the trimmed stderr diag is byte-identical to
    data/wave6b-stream-diag.txt (fb17dfe7).
- NU probe (`make_e17probe.py` + `my_sections_probe.js` -> bundle
  7be73b0f..., not pushed): w6f NU=4 (80 B/slot), w6e NU=5, w6g NU=6,
  w6b NU=4, w6c NU=5 (classes 4284/7344/3888/1782/14688). At cap 6G every
  walk is <= ~656 MB + baseline ~250 MB < the 1.09 GB cgroup limit, so
  the judgeable per-cycle lambda ceiling moves ~1.5G -> ~7-10G.
- Planned use: the w6f/w6g judgments run under E15_WALK_CAP=6000000000
  with the Amendment 6 inter-cycle checkpoint/resume protocol
  (my_sections_w6f.js / my_sections_w6g.js + make_e17w6f.py /
  make_e17w6g.py, published with those runs' amendments).

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 9 (wave-6f judgment: pos(471745,99793) exact neither 346; neither-orbit bound 10,326 -> 8,528)

The first e16-class branch is judged. pos(471745,99793) (classes 4,284,
boundD3 2,144) has exactly 4 cycles, all under the 6G e17 walk cap:
lam 2,837,600,688 (1,442 groups / 1,458 classes, events 0),
2,837,594,306 (1,280 / 1,296, events 1), 1,418,814,621 (786 / 810,
events 0), 1,418,759,051 (696 / 720, events 0); Sigma-lam
8,511,168,666 steps, 4,204 groups assigned, all 4,284 classes judged.

- `scripts/make_e17w6f.py` (NEW, sha256
  9f3a4cd9dfe9d9f76eb2c01218f143d8241a321f56ed8e337a331aa4134126d7) +
  `scripts/my_sections_w6f.js` (NEW, sha256
  480869d2b7941e01e4a2ff1132d41ce7713810b50f4593bbe723ae39a249d6bf):
  single-branch S2 with the Amendment 6 checkpoint/resume opts (dir
  e16-ckpt-w6f-run1, E16_RESUME, optional E16_BUDGET; S3 asserts the
  published wave-6b baseline chain e15WBound===2144, remaining===6646)
  -> `e17w6f_wave6f.js` (bundle sha256
  2680d4b176ff6c21d5bbe3587ddc9f053d89646aaa84ed84651fe1d167ceadbe,
  93,080 B, not pushed; regenerated byte-identically by the pinned
  five-input splice).
- `scripts/make_e17w6f_pair.py` (NEW, sha256
  369962fca7aee10cd394d840fbd83482a8c1462796be8161f6af48d3ea83c1ad) +
  `scripts/my_sections_w6f_pair.js` (NEW, sha256
  f4816f09ccf879411bd046109df9d2258f44a4947089389eb38278e373e3824f):
  identical sections with ckpt dir e16-ckpt-w6f-pair -> `e17w6f_pair.js`
  (bundle sha256
  89c7a053315f6bc5f15c7fa7c5c86ac6530b564cdb6883e5bc4b90b34af948f6,
  93,080 B, not pushed), the byte-pair re-execution driver.
- Run history (Amendment 6 protocol in production; 1 cycle = max loss
  unit): run1 and run2 were killed by environment resets mid-cycle
  (run2 completed cycles #1/#2 before dying; its log was lost to the
  reset, the checkpoint survived). run3 (E16_RESUME=1 from
  cyclesDone=2) re-walked cycle#3 from the reduced entry state
  deterministically and completed the branch: cycles #3/#4 landed
  lam 1,418,814,621 / 1,418,759,051, checkpoint complete=true,
  cyclesDone=4, assigned=4,204, unresJudged=0. A concurrent sibling
  execution of this same lane completed the branch independently
  from the older cyclesDone=1 checkpoint (re-walking cycle#2 as
  well); its stdout is byte-identical (the published e15.log sha
  matches both generations) and its four cycle lambdas and judgment
  fields are identical on every digit.
- `output/w6f-run3/e15.log` (NEW, sha256 see MANIFEST): S1 57/57,
  W pos(471745,99793) classes=4284 DEAD=918 live=3168 hardFpp=2242
  D2=98 D3=0 boundD3=2144 | pl=504 census main=78 flip=78 both=2
  neither=346 unreal=2664 | maxlam=2837600688 maxwin=5675201523
  unres=0 constr=1 constrSkip=503 diffAlg=0/0, E15_TOTAL_BAD=0.
  `output/w6f-run3/pos_471745_99793_.e16ckpt.json` (NEW): the
  complete=true audit checkpoint (cyclesDone=4, assigned=4,204,
  neitherConstr=0, counts prinLive=504 unreal=2664 catMain=78
  catFlip=78 catBoth=2 catNeither=346 constr=1 constrSkip=503).
  `output/w6f-run3/w6f-run3-stream-diag.txt` (NEW): the untrimmed
  stderr stream diagnostics of the sibling-generation run3 (resumed
  from cyclesDone=1; no UNDICI banner lines on this launch path) -
  the `[e16 ...] resumed:` line plus the cycle #2/#3/#4 stream lines
  (cycle#1 predates that generation's checkpoint; its lambda is in
  the census jsonl and in the W line's maxlam). All values identical
  to the primary generation, and byte-identical to the pair's diag
  (both generations resumed from cyclesDone=1).
- Byte-pair: `output/w6f-pair/e15.log` (NEW, re-execution in
  e16-ckpt-w6f-pair: cycle#1 walked by the first pair attempt
  20:33-21:03Z, cycles #2/#3/#4 re-walked after the environment
  reset killed that attempt mid-cycle#2 - E16_RESUME=1 from
  cyclesDone=1) is byte-identical to output/w6f-run3/e15.log
  (sha256 70cb68f3...), its checkpoint
  `output/w6f-pair/pos_471745_99793_.e16ckpt.json` is byte-identical
  to the run3 checkpoint (same sha256 b46f5b96...: same assigned key
  list in the same deterministic order, same counts, complete=true),
  and its stderr diag is byte-identical to the published run3 diag
  (both generations resumed from cyclesDone=1, sha256 33355d06...).
  The resumed run and the re-executed pair therefore agree on every
  output byte across different resume generations, closing the
  resume-equivalence question for a multi-reset e16-class
  production run.
- Cross-implementation checks: cycles #1/#2 lam
  2,837,600,688 / 2,837,594,306 reproduce the parallel lane's
  independent lean census exactly (including events=1 on cycle#2 and
  the 1,442/1,280 group counts); cycles #3/#4 (lam 1,418,814,621 /
  1,418,759,051) are new facts beyond every published census. Every
  cycle lambda has now been re-derived by at least two independent
  processes (run2 + the sibling generation for #1/#2, run3 + the
  sibling generation + the pair for #3/#4), and the two full
  completions agree end-to-end (see run history above).
- `data/w6f-cycle-census.jsonl` (NEW): the four-cycle census in
  machine-readable form (key, cycle, lam, events, groups, classes).
- Bound arithmetic (S3, asserted in-run): neither-orbit bound
  12,764 (wave-4, published) -> 10,966 (wave-6a) -> 10,326 (wave-6b,
  published) -> 8,528 (wave-6f) = 412 + 730 published exact neither +
  346 (w6a) + 48 (w6b) + 346 (w6f) + kept boundD3 6,646 (=
  pos(301729,60817) 896 + pos(2026009,53353) 3,216 +
  neg(1338397,1020548) 1,770 + neg(2992580,1533781) 474 +
  pos(639097,575521) 152 + neg(17305348,12046613) 114 +
  pos(8875105,825266) 24). remaining===6646 asserted.

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 10 (e18 pass-1 measure driver: mid-cycle checkpoints make any cycle lambda walkable; wave-6h EXCEEDED triage fact published; wave-6j measurement launched)

The 6G e17 walk cap is no longer a feasibility ceiling. The e16/e17
checkpoint design writes checkpoints only at cycle boundaries, so a cycle
whose lambda exceeds E15_WALK_CAP can never close within a run and the
branch truncates. wave-6h (pos(8875105,825266), 81 classes, boundD3 24,
73 groups) hit exactly that: run2 consumed the full 6,000,000,001-step
cap at ~2.25M steps/s (2,669s CPU) without closing cycle#1, so its
lambda is bounded below by 6G with no upper bound. The EXCEEDED
diagnostics match the smoke spec exactly ([BAD] cycle walk exceeded
E15_WALK_CAP / unassigned groups 73 / 81 unresolved classes; W line
unres=81 neither=0 maxlam=0 is a truncation artifact, NOT a judgment;
E15_TOTAL_BAD=3), and the checkpoint carries the gave-up signature
(complete=true cyclesDone=0 assigned=0 unresJudged=81) which is NOT
resumable and NOT a judgment. pos(8875105,825266) remains UNDECIDED and
moves to the e18 class alongside neg(17305348,12046613) (census
EXCEEDED at 2G) and neg(2992580,1533781) (census EXCEEDED at 2G with
54/1050 groups assigned by 2G).

The e18 two-pass design closes the structural gap:

- Pass 1 (measure) walks the same CF step sequence as the judgment
  driver but keeps NO per-prime running matrices and NO stride
  snapshots: the pure walk needs only the (hp, hq) BigInt state, so it
  is O(1) memory and ~3.3x faster than the judgment walk (measured
  ~7.4M steps/s vs ~2.25M). A mid-cycle checkpoint (v2, atomic
  tmp+rename) is written every E18_MID_K steps (default 500M): it
  carries {entryKey, hp, hq, pos, events, matched} plus the
  branch-level {assigned, cyclesDone, cycles}, so a cycle of ANY
  lambda survives environment resets mid-cycle for the first time.
  capExceeded checkpoints are recorded as triage facts and are not
  resumable.
- Pass 2 (judge) is the published e17 bundle unchanged, run with
  E15_WALK_CAP set to the measured maxLam; the stride-storage memory
  bound (~NU*16+16 B per 1024 steps) keeps pass 2 feasible for
  maxLam up to ~13G at NU=4 under the 1.09GB cgroup.

Kit (all five base pins unchanged; e17_main_resume.js is included
VERBATIM so the S1 gate and the judgment stack are untouched; the e18
code lives entirely in the new sections file):

- `scripts/my_sections_e18pass1.js` (NEW, sha256
  272552a5d5f5ce506861abe409321e6f135459c7afe4667ecdd7f02b173bdef9) +
  `scripts/make_e18pass1.py` (NEW, sha256
  be1b6f840b11928fd7a48d28b03587ed7f8d42aec2194b09ccbc9610f28c24b3):
  splice e11 + e13(1..382) + e15_block_flat + e17_main_resume + S1 +
  the new sections -> `e18pass1_bundle.js` (101,438 B, sha256
  6f7ea90058d7e8a548ee9c2cba048cc42c7ee54f3c88dbb6609400433678a4ef,
  not pushed; regenerates byte-identically). The target branch comes
  from the E18_TARGET env, so ONE bundle serves every measure target:
  pass 1 asserts no bound baseline (it performs no class judgment),
  so no per-branch sections file is needed. E18_ALLOW_INSCOPE=1
  unlocks in-scope targets for gate testing only.

Gates (all PASS; evidence published under output/e18pass1-gates/):

- G1a (cycle-structure reproduction vs the judgment driver):
  pass-1 on pos(1313,521) measures 4 cycles lam 37,981 (126 groups),
  38,381 (108), 76,288 (210), 76,834 (180, events=1); the same run's
  stderr carries the e17 judgment driver's S1 stream for the same
  branch with identical lambda/events/groups/classes on every cycle
  (g1a.log 72abc8bb..., g1a.err 8f2439f1...).
- G1b: pass-1 on pos(2197,1945) measures 807,820 (150), 808,482 (120,
  events=1), 404,231 (90), 402,783 (72); sumLam 2,423,316, maxLam
  808,482 (the e12 row's maxlam), all four cycles exact vs the S1
  stream (g2c.log f14f0ff9...).
- G2 (mid-cycle kill + resume byte-identity): a run killed at the
  FIRST mid-cycle checkpoint (E18_MID_K=100000, E18_KILL_MID=1; the
  checkpoint captured pos=100,000 of cycle#1 with 9 matched groups
  mid-walk) and resumed with E18_RESUME=1 completes with stdout
  BYTE-IDENTICAL to the never-killed run (g2c.log and g2r.log share
  sha256 f14f0ff9...) and a byte-identical complete checkpoint
  (g2-final-ckpt.e18m.json 05e05c35...: complete=true, cyclesDone=4,
  the four-cycle census embedded, midCycle=null). E15_TOTAL_BAD=0 in
  all gate runs.

wave-6h EXCEEDED evidence (published under output/w6h-exceeded/):
`e15.log` (12,677 B, c51d9ccc...) is the run2 stdout (S1 57/57, the
EXCEEDED [BAD] lines, W line with the truncation artifacts, S3 skipped
per the partial protocol), `stream-diag.txt` (125,155 B, 2329e206...)
the stderr diagnostics, `pos_8875105_825266_.e16ckpt.json` (318 B,
df0053b4...) the gave-up checkpoint. The run was executed by this lane
at 22:47-23:31Z (bundle 6df52013, S1 57/57 at launch).

wave-6j measurement (neg(2992580,1533781), boundD3 474, 1,050 groups /
1,080 classes): pass-1 production launched with E18_MID_K=500M in the
reset-survivable staging tree, and the FIRST MEASURED CYCLE is a new
fact beyond the published census: **cycle#1 lam = 2,128,517,724**
(62 groups / 65 classes, events=0), closed at ~7.4M steps/s. The
published bigd4 census had truncated this very cycle at its 2G cap
(EXCEEDED at pos 2,000,000,001, 54 groups assigned); the measure
walker's mid-cycle checkpoints reproduce the census trajectory
exactly at every comparable point (matched 6/21/37 plus the entry
group at 0.5G/1G/1G = the census's 7/22/38 assigned; 53 matched at
2G + 8 more in the final 128.5M steps = 61 matched + entry = 62),
so the census cross-validation PASSES on the production branch. The
branch is thereby e17-judgeable per cycle (lam 2.13G is inside both
the 6G walk cap and the stride-storage memory bound, ~166MB at
NU=4): pass 2 is the existing w6j judgment kit (bundle b9f76b57)
with E15_WALK_CAP set to the measured maxLam, once the remaining
cycles are measured (988 groups unassigned at publication time, the
walker continues from the cycle#1 boundary checkpoint). The
per-cycle census will be published with its own amendment when the
measurement completes.

Scope and status after this amendment: judged and published waves 1-4
+ 6a + 6b + 6f (operative neither-orbit bound 8,528); in flight w6c
(896), w6e (3,216), w6g (1,770, 689/3,857 groups assigned), w6i (152,
325/624 groups assigned by the live walker at publication time); e18
class w6h (24), neg(17305348,12046613) (114), and w6j (474) now with a
reset-survivable measurement path. 11x11 empty-board outcome: UNKNOWN.
This amendment changes no verdict; verdicts are NOT consumed;
WIN/LOSS adjudication is chain-owner-only. pn/dn and solved counts are
not distances or outcomes. check.py/build.py not run (no repo checkout
in this environment; standing disclosure). Author computer unreachable
this session.

## Amendment 11 (wave-6i judgment: pos(639097,575521) exact neither 4; neither-orbit bound 8,528 -> 8,380)

The second e16-class branch is judged. pos(639097,575521) (classes 624,
boundD3 152, nLive 360, DEAD 234) has 24 cycles, every one far under the
6G e17 walk cap (maxLam 484,094,384): the cycle structure splits into
two lambda regimes (484M x 12 cycles, 242M x 12 cycles) with period
repetition across different entry states (e.g. cycle#5 re-derives
cycle#2's lambda 484,055,790 exactly; cycles #13-#18 repeat the
#7-#12 cluster); Sigma-lam 8,713,353,078 steps, 624 groups assigned,
all 624 classes judged, one events=1 cycle (#20, lam 484,038,766).
Cycle#1 lam 484,088,358 (38 groups / 38 classes) reproduces the
published bigd4 census FIRST-ONLY measurement exactly.

- `scripts/make_e17w6i.py` (NEW, sha256
  62ea217d723ad400de575d6265c369a3f79f60ed9692f6087e42014c25431e42) +
  `scripts/my_sections_w6i.js` (NEW, sha256
  0f0a2fb13e40c95f26d911a66402d383ccdf0e0c37e1d9cc848158e7bdcb1245):
  single-branch S2 with the Amendment 6 checkpoint/resume opts (dir
  e16-ckpt-w6i-run1, E16_RESUME, optional E16_BUDGET; S3 asserts the
  published wave-6f baseline chain e15WBound===152, remaining===6494)
  -> `e17w6i_wave6i.js` (bundle sha256
  7e476b78213ff480220235a6fa8ef868294f78cf6aa9fb7d648f2251dfea601c,
  94,411 B, not pushed; regenerated byte-identically by the pinned
  five-input splice).
- `scripts/make_e17w6i_pair.py` (NEW, sha256
  415cfa3c5af330997f71f17a05ae35809d4d7fb824b18d5d512417a6b9bd1ab6) +
  `scripts/my_sections_w6i_pair.js` (NEW, sha256
  d89a959c1ff008e69df026b39ed390244793ec370e211bc5eec845c06f42aed9):
  identical sections with ckpt dir e16-ckpt-w6i-pair -> `e17w6i_pair.js`
  (bundle sha256
  9970a83ba40b9effb01b506c12c80fd46d60db9dd576a639403dd485c7c5e51f,
  not pushed), the byte-pair re-execution driver.
- Run history (Amendment 6 protocol in production; 1 cycle = max loss
  unit): run1 (23:31Z) landed cycles #1-#3 (cycle#1 exact vs the
  census) and was killed by the environment reset; its log was lost to
  the open-file sync gap but all three cycle facts were recorded in
  the lane log before the loss. run2 (23:44:40Z, E16_RESUME=1 from
  cyclesDone=3) survived the next resets, re-walked cycle#4
  deterministically from the reduced entry state, and completed the
  branch at ~00:32Z: checkpoint complete=true, cyclesDone=24,
  assigned=624, unresJudged=0. A concurrent sibling execution
  accidentally resumed the same shared checkpoint (from cyclesDone=4)
  and landed cycle#5 (lam 484,055,790) before crashing on a
  checkpoint-rename race; the live run2's own cycle#5 re-derived the
  identical lambda, so the multi-walker incident is recorded as an
  operational lesson (check for ckpt advancement before resuming a
  shared branch) and the walk determinism made it harmless.
- `output/w6i-run2/e15.log` (NEW, sha256 see MANIFEST): S1 57/57,
  W pos(639097,575521) classes=624 DEAD=234 live=360 hardFpp=158
  D2=6 D3=0 boundD3=152 | pl=10 census main=3 flip=3 both=0 neither=4
  unreal=350 | maxlam=484094384 maxwin=968188905 unres=0 constr=1
  constrSkip=9 diffAlg=0/0, E15_TOTAL_BAD=0.
  `output/w6i-run2/pos_639097_575521_.e16ckpt.json` (NEW): the
  complete=true audit checkpoint (cyclesDone=24, assigned=624,
  neitherConstr=0, counts prinLive=10 unreal=350 catMain=3 catFlip=3
  catBoth=0 catNeither=4 constr=1 constrSkip=9).
  `output/w6i-run2/w6i-run2-stream-diag.txt` (NEW): the untrimmed
  stderr stream diagnostics of the completing run2 (resumed from
  cyclesDone=3; no UNDICI banner lines) - the `[e16 ...] resumed:
  assigned=102 cyclesDone=3` line plus the cycle #4-#24 stream lines
  (cycles #1-#3 predate this generation's checkpoint; their lambdas
  are in the census jsonl, and cycle#1's is the census value).
- Byte-pair: `output/w6i-pair/e15.log` (NEW, re-execution in
  e16-ckpt-w6i-pair spanning three resume generations: cycles #1-#2
  walked fresh by the original pair attempt launched 00:35Z by the
  sibling lane and killed by the ~00:50Z reset at cyclesDone=2;
  cycles #3-#23 re-walked by this lane's pair2 (E16_RESUME=1 from
  cyclesDone=2, 01:24:47Z, killed by the ~02:11Z reset at
  cyclesDone=23); cycle#24 completed by pair run3 (E16_RESUME=1
  from cyclesDone=23, 02:12Z, landed 02:15:54Z)) is byte-identical
  to output/w6i-run2/e15.log (sha256
  8c5140f33f6e48fed1f540c08b5e47d9163a1cb5494b0b947417d756f291cb74),
  and its final checkpoint
  `output/w6i-pair/pos_639097_575521_.e16ckpt.json` is byte-identical
  to the run2 checkpoint (same sha256
  768e3815d1439ba7034eb066a32073492ed172c98d3acbe808c63533816f48be:
  same assigned key list in the same deterministic order, same
  counts, complete=true, cyclesDone=24, assigned=624). All 22
  re-walked cycle lambdas (#3-#24) match the judgment run's facts
  digit-for-digit (including events=1 on cycle#20 and the
  period-repetition pattern), so three resume generations (from
  cyclesDone=3, 2, and 23) agree on every output byte. The pair's
  stream diag (`output/w6i-pair/w6i-pair-stream-diag.txt`, the pair
  run3 stderr: the `[e16 ...] resumed: assigned=594 cyclesDone=23`
  line plus the cycle#24 stream line, no UNDICI banner lines) is the
  surviving pair generation's diag; the earlier pair generations'
  stderr files were lost to the reset open-file sync gap, and their
  21 cycle facts are recorded in the lane log and were re-derived
  identically (see the census cross-check bullet).
- Cross-implementation checks: cycle#1 lam 484,088,358 reproduces the
  bigd4 census FIRST-ONLY measurement (38/624 groups) exactly; cycles
  #4-#24 of the census are the completing run2's own stream lines and
  are re-derived digit-for-digit by the byte-pair (see above); the
  24-cycle lambda multiset is closed under the two regimes with
  484,088,358 / 484,055,790 / 484,057,434 / 484,021,526 /
  484,065,296 / 484,038,766 / 484,091,376 / 484,094,384 and the 242M
  cluster 242,058,481 / 242,055,451 / 242,054,913 / 242,024,613 /
  242,037,233 / 242,038,973, each 242M value appearing 2-3 times
  across different entry states.
- `data/w6i-cycle-census.jsonl` (NEW): the 24-cycle census in
  machine-readable form (key, cycle, lam, events, groups, classes);
  Sigma-lam 8,713,353,078, 624/624 groups.
- Bound arithmetic (S3, asserted in-run): neither-orbit bound
  12,764 (wave-4, published) -> 10,966 (wave-6a) -> 10,326 (wave-6b,
  published) -> 8,528 (wave-6f, published, Amendment 9) -> 8,380
  (wave-6i) = 412 + 730 published exact neither + 346 (w6a) + 48
  (w6b) + 346 (w6f) + 4 (w6i) + kept boundD3 6,494 (=
  pos(301729,60817) 896 + pos(2026009,53353) 3,216 +
  neg(1338397,1020548) 1,770 + neg(2992580,1533781) 474 +
  pos(8875105,825266) 24 + neg(17305348,12046613) 114).
  remaining===6494 asserted.

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.

## Amendment 12 (wave-6e judgment: pos(2026009,53353) exact neither 282; neither-orbit bound 7,490 -> 4,556)

The largest remaining unjudged branch (57% of the kept boundD3) is
judged, and this is the first branch carried through the full e18
two-pass design (Amendment 10). pos(2026009,53353) (classes 7,344,
boundD3 3,216) has NO prior period census (not in the bigd4 census,
not in census-mid2), so pass 1 measured it first: the published
Amendment 10 kit (e18pass1_bundle.js, pin 6f7ea900...) ran the pure
CF measure walk fresh in a single generation (isolated CWD, no kill,
no resume) and landed 8 cycles, sumLam 5,151,268,186, maxLam
858,595,550, groups 7,191/7,191 assigned, classes 7,344,
unresWalk=0, checkpoint complete=true. The measure's cycles #1-#4
reproduce the facts recovered from the torn checkpoint of the
reset-storm-killed earlier attempt EXACTLY (deterministic walk
confirmed end to end); cycles #5-#8 are new census facts. The cycle
structure splits into a w6i-like pairing of two lambda regimes
(858M x2, 429M x2, 858M x2, 429M x2) with only cycle#1 eventful
(events=1, lam 858,519,286, 1,178 groups / 1,200 classes); the other
seven cycles are all events=0 (short-circuit candidates under e19,
relevant if w6e is ever re-judged via the e19 interleaved walker).

- `scripts/make_e17w6e.py` (NEW, sha256
  d373cd6b114379a21f7e70992f01daf7aec165309da1db0c176c71e54a1269f6) +
  `scripts/my_sections_w6e.js` (NEW, sha256
  9afb5fd7e38a5ddc44b81b7254165a45d479c28061135ebcd38118c6cb3135d0):
  single-branch S2 on the e17 flat-stride driver with inter-cycle
  checkpoints (ckpt dir e16-ckpt-w6e-run1, E16_RESUME resume
  protocol, 1 cycle = max loss unit; S3 asserts the published
  wave-6f+w6i+w6c-landed baseline e15WBound===3216,
  remaining===2382) -> `scripts/e17w6e_wave6e.js` (bundle sha256
  c9b7707c78ad6078a217aff2d0ebeed2c65a005c429af6e8b521b8defa7e0f5c,
  95,454 B, pushed: both completing runs are driven by their
  bundles directly, the wave-6c protocol).
- `scripts/make_e17w6e_pair.py` (NEW, sha256
  ba300cb9dd5f50062009bc736dc8c566351d54d963be1b984cc3685f45e32659)
  + `scripts/my_sections_w6e_pair.js` (NEW, sha256
  26b7f17c496c18c9510cacfc21a8abe52b9162a26d7c22532221c0e025f0020a):
  identical sections with ckpt dir e16-ckpt-w6e-pair ->
  `scripts/e17w6e_pair.js` (bundle sha256
  a260f8b786ad0e6f6708dd1a0928cef6308cf18065f8d8bf5a0e7f31a5e8ef98,
  95,454 B, pushed), the first byte-pair re-execution driver.
- `scripts/make_e17w6e_pair2.py` (NEW, sha256
  8fd856b4a9e22071dfb705ece3efa8bcd2983c56faeadb1f0934752cedb28b11)
  + `scripts/my_sections_w6e_pair2.js` (NEW, sha256
  3aac4213a1b65a1451181e57b71c2ed6f5a8710932f8c7a4038cf7adf8936f98):
  identical sections with ckpt dir e16-ckpt-w6e-pair2 ->
  `scripts/e17w6e_pair2.js` (bundle sha256
  d43c5e43f9196fcb913a20818d15aae64dddae3a7d0d79de7794984c55c7234e,
  95,455 B, pushed; verified to differ from e17w6e_pair.js ONLY in
  the checkpoint-directory string), the driver of the published
  byte-pair generation (see below).
- Run history (Amendment 6 protocol in production; 1 cycle = max
  loss unit): the judgment run1 was launched 04:39:39Z in an
  isolated CWD (work-w6e-pass2/) with E15_WALK_CAP=858595550 (the
  measured maxLam) and E15_STREAM_DIAG=1. Generation 1 walked
  cycles #1-#5 (each lambda matching the pass-1 census exactly) and
  was killed by the ~05:10Z sandbox reset mid-cycle#6; its
  stdout/stderr were lost to the reset open-file sync gap, but its
  five cycle facts were recorded on the shared lane blackboard
  before the loss and its inter-cycle checkpoint (cyclesDone=5,
  assigned=4931) survived healthy. Generation 2 resumed with
  E16_RESUME=1 at 05:12:13Z (resume banner on stderr:
  `[e16 pos(2026009,53353)] resumed: assigned=4931 cyclesDone=5
  unresJudged=0 neitherConstr=0`), re-walked cycles #6-#8
  deterministically from the reduced entry states, and completed
  the branch at 05:21Z: checkpoint complete=true, cyclesDone=8,
  assigned=7191, unresJudged=0. The published stdout is generation
  2's (the resume banner is stderr-only, so the stdout is exactly
  the single-generation format: S1 57/57, the S2 banner, the W line,
  S3).
- `output/w6e-run1/e15.log` (NEW, sha256 see MANIFEST): S1 57/57,
  W pos(2026009,53353) classes=7344 DEAD=2754 live=4320 hardFpp=3378
  D2=162 D3=0 boundD3=3216 | pl=360 census main=38 flip=38 both=2
  neither=282 unreal=3960 | maxlam=858595550 maxwin=1717191246
  unres=0 constr=5 constrSkip=355 diffAlg=0/0,
  E15_TOTAL_BAD=0, plus the S3 arithmetic lines.
- `output/w6e-run1/w6e-run1-stream-diag.txt` (NEW): the untrimmed
  stderr stream diagnostics of the completing generation 2 (no
  UNDICI banner lines): the `[e16 ...] resumed: assigned=4931
  cyclesDone=5` line plus the cycle #6-#8 stream lines of
  pos(2026009,53353). Cycles #1-#5 predate this generation's
  checkpoint; their lambdas are in the census jsonl (generation 1's
  stderr was lost to the reset, its five cycle facts having been
  recorded on the lane blackboard and re-derived identically by the
  byte-pair's fresh generations, which carry all 8 cycle stream
  lines).
- `output/w6e-run1/pos_2026009_53353_.e16ckpt.json` (NEW): the
  complete=true audit checkpoint (cyclesDone=8, assigned=7191,
  catNeither=282, unresJudged=0).
- Byte-pair (three fresh generations, one with full logs -
  operational disclosure): the first pair attempt (e17w6e_pair.js,
  ckpt dir e16-ckpt-w6e-pair, isolated CWD work-w6e-pair/, launched
  05:22Z) walked all 8 cycles fresh in its own container and
  completed, but its stdout/stderr had been redirected to a
  container-local path OUTSIDE the shared staging tree and are not
  recoverable; its complete checkpoint IS in the shared tree and is
  byte-identical to the run1 checkpoint (same sha256
  3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856:
  complete=true, cyclesDone=8, assigned=7191, catNeither=282). A
  second launch of the same bundle (05:31:12Z, ckpt dir
  work/e16-ckpt-w6e-pair) landed cycle#1 (lam 858,519,286, events=1,
  1,178 groups / 1,200 classes, matching the census digit-for-digit)
  and then stalled with the end of its container; its stdout is
  likewise not in the shared tree. The PUBLISHED pair evidence is
  therefore a third fresh generation with logs written inside the
  shared tree: `output/w6e-pair/e15.log` (the pair2 kit
  e17w6e_pair2.js, launched 05:49:10Z in the isolated CWD
  work-w6e-pair2/, single fresh generation, no kill, no resume,
  completed 06:07Z) is byte-identical to
  output/w6e-run1/e15.log (sha256
  b436a47b9058e2bd2feec12ada7e48271302355ca8bbfb112cbb8005255778f9,
  both runs), the pair2 stream diag
  `output/w6e-pair/w6e-pair-stream-diag.txt` carries all 8 cycle
  stream lines of the fresh generation (matching the judgment run's
  facts digit-for-digit, including events=1 on cycle#1 and the
  858M/429M pairing pattern), and the pair2 final checkpoint
  `output/w6e-pair/pos_2026009_53353_.e16ckpt.json` is
  byte-identical to the run1 checkpoint (same sha256
  3893bb2ebee0a9f43428d055e71f097d7291405b0f5c1337c32aa0bd812fd856:
  same assigned key list in the same deterministic order, same
  counts, complete=true, cyclesDone=8, assigned=7191). So a
  resumed generation (run1 gen2, cycles #6-#8) and TWO fresh
  generations (the first pair attempt, cycles #1-#8, ckpt-only;
  pair2, cycles #1-#8, full logs) agree on every output byte.
- Cross-implementation checks: the judgment run's 8 cycle lambdas
  (generation 1's #1-#5 + generation 2's #6-#8, all re-derived by
  the pair generations) reproduce the pass-1 measure's
  census EXACTLY (all 8 (lam, events, groups, classes) tuples
  identical; the measure is the independent e18pass1_bundle.js kit,
  a different bundle from the judgment e17w6e_wave6e.js, and the
  measure's own cycles #1-#4 already reproduced the torn-checkpoint
  recovery facts); the 8-cycle lambda multiset is closed under the
  two regimes with 858,519,286 / 858,546,724 / 858,595,550 /
  858,563,786 and the 429M cluster 429,266,101 / 429,230,829 /
  429,279,165 / 429,266,745.
- `data/w6e-cycle-census.jsonl` (NEW): the 8-cycle census in
  machine-readable form (key, cycle, lam, events, groups, classes);
  Sigma-lam 5,151,268,186, 7,191/7,191 groups; only cycle#1
  eventful (events=1).
- Bound arithmetic (S3, asserted in-run): neither-orbit
  (class-level) bound, operative chain at run start (waves 1-4 +
  6a + 6b + 6f + 6i + 6c published): 20,432 -> 18,060 (wave-1) ->
  14,788 (wave-2) -> 13,368 (wave-3) -> 12,764 (wave-4, published)
  -> 10,966 (wave-6a) -> 10,326 (wave-6b, published) -> 8,528
  (wave-6f, published, Amendment 9) -> 8,380 (wave-6i, published,
  Amendment 11) -> 7,490 (wave-6c, published, Amendment 7) ->
  4,556 (wave-6e) = 412 + 730 published exact neither + 346
  (w6a) + 48 (w6b) + 346 (w6f) + 4 (w6i) + 6 (w6c) + 282 (w6e) +
  kept boundD3 2,382 (= neg(1338397,1020548) 1,770 +
  pos(8875105,825266) 24 + neg(2992580,1533781) 474 +
  neg(17305348,12046613) 114). remaining===2382 asserted.

11x11 empty-board outcome: UNKNOWN. This amendment changes no verdict;
verdicts are NOT consumed; WIN/LOSS adjudication is chain-owner-only.
pn/dn and solved counts are not distances or outcomes. check.py/build.py
not run (no repo checkout in this environment; standing disclosure).
Author computer unreachable this session.
