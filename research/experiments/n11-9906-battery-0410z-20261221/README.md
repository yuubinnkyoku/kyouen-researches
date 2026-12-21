# n11-9906 battery (0410z, 2026-12-21) — class 9906@59 cost-child battery

Class 9906 (viable_rank 77 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `77,9906,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0410z-9906-battery-claim.md, 0e8fb4dc).
Resumed to completion by the 0750z takeover
(research/claims/2026-12-21-0750z-9906-resume-claim.md, 31758e33).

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

- **COMPLETE 59/59 (0750z takeover closure, 2026-12-21).** All 59 keys
  LOSS(2) two-impl @15M: gate 4/4 fresh-cold node-exact per key, third A/B
  pair-identical (all fields except tag/wallS), 0 legal mismatch, 0 INDET
  escalation, 0 A30/B30 rows, 0 30M battery rows, 0 WIN,
  STOP_AT_WIN never fired. Gate nodes: min 1,995,785 (343763) / med
  3,599,197 / max 7,808,799 (343771) / sum 224,510,709; third A nodes sum
  260,737,033. Verdict CSV: output/costchild-verdict-9906.csv (59 rows,
  0 gate==third mismatch, 0 pair mismatch; builder deterministic, md5
  100d76f7f2b18510ea71e28db770854b on both runs).
- Session history: 0410z from-scratch start (ck1..ck6, 46/59 banked,
  env-reset ~05:04-05:07Z recovered per its addendum), then ~2h05m stall;
  0750z takeover (claim 31758e33) with audit-first re-parse.
- **Published-raw gap found and repaired by the 0750z takeover**: the
  published merged raw-gate-passes.txt was truncated mid-pp2 of key 343767
  (only its pp1 replay row was present; done marker, legal file and third
  A/B pair were already published). Repair: 343767 gate pp2/pp3/pp4
  re-measured fresh-cold @15M, node-exact 3,540,179 on all 4 passes
  (matching the published pp1 row), all result=2; published at ck7
  (036f5167). No determinism incident. Raw-side invariant lesson
  (done implies >= 4 gate rows + 2 third rows at the resolving cap)
  applied and now passing for all 59 keys.
- k18cal brackets: START PASS at 04:09Z (0410z host); reset-recovery
  bracket rc1/rc2+thirdRC PASS after the 0410z env reset (0410z host);
  reset-recovery bracket rr1/rr2+thirdRR PASS on the 0750z takeover host
  (all pins node-exact: gate 2794769 x2, third 3206199/1825665
  ttOverwrites=66792); END bracket run by the driver at battery completion
  08:22:10Z (final pp1/pp2 pair + final third row in raw-k18cal-gate.txt /
  raw-k18cal-third.txt, pins node-exact).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
