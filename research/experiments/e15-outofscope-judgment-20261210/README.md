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

- Wave-3 covers 26 of 38 out-of-scope branches; 12 remain unjudged (kept
  boundD3 12294). Of these, 2 have measured representative lambda
  136.9M / 171.6M (pos(823021,1537), pos(45901,40933); wave-4 candidates
  under the per-cycle streaming judgment design, which is implemented and
  regression-verified against run5), 1 is a measurement timeout
  (pos(2062141,205)), and 9 are unmeasured (largest boundD3:
  pos(2026009,53353) 3216, pos(471745,99793) 2144, pos(2062141,205) 2144,
  neg(1338397,1020548) 1770). Branches whose period exceeds the walk cap
  need a constructive e16 design rather than more walking.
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
