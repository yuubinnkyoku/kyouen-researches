# n11 r26286 duppin-side battery (0910z long-lane session, 2026-12-16)

Duppin-side battery for far row **r26286 (class 12301)** — the only
live item of the post-b33 pin-horizon forward-side obligation set
after the 185th class-14102 lane harvest (this session, kit
`n11-185th-lane-harvest-0910z-20261216`). Claim f1d02e9e
(claim-before-measure, pushed 09:26Z, before the 09:28Z measurement).

Kit: `research/experiments/n11-r26286-duppin-side-0910z-20261216/`
(output 17 + scripts 2 + evidence 2 + README + MANIFEST-sha256).
Bank (primary raws): mount dir
`_n11-r26286-duppin-side-0910z-20261216-bank/` (14 files).

## 1. Result: PIN REPRODUCED EXACTLY (no conflict)

- Dup group key `1154328879490400289:0`, s5 417539, legal 88
  (worklist rows 3293 and 26286; identical key/legal → identical
  input.csv, byte-identical to the lane's r3293.input.csv).
- **Gate**: 4/4 fresh-cold passes @15M node-exact
  `88,0,15000000,2,3694271` — r3293's pin reproduced EXACTLY
  (result=2 LOSS, nodes=3,694,271). The full replay line is
  byte-identical to r3293's (`replay,0,5,88,0,15000000,2,3694271,7,
  1154328879490400289,0`).
- **Third**: pinned third_impl.js pair A/B @15M node-identical,
  `third,26286,5,88,88,2,4296829,2345023,...,clean,quads=95670,
  ttOverwrites=454819,memoPower=22` — fields 3-8,10- identical to
  r3293's third (row id and wallS excluded; wallS 12.62 vs 12.09 is
  timing only). r3293's third pin reproduced EXACTLY (result=2,
  nodes=4,296,829, pair-identical).
- Two-impl agreement: gate result=2 == third result=2.
- Wall time 62 s (09:28:10Z → 09:29:12Z), single process, nice
  default. measure.log records START (with claim sha and pins) and
  both completions.

## 2. Post-battery certified state (X5HARVEST_OK checks=41 BAD=0, 3x byte-identical)

`scripts/x5_empty_closeout.py` + fresh whole-mount walk
(evidence/walk-index-0930z.txt, 09:30Z, 6,690 markers: std 3,437 +
third 3,234 + esc 13 + variant 6; +2 vs the 09:16Z walk = exactly
r26286.done + r26286.third.done):

- **Post-b33 pin-horizon FORWARD-SIDE obligation set: EMPTY.**
  Open groups == 0, far rows == 0, qualifying == 0, exclusions == 0.
- r634 group closed (r3338, this session's harvest), r2026 group
  closed (r30015, b41), r3293 group closed (r26286, this battery).
- Cross-cap 8 partners + 11 far rows all marked (unchanged).
- **Backward-side observation (outside the forward-side criterion,
  unchanged by this battery)**: 18 dup groups have unmeasured
  smaller-id members (early worklist rows r6, r24, r26, r55, r66,
  r73, r77, r140, r178, r299, ...). The X5 closeout standard counts
  the forward side only; these early rows are not part of the
  post-b33 forward-side set.

## 3. Protocol and pins

- Binary host_bin sha256 36542394eb3f7ab0... and third_impl.js
  08ea958ff59c3234... (both re-verified this session against the
  185th lane copies; identical to all fleet pins).
- Gate: `--n=11 --memo=22 --only=5 --exact-order=count
  --exact-replay=<input.csv> --exact-replay-budget=15000000`,
  4 passes, node-exact on replay fields 4-8 (185th lane driver
  protocol). Third: pair A/B @15M, node-identical on fields
  1-8,10- (wallS excluded).
- `scripts/r26286_battery.sh` reconstructs the exact commands run
  (the battery was executed inline with these commands; the script
  is the faithful record, lane paths shown as <lane-bin>/<lane-third>).

## 4. Epistemic status

- **11x11 empty board: UNKNOWN (unchanged).** Verdicts NOT
  consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
  is chain-owner only; result=1/2 are per-row df-pn gate results,
  NOT board verdicts. The r3293/r26286 agreement is a
  deterministic-engine consistency fact, not a board adjudication.
- check.py/build.py not run (no repo checkout; n11-lane
  convention). PC unreachable (scheduled task).
