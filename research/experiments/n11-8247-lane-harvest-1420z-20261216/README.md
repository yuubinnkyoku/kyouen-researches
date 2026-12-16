# n11 222nd class-8247 lane: HARVEST kit (1420z long-lane session, 2026-12-16)

Harvest publication for the completed 222nd class-8247 lane
(`_n11-222nd-class8247-lane`, probe worklist rows r2556..r2611, 56 rows,
class 8247 uniform). Lane completion: **LANE8247_DONE 14:01:59Z**
(resume-2 driver, carried by the 1305z session from claim 374474d6;
the 222nd lane's own earlier history includes the 1150z launch and
1305z resume). Harvest claim: 74c2c749 (14:24Z, claim-before-harvest,
1420z session).

Kit: `research/experiments/n11-8247-lane-harvest-1420z-20261216/`
(scripts 5 + output 10 + evidence 1 + README + MANIFEST-sha256).

## 1. What this kit publishes

All artifacts re-derived independently from the lane raws on a local
read-only stage (LANE path diff only; the lane itself untouched):

- **assemble (BAD=0)**: `scripts/assemble_stage.py` (one-line LANE path
  diff vs the lane's own `scripts/assemble_lane8247.py`), run 3x
  byte-identical (sha256 of run log 6b87011c...). Final state:
  **rows_total=56 measured=56 pending=0, win=4 (r2558, r2559, r2560,
  r2587) loss=52 indef=0, two_impl_measured=56 agree=56, BAD=0**.
  Emitted `output/results-gate-8247.csv` (sha256 1c8dfa43...) and
  `output/verify-report-8247.txt` (sha256 fb61b8cc...). The lane driver
  has no assemble step (ends at LANE8247_DONE), so this stage assemble is
  the first full-lane assembly (0855z/185th precedent).
- **r2558 backward-pin discharge (KNOWN obligation)**:
  `scripts/check_r2558_pin.sh` (modeled on the published 0910z kit
  check_r3338_pin.sh, git blob 0ff097ba), run 3x byte-identical:
  **PIN_CHECK PASS=10 BAD=0** — 167th ref row r1415 exact (gate done
  `1 4318696 15000000`, third done `1 5010375 15000000 pair-identical`,
  facts key/legal exact); r2558 fresh gate 15M node-exact vs pin; gate
  4/4 node-exact; third pair node-identical result=1 @5,010,375;
  two-impl agree (1==1); third key matches; **plus a cross-lane
  full-line identity layer**: the r2558 third line is field-for-field
  identical to the r1415 pin third raw (fields 1,3-8,10-, including
  internal counters quads=95670, ttOverwrites=938372, memoPower=22 and
  memo hits 2,788,918; only row id and wallS differ).
- **r2560 and r2580 HIDDEN backward-pin discharges (new this harvest)**:
  the lane README (2026-12-13 prep) listed r2560=r2499 (class 6239) and
  r2580=r3646 (class 9211) as "unmeasured / no pin obligation yet".
  Both partner sides had in fact already been measured on 2026-12-14
  (`_n11-r2499-mutual-side-1425z-20261214-bank/`,
  `_n11-pinhorizon25-side-2050z-20261214-bank/`), so the lane's fresh
  measurements were live pin reproductions. Both discharge node-exactly:
  - r2560 vs r2499: gate 4/4 node-exact result=1 @4,220,602 @15M both
    sides; third pair 1 @4,836,443 pair-identical both sides; third
    full-line identity incl. ttOverwrites=802800, memo hits 2,741,194.
  - r2580 vs r3646: gate 4/4 node-exact result=2 @5,747,889 @15M both
    sides; third pair 2 @6,672,304 pair-identical both sides; third
    full-line identity incl. ttOverwrites=2483372, memo hits 3,708,937.
  Field-for-field transcripts in `evidence/pin-raws-comparison.txt`.
  **Zero WIN/LOSS conflicts, zero node deviations across all three
  cross dups.** The stale-prose finding (README dup analysis predating
  the 2026-12-14 partner measurements) is disclosed here; the pin
  obligations existed and were discharged cleanly.
- **consolidate**: `scripts/consolidate_stage.py` (LANE path diff), 3x
  byte-identical: raw-gate-passes.txt (912 lines, sha256 52502fc8...),
  raw-third.txt (114 lines, sha256 f2afc2d6...), raw-k18cal.txt (9 lines,
  sha256 732b10ae...).
- **logvout (driver log vs output)**: `scripts/logvout_check.py`, 3x
  byte-identical: **LOGVOUT PASS=9 BAD=0** — all START rows have
  .done/.third.done; all gate-done and third log lines match the .done
  files; 56 rows with .done; every row has 4 gate passes at the
  resolving cap and a third A/B pair at the cap recorded in .third.done
  (30M escalation rows r2559/r2579 included; the first draft of this
  checker missed 30M third pairs and was fixed before recording —
  the BAD=2 intermediate is disclosed, it was a checker bug, not a
  lane anomaly).
- **k18cal**: lane `output/k18cal.gate.ok` = ok; third calibration line
  `third,k18cal,5,88,88,2,3206199,...` matches the pinned third k18cal
  value 2 @3,206,199 (quads=95670, ttOverwrites=66792, memoPower=22).
- **X5 open-set re-derivation (independent vantage)**:
  `scripts/x5_harvest8247_closeout.py` (adapted from the published
  1305z session script x5_current_1410z.py; IDX path, KNOWN extended
  with r63237<-r3093, 8247 discharge checks added) + fresh whole-mount
  walk 14:25Z (6,931 r-markers: std 3,554 + third 3,352 + esc 13 +
  variant 12; +16 vs the 1410z walk, all attributed to 10237 rows
  r3094..r3101, 0 removed; walk-index hash-pinned in
  `output/walk-summary-1425z.txt`, sha256 ab88abb0..., not inlined):
  **X5HARVEST8247_OK checks=28 BAD=0, 3x byte-identical**
  (sha256 f54e63e4...).

## 2. Certified post-harvest state

- **All three cross-dup groups closed** (r1415/r2558, r2499/r2560,
  r3646/r2580: both members measured, agreeing node-exactly).
- **The 8247 lane births ZERO new forward-side qualifying obligations.**
- Forward-side open set at 14:25Z: **6 qualifying / 0 excluded**, far
  rows r4772, r11063, r12981, r17433 (10237 partners, same-cap 15M),
  r63237 (born 14:08:09Z, 1410z kit), and **r18018 (NEW, born
  14:23:20Z by the 10237 lane's r3101: gate 2 @4,364,740 @15M + third
  pair 2 @5,048,801 pair-identical — NOT born by this lane)**.
- 8816-lane dup pairs r2651=r5494 and r2667=r12397 still unborn
  (partners unmeasured at walk time).
- Structural invariants all hold: worklist pin (sha256 202992f5...,
  63,758 rows, 3,597 dup groups), r634 group closed, r2026 group
  closed, r3293/r26286 both measured, walk monotone growth.
- Lane pins re-verified at claim: host_bin 36542394eb3f7ab0...,
  third_impl.js 08ea958ff59c3234..., k18.input.csv 40a6aa78...,
  probe-worklist.csv 202992f5... (4/4).

## 3. Row shape notes

- 30M escalation rows: r2559 (gate INDET@15M -> 30M WIN(1)
  @22,472,942; third INDET@15M -> 30M pair 1 @26,481,281) and r2579
  (gate decisive 2 @14,728,001 @15M; third INDET@15M -> 30M pair 2
  @17,208,814; cross-cap row). Both two-impl agreeing; no INDEF rows
  remain in this lane (indef=0).
- Heaviest row: r2587 (WIN(1) gate @10,051,552 + third 1 @11,774,160).

## 4. Environment notes (disclosed)

- Transient FUSE ENOENT waves on the knowledge mount were observed
  14:30-14:37Z (open() intermittently returns ENOENT for files that
  stat/cat confirm to exist; lasting minutes, then clearing; not
  reproducible by heavy listdir/open patterns). The x5 script carries
  a retry helper and reuses content read earlier in the same process
  where a second open of the same file failed. All recorded runs
  completed on a stable mount; 3x byte-identity of every recorded
  output guards against mid-wave corruption.
- check.py/build.py not run (no repo checkout; n11-lane convention).
- PC unreachable (scheduled task); mount used read-only; the lane was
  never touched by this session (local stage only).

## 5. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
  all 56 rows adoption-pending scratch; WIN/LOSS adjudication is
  chain-owner only; result=1/2 are per-row df-pn gate results, NOT
  board verdicts.
- The 8247 class coverage contribution: 56 rows measured two-impl,
  3 dup groups closed, 0 new forward obligations.
