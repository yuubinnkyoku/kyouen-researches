# n11-9906 battery (0410z, 2026-12-21) — class 9906@59 cost-child battery

Class 9906 (viable_rank 77 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `77,9906,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0410z-9906-battery-claim.md, 0e8fb4dc).

## Keys

- input/keys-9906.txt: the 59 class-9906-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 575..5295),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  101.661 (min 86, max 109).
- Dual-service keys (0): all 59 rows have serves_count=1 and
  serves_classes=9906 (machine-checked), so no key of this battery serves
  the in-flight 4270/4364/34922/6490 batteries or any other class.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (inline in
  scripts/measure_9906.sh, resume-safe via k18cal-start.done /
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
  published 6490 kit (0400z, 66808aa7; same closed 9478 lineage),
  sha-verified at staging and fail-closed in the driver.
- Publication policy (env-reset lesson): publish per-key raws at every key
  completion / small batch, not only at closure.

## Status

- **IN PROGRESS (46/59 banked at ck6, 05:46Z; env-reset recovered).**
  All 38 keys LOSS(2) two-impl @15M: gate 4/4 fresh-cold node-exact,
  third A/B pair-identical, 0 legal mismatch, 0 INDET escalation,
  0 WIN. env-reset ~05:04-05:07Z lost 3 unpublished done keys
  (343764/343784/343770) + the 343775 in-flight partial; kit
  re-staged from the ck4 blobs, k18cal resume bracket rc1/rc2+thirdRC
  pins node-exact (raw-k18cal-resume.txt), and the 3 lost keys were
  deterministically re-measured LOSS(2) matching the session records
  (cross-reset determinism; claim addendum b19655f8). In-flight partials
  beyond the published snapshot are disclosed per lane convention
  (append-only raws; the next checkpoint is a superset).
- k18cal START PASS at 04:09Z (both pins node-exact on this host: gate
  `88,0,15000000,2,2794769` 2 passes, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
