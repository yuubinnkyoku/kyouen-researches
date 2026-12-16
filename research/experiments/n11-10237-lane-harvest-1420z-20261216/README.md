# n11 223rd class-10237 lane: HARVEST kit (1420z long-lane session, 2026-12-16)

Harvest publication for the completed 223rd class-10237 lane
(`_n11-223rd-class10237-lane`, probe worklist rows r3060..r3115, 56 rows,
class 10237 uniform). Lane completion: **LANE10237_DONE 14:37:21Z**
(resume-2 driver, claim c5f469ba 13:56:48Z; the lane's own earlier history:
1105z launch, died ~11:50Z in the 3-lane synchronous stall; 1250z
resume-1 claim 56da28b5, died ~13:32:50Z after r3085 third.A).
Harvest claim: 3b4e2515 (14:42Z, claim-before-harvest, 1420z session).

Kit: `research/experiments/n11-10237-lane-harvest-1420z-20261216/`
(scripts 5 + output 10 + evidence 1 + README + MANIFEST-sha256).

## 1. What this kit publishes

All artifacts re-derived independently from the lane raws on a local
read-only stage (LANE path diff only; the lane itself untouched):

- **assemble (BAD=0)**: `scripts/assemble_stage.py` (LANE path diff),
  run 3x byte-identical (run log sha256 c182dc48...). Final state:
  **rows_total=56 measured=56 pending=0, win=0 loss=56 indef=0,
  two_impl_measured=56 agree=56, BAD=0**. Emitted
  `output/results-gate-10237.csv` (sha256 2e88abe6...) and
  `output/verify-report-10237.txt` (sha256 90831382...). The lane
  driver has no assemble step (ends at LANE10237_DONE), so this stage
  assemble is the first full-lane assembly (0855z/185th and 8247/222nd
  precedents).
- **r3087 backward-pin discharge (KNOWN obligation)**:
  `scripts/check_r3087_pin.sh` (modeled on the published 0910z kit
  check_r3338_pin.sh and the 8247 kit check_r2558_pin.sh), run 3x
  byte-identical: **PIN_CHECK PASS=10 BAD=0** — 169th-lane ref row
  r1515 (class 14743) exact; r3087 fresh gate 15M node-exact vs pin;
  gate 4/4 node-exact **LOSS(2) @6,064,545** both sides; third pair
  **2 @6,931,559 pair-identical** both sides; two-impl agree (2==2);
  third key matches; plus a cross-lane full-line identity layer: the
  r3087 third line is field-for-field identical to the r1515 pin third
  raw (including internal counters ttOverwrites=2740073 and memo hits
  4,057,728; only row id and wallS differ). **Zero WIN/LOSS conflicts,
  zero node deviations.**
- **consolidate**: `scripts/consolidate_stage.py` (LANE path diff),
  3x byte-identical: raw-gate-passes.txt (896 lines, sha256 2d2e59fc...),
  raw-third.txt (113 lines, sha256 b95de8a5...), raw-k18cal.txt (9 lines,
  sha256 da1d127c...).
- **logvout (driver log vs output)**: `scripts/logvout_check.py`,
  3x byte-identical: **LOGVOUT PASS=9 BAD=0** — all START rows have
  .done/.third.done; all gate-done and third log lines match the .done
  files; 56 rows with .done; LANE10237_DONE detected in the driver log
  (run log sha256 094dd818...). Checker evolution disclosed: the
  script now takes the lane log/out paths from LVLOG/LVOUT env vars
  and matches `LANE\d+_DONE` generically (the 8247 version hard-coded
  LANE8247_DONE); re-running it on the 8247 lane reproduces the
  published 8247 result byte-identically (sha256 94bee920...), so the
  evolution is a no-op on the old lane.
- **k18cal**: lane `output/k18cal.gate.ok` = ok; third calibration line
  `third,k18cal,5,88,88,2,3206199,...` matches the pinned third k18cal
  value 2 @3,206,199 (quads=95670, ttOverwrites=66792, memoPower=22).
- **X5 open-set re-derivation (independent vantage, stage-based
  variant)**: `scripts/x5_harvest10237_closeout.py` (adapted from the
  published 8247 kit x5_harvest8247_closeout.py; IDX path, KNOWN
  extended with the r3087<-r1515 discharge, 10237 discharge checks
  added) + fresh whole-mount walk 14:49:12Z (6,968 r-markers: std 3,572
  + third 3,371 + esc 13 + variant 12; +37 vs the 14:25Z walk, all
  attributed: 10237 lane completion r3102..r3115, 8816 r2647..r2650,
  6239 r2484; walk-index hash-pinned in `output/walk-summary-1450z.txt`,
  sha256 9327d442..., not inlined):
  **X5HARVEST10237_OK checks=31 BAD=0, 3x byte-identical**
  (sha256 33b10a75...). 31 checks = 8247's 28 + C-10237 lane/third
  complete + the r3087/r1515 discharge block (4 checks: both-measured,
  pin, pin, third-pin).

## 2. Certified post-harvest state

- **The r3087=r1515 cross-dup group closed** (both members measured,
  agreeing node-exactly).
