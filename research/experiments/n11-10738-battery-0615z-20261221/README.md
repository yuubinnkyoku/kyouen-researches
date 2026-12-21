# n11-10738 battery (0615z, 2026-12-21) — class 10738@59 cost-child battery

Class 10738 (viable_rank 78 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `78,10738,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0615z-10738-battery-claim.md).
Second task of the 0545z long-lane session (first task: class-6490 takeover
resume, COMPLETE 2/59 STOP_AT_WIN, WIN child 158676 two-impl, closure
05497fd6).

## Keys

- input/keys-10738.txt: the 59 class-10738-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 10..5258),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  100.983 (min 81, max 110).
- Dual-service keys (2): 348751 (10738+13397, partner COMPLETE in the
  0730z/0230z battery - independent re-measurement cross-check against its
  published rows), 167027 (4763+10738, partner COMPLETE in the 0920z/2330z
  battery - same cross-check). No key serves the in-flight 9906/4270
  batteries (machine-checked from the CSV).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (inline in
  scripts/measure_10738.sh, resume-safe via k18cal-start.done /
  k18cal-end.done). Pins: gate `88,0,15000000,2,2794769` (2 passes
  node-exact), third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792.
- Per key: legal probe (third cap=1, fail-closed against the keys-file
  expected legal), gate 4 fresh-cold passes @15M (node-exact on replay
  fields), 4/4 INDET -> 30M battery (b1..b4), third A/B pair at the
  resolving cap, third INDET at cap -> A30/B30 escalation @30M,
  STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Resume-safe per-key raw + done markers; driver invoked in detached
  slices (setsid nohup) with a wall budget and polled.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a5
  3e8f34ed375e51febc3df) and third_impl.js (sha256 08ea958ff59c3234ec5ac55
  c5c40689bd0999a34e101a88ea0546800cc4a1998), staged byte-exact from the
  published 6490 kit (0400z staging 66808aa7, same closed lineage;
  sha-verified at staging and fail-closed in the driver).
- Publication policy (env-reset lesson): publish per-key raws at every key
  completion / small batch, not only at closure.

## Status

- **IN PROGRESS (0/59 published at kit staging).**
- k18cal START PASS at staging on this host (both pins node-exact: gate
  `88,0,15000000,2,2794769` 2 passes, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
