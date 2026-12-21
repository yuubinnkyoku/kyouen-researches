# 241st host kit: class-25835 closeout (probe worklist rows 969-1021, 53 rows)

The class-25835 lane (`_n11-156th-class25835-lane/`) is complete:
**LANE25835_DONE at 2026-12-08 20:16:12Z**. This kit publishes the
full closeout: every input, every raw pass, the assembled results,
the verification report, and the scripts, so the whole segment is
independently re-verifiable from this kit alone.

## Final assembled state (assemble_lane25835.py, BAD=0)

- rows_total=53 measured=53 pending=0
- In-lane verdicts: **40 WIN / 10 LOSS / 3 INDET**
  (indef_rows = r985, r1009, r1019)
- In-lane two-impl agreement: 48/48 (every row with both a
  decisive gate and a decisive third pair in-lane agrees).
- Dupkey: intra-segment 0; cross vs rows 1..968 = 0
  (string-compared, re-derivable with the README one-liner).
- k18 calibration chain complete (raw-k18cal.txt).

## External resolutions (all published kits, independently verifiable)

Five rows needed evidence beyond the lane's 30M caps. Each is
resolved by a published, pinned kit with two-implementation
agreement:

- **r985** (gate-indef-30m in-lane, third runlimit:cap @30M):
  235th host kit `n11-indef100m-batteries-r985-r1009-two-hundred-thirty-fifth-host/`
  - pinned 100M battery: gate 4/4 node-exact WIN(1) @33,210,132,
    third A/B pair node-identical WIN(1) @39,762,602. The lane's
    own EXPLORATORY 100M run had already agreed (thirdx pair
    node-identical [1,39762602], 2026-12-07 05:50:03Z); those
    exploratory raws are included here in
    `output/exploratory-100m/` for completeness.
- **r1009** (gate-indef-30m in-lane, third runlimit:cap @30M):
  same 235th host kit - gate 4/4 node-exact WIN(1) @31,555,497,
  third pair WIN(1) @37,256,800.
- **r989** (in-lane gate 30M 4/4 node-exact WIN(1) @26,328,003,
  third runlimit:cap @30M): 221st third-60M kit - third pair
  node-identical WIN(1) @31,602,512 @60M.
- **r1016** (in-lane gate 30M 4/4 node-exact WIN(1) @25,074,499,
  third runlimit:cap @30M): 236th third-60M kit (commit fa8e3e81)
  - third pair node-identical WIN(1) @30,333,867 @60M.
- **r1019** (gate-indef-30m in-lane, third runlimit:cap @30M):
  240th host kit `n11-r1019-indef100m-battery-two-hundred-fortieth-host/`
  (commit a847c45c) - pinned 100M battery: gate 4/4 node-exact
  WIN(1) @32,535,891, third A/B pair node-identical WIN(1)
  @39,178,595, verify-indef100m-240th.py ALL PASS.

Counting these published external resolutions, all 53 rows have
two-implementation verdicts: **43 WIN / 10 LOSS / 0 unresolved**.
Class 25835 is therefore a row-secured class candidate (census
confirmation pending; the census parser and queue are owned by the
census process, not this kit).

## Incident history (this lane, all disclosed on main at the time)

- gen-14 driver died ~17:57Z mid r1017 30M pp3 (reclaim 9b35b808,
  relaunch 18:57Z).
- 19:05Z env reset of the then-hosting session killed both its
  drivers mid-flight (disclosed on main); relaunch resume-safe.
- 19:47Z env reset (this session's over-long bash call) killed
  gen-16 mid r1020 third pair; gen-17 relaunch 19:48:45Z resumed
  at r1020 third.B only (disclosed in the 34912 reclaim log,
  commit 1875b904). No completed pass was ever re-run.

## Kit contents

- `input/`: k18.input.csv (fleet pin 40a6aa78...), 53 per-row
  rNNN.input.csv, rows969-1021-facts.txt (all byte-identical to
  the lane copies; the facts file cross-checks 53/53 against the
  per-row inputs, both re-derived from the pinned worklist
  202992f5434aeeaa...).
- `output/`: lane25835.log (full driver log), raw-gate-passes.txt
  parts 1-3 of 3 (1216 lines: every 15M/30M gate pass, tagged
  row,cap,pp), raw-third.txt (127 lines: every third A/B pass),
  raw-k18cal.txt, results-gate-25835.csv, verify-report-25835.txt
  (BAD=0), exploratory-100m/ (the r985 in-lane exploratory 100M
  raws, verbatim).
- `scripts/`: lane25835.sh (driver), assemble_lane25835.py
  (independent re-parse, BAD=0), consolidate_lane25835.py,
  gather_raw_25835.py (kit raw builder).
- `queue.txt`: the 53-row worklist queue.
- `MANIFEST-sha256`: pins every kit file.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed by this kit; WIN/LOSS adjudication
for the class-25835 chain is chain-owner only. check.py / build.py
not run (no repo checkout; customary disclosure).