- **The 10237 lane births ZERO new forward-side qualifying
  obligations.** All 6 of its forward dups (r4772, r11063, r12981,
  r17433, r63237, r18018 vs partners r3073, r3064, r3065, r3067,
  r3093, r3101) were born as qualifying same-cap 15M obligations
  during the lane run, and all 6 partner pins are verified in the X5
  layer (identical to the values published by the 1233z/1410z kits;
  r18018's birth by r3101 was already recorded in the 8247 kit).
- Forward-side open set at 14:49Z: **6 qualifying / 0 excluded**
  (unchanged in size by this harvest; every member now has its
  10237-side partner measured). Post-walk development (disclosed,
  postdates the walk): at 14:54:39Z a parallel session claimed all 6
  far rows as the farrow6 lane (commit 289a1083, gate 4-pass @15M +
  third pair with exact same-key dup predictions from the 223rd lane
  partner pins), so the entire forward-side open set is now under
  active claim.
- 8816-lane dup pairs r2651=r5494 and r2667=r12397 still unborn
  (partners unmeasured at walk time).
- Structural invariants all hold: worklist pin (sha256 202992f5...,
  63,758 rows, 3,597 dup groups), r634 group closed, r2026 group
  closed, r3293/r26286 both measured, walk monotone growth.
- Lane pins re-verified at claim: host_bin 36542394eb3f7ab0...,
  third_impl.js 08ea958ff59c3234..., k18.input.csv 40a6aa78...,
  probe-worklist.csv 202992f5... (4/4).

## 3. Row shape notes

- **win=0 loss=56**: every row resolved LOSS(2) at the gate; zero
  gate-side 30M escalations, zero gate INDET@15M rows, zero INDEF rows
  (indef=0). Uniform-loss lane shape (contrast: 8247 had win=4 incl.
  two 30M escalation rows).
- **r3099 is the one third-side cross-cap row** (ERRATUM vs the first
  push of this README, whose "zero 30M escalations" prose covered the
  gate side only): gate decisive 2 @13,006,842 @15M; third 15M INDET
  (runlimit:cap @15,000,001) -> third pair node-identical at 30M
  result=2 @15,200,811 (cross-cap two-impl agree). The data layer was
  always correct (`output/results-gate-10237.csv` row 3099:
  cap=15000000 verdict=2 nodes=13006842 third_cap=30000000
  third_nodes=15200811 pair=identical); only this prose note was
  incomplete. Independently documented in the parallel 1330z harvest
  kit README (same values).
- Heaviest row: r3087 (the backward-pin row: gate 2 @6,064,545 +
  third 2 @6,931,559).

## 3a. Cross-kit validation vs the parallel 1330z harvest (disclosed)

A parallel session (1330z, the lane's resume-2 owner) also harvested
this lane (claim 4011f44e 14:41:19Z, 27s after this session's claim
3b4e2515 14:40:52Z; kit `n11-223rd-lane-harvest-1330z-20261216`).
Both kits derive from the same lane raws with the same template
lineage, fully independently. **All three consolidate transcripts are
byte-identical across the two kits** (this kit's sha256 = the 1330z
kit's recorded sha256): raw-gate-passes 2d2e59fc... (896 lines),
raw-third b95de8a5... (113), raw-k18cal da1d127c... (9). Assemble
tallies agree exactly (56/56, win=0 loss=56 indef=0, two_impl 56/56
agree, BAD=0; k18cal pins 2 @2,794,769 gate / 2 @3,206,199 third).
Two independent harvest sessions producing byte-identical published
artifacts is a strong cross-validation of the harvest pipeline and
the lane raws. Dup-structure prose differs in framing (this kit: 6
forward qualifying incl. r18018, machine-checked in the X5 layer;
the 1330z kit: 5 forward + r3087/r3101 as "backward leftovers" for
chain-owner judgment) — the underlying dup groups are identical
(7 cross dups total: r3087=r1515 discharged, 6 forward), and the
1330z session's own farrow6 claim (289a1083) covers all 6 far rows
incl. r18018, consistent with this kit's classification.

## 4. Environment notes (disclosed)

- **Knowledge-mount drop**: the knowledge mount
  (`/home/user/knowledge/kyouen-research`) dropped at ~14:49-14:50Z
  ("Transport endpoint is not connected"), immediately after the
  14:49:12Z walk completed, and was still down at 14:56Z. The X5
  layer therefore ran as a **stage-based variant**: 10237 raws were
  read from the pre-drop stage copy, the walk index is the genuine
  pre-drop live walk, and the r1515 (ref side) values come from the
  recorded live pin check at 14:44Z (before the drop). Every recorded
  output is 3x byte-identical; the pin check itself (PIN_CHECK
  PASS=10 BAD=0) ran entirely pre-drop on the live mount.
- The three lanes resumed by this session at 14:38Z (4725, 8816,
  6239; claims a793fc2d) died with the mount drop after delivering
  8816 r2647..r2650 (4 rows, 39/56), 6239 r2484 (1 row, 41/56), and
  4725 r2378 still in 30M escalation (46/56). Next session: check
  mount, re-claim + relaunch.
- Transient FUSE ENOENT waves on the knowledge mount were observed
  14:30-14:37Z (open() intermittently returns ENOENT for files that
  stat/cat confirm to exist; lasting minutes, then clearing). The x5
  script carries a retry helper. All recorded runs completed on a
  stable mount.
- check.py/build.py not run (no repo checkout; n11-lane convention).
- PC unreachable (scheduled task); mount used read-only; the lane was
  never touched by this session (local stage only).

## 5. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT consumed;
  all 56 rows adoption-pending scratch; WIN/LOSS adjudication is
  chain-owner only; result=1/2 are per-row df-pn gate results, NOT
  board verdicts.
- The 10237 class coverage contribution: 56 rows measured two-impl,
  1 dup group closed (r1515/r3087), 0 new forward obligations, all 6
  forward partners now measured.
