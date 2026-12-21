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

- **COMPLETE 59/59 (0920z takeover resume; 0 WIN; STOP_AT_WIN never fired)
  -- free-closure candidate projection under ifadopted_r6 (adjudication is
  the chain owner's only).**
- 0615z session: 39/59 banked (ck1-ck6, all LOSS(2) two-impl), stalled at
  ck6 07:33:09Z in the ~07:36Z env death wave disclosed by the parallel
  12213 session. 0920z takeover (claim b692c573): audit-first re-parse of
  all published raws clean (raw-side invariant check: done implies >=4
  gate rows + >=2 third rows; exactly one in-flight partial found and
  disclosed -- 378059 pp1-only), k18cal reset-recovery bracket
  rr1/rr2+thirdRR PASS on the takeover host, then 20 keys measured in
  slice3 (budget stop 2796s at 55/59) + slice4.
- Env reset ~10:23Z during slice4 (disclosed): driver killed ~5 min into
  the slice, in-flight 378064 lost only its legal probe (no gate rows);
  nothing published lost (ck3 d66f7954 covered through 378057). Kit
  re-staged in place (files persisted), engines sha-verified, k18cal
  reset-recovery bracket rc3/rc4+thirdRC2 PASS on the new host, driver
  relaunched, remaining 4 keys measured clean.
- Final audit (ALL PASS 59/59): gate 4/4 fresh-cold node-exact per key at
  the resolving cap, all result=2; 378056 is the only escalation (gate
  4/4 INDET runlimit @15M -> 30M battery b1..b4 node-exact 20,632,813
  result=2, third A/B @30M pair-identical 24,558,640 clean); third A/B
  pair-identical for all 59 keys (0 mismatch on non-wallS fields); legal
  probes 59/59 match expected; 0 WIN, 0 INDET unresolved, 0 legal
  mismatch. Gate pp1 @15M nodes: min 1,601,389 / med 4,140,149 / max
  15,000,000 (378056 runlimit) / sum 278,221,913. Third A nodes: min
  1,813,368 / med 4,795,279 / max 24,558,640 / sum 329,177,066.
- 378059 in-flight partial (disclosed): the published pp1 row (from the
  0615z host) was reused via the skip-grep resume path; fresh pp2-pp4 on
  the takeover host are node-identical (3,380,247) -- cross-host
  determinism PASS.
- Node-count collisions (first-child convergence candidates, observation
  only, cf. the 1240z mechanism kit): 348751 == 378072 (gate 2,319,264 /
  third 2,630,131) and 167027 == 378062 (gate 1,601,389 / third
  1,813,368).
- k18cal bracket chain (all pins node-exact): START pp1/pp2+third (0615z
  staging) -> rc1/rc2+thirdRC (0640z reset recovery, 0615z session) ->
  rr1/rr2+thirdRR (0920z takeover host) -> rc3/rc4+thirdRC2 (1023z reset
  recovery, 0920z session) -> END pp1/pp2+third (driver-automatic at
  59/59). Pins: gate `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- Verdict CSV: output/costchild-verdict-10738.csv, 59 rows, 0
  gate==third verdict mismatch, 0 pair mismatch (builder deterministic,
  md5 566d943947e25b2c2b5fefc0404216ed on both runs).
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
