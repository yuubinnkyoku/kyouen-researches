# n11-6490 battery (0400z, 2026-12-21) — class 6490@59 cost-child battery

Class 6490 (viable_rank 76 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `76,6490,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0400z-6490-battery-claim.md, 7e30818e).
**Takeover resume by the 0545z session**
(research/claims/2026-12-21-0545z-6490-resume-claim.md, 43fd9ecf): the
0400z claimant went silent for ~1h40m across two env resets with zero
measured keys published; kit re-staged from published blobs (MANIFEST
sha256 10/10 OK on the takeover host), k18cal reset-recovery bracket
rr1/rr2+thirdRR run on the takeover host BEFORE the first key, both pins
node-exact (gate `88,0,15000000,2,2794769` rr1/rr2, third
`third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792 thirdRR).

## Keys

- input/keys-6490.txt: the 59 class-6490-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 24..5304),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  102.949 (min 92, max 110).
- Dual-service keys (3): 221610 (6490+7397, partner unmeasured -
  measurement-order optimization), 158676 (4270+6490, partner is the
  completed 0345z 4270 battery - independent re-measurement cross-check,
  append-only separate kit, disturbs nothing), 168519 (6490+12213, partner
  unmeasured - measurement-order optimization). No key serves the
  34922/4364 batteries (machine-checked).

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (inline in
  scripts/measure_6490.sh, resume-safe via k18cal-start.done /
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
  published 9478 kit (0215z closure 24301992, same closed lineage),
  sha-verified at staging and fail-closed in the driver.
- Publication policy (env-reset lesson): publish per-key raws at every key
  completion / small batch, not only at closure.

## Status

- **IN PROGRESS (1/59 published, 0545z takeover). 0 WIN so far.**
- 221610: LOSS(2) two-impl @15M (gate 4/4 fresh-cold node-exact 2,537,911;
  third A/B pair-identical 2,877,806/1,707,101 clean; legal 92 = expected).
- k18cal START PASS at 03:58:47Z (0400z host); reset-recovery bracket
  rr1/rr2+thirdRR PASS at ~05:41Z (0545z takeover host, both pins
  node-exact).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
