# n11-16982 battery (0840z, 2026-12-21) - class 16982@59 cost-child battery

Class 16982 (viable_rank 81 under ifadopted_r6, u59 band, groups_served 3;
per-class-summary row `81,16982,59,59` of the published u59 band scan in
n11-next-bracket-r6-u58-worklist-0040z-20261220/output/band-scan-u59).
From-scratch start; claim pushed before measurement
(research/claims/2026-12-21-0840z-16982-battery-claim.md, e1fdd0cb).

## Keys

- input/keys-16982.txt: the 59 class-16982-serving rows of the published u59
  worklist CSV (next-bracket-children-r6-u59.csv, priorities 16..5274),
  extracted in priority order with the s5_index as key id.
- Machine-checked at staging (from the published CSV, not by hand): 59 keys,
  0 duplicate key ids, 0 duplicate keys, 0 1500z winchild keys. Mean legal
  99.441 (min 87, max 107).
- Dual-service keys (1), disclosed: 561738 (serves 16982 + 29046). Partner
  class 29046's battery is COMPLETE (0130z 2026-12-19 kit
  n11-29046-battery-0130z-20261219: WIN child 668293, excluded_now
  projection; 561738 measured there LOSS(2) two-impl identical @15M, gate
  nodes 2,830,165 / third nodes 3,224,249). 29046 is not in flight on
  2026-12-21, so measuring 561738 here disturbs nothing; its re-measurement
  doubles as a cross-battery node-exact determinism check against the
  published 29046 verdict row.

## Protocol (unchanged n11 lane convention)

- k18cal brackets before and after the battery (inline in
  scripts/measure_16982.sh, resume-safe via k18cal-start.done /
  k18cal-end.done). Pins: gate `88,0,15000000,2,2794769` (2 passes
  node-exact), third `third,k18cal,5,88,88,2,3206199,1825665`
  ttOverwrites=66792.
- Per key: legal probe (third cap=1, fail-closed against the keys-file
  expected legal), gate 4 fresh-cold passes @15M (node-exact on replay
  fields), 4/4 INDET -> 30M battery (b1..b4), third A/B pair at the
  resolving cap, third INDET at cap -> A30/B30 escalation @30M,
  STOP_AT_WIN=1 (stop-at-first-WIN as claimed).
- Driver: 9906-lineage sequential driver (single-core on this 2-core host;
  no parallel gate passes). Resume-safe per-key raw + done markers; driver
  invoked in detached slices (setsid nohup) with a wall budget and polled.
- Engines: jsreplay.js (sha256 845856175d3c793a7eb4306f5902ecda3f1c046a8a5
  3e8f34ed375e51febc3df) and third_impl.js (sha256 08ea958ff59c3234ec5ac55
  c5c40689bd0999a34e101a88ea0546800cc4a1998), staged byte-exact from the
  published 9906 kit (0410z/0750z closed lineage), sha-verified at staging
  and fail-closed in the driver.
- Publication policy (env-reset lesson): publish per-key raws at every key
  completion / small batch, not only at closure.

## Status

- **IN PROGRESS (0840z start).** k18cal START bracket PASS at staging
  (08:38Z, this host) and re-run PASS by the driver at slice start (08:42Z;
  raw files carry both runs, all pins node-exact): gate
  `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- ck1 (08:47Z): 1/59 measured. 561738 (the dual-service key, first in
  priority order) LOSS(2) two-impl @15M: gate 4/4 fresh-cold node-exact,
  gate nodes 2,830,165 on all 4 passes, third A/B
  pair-identical 3,224,249 (ttOverwrites=76198), legal 88 match.
  Cross-battery node-exact determinism check PASS: identical gate/third
  node counts to the published 29046 verdict row for the same key
  (different host/session, 2026-12-19). 0 WIN so far,
  STOP_AT_WIN not fired. Verdict CSV published at closure.
- Staging note: the first kit push (0e65d841) published this README with a
  UTF-8 encoding corruption of the title em dash (blob db959c7f; the
  base64->atob push route mangles non-ASCII bytes). Repaired by re-push with
  a pure-ASCII title and a regenerated MANIFEST; all other 9 kit files of
  the first push were fetch-back verified blob-exact and are unchanged.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
