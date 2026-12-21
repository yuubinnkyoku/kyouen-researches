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

- **HALTED 14/59 STOP_AT_WIN (09:49:07Z). WIN child 556789 two-impl
  confirmed -> class 16982 WIN-excluded candidate (excluded_now
  projection under ifadopted_r6, adoption-pending; adjudication is the
  chain owner's only).**
  556789 (`1152921504606847040:772`, legal 88): gate 4/4 fresh-cold
  node-exact WIN(1) @15M, nodes 5,021,388 on all 4 passes; third A/B
  pair-identical WIN(1) 5,820,199 (ttOverwrites=1,663,939, clean);
  STOP_FIRST_WIN fired at 09:49:07Z, driver exited per the claim.
  The other 13 measured keys are all LOSS(2) two-impl @15M
  (verdict CSV: 14 rows, 0 gate==third mismatch, 0 pair mismatch;
  builder deterministic, md5 8c16b5921d2dff8060d7f37433b4849f on both
  runs). 0 legal mismatch. 2 third-INDET-at-cap escalations
  (507364, 531094), both A30/B30 @30M LOSS(2) node-identical clean.
  45 keys remain unmeasured (battery halted at the first WIN child per
  the stop-at-first-WIN claim protocol; the class-level projection
  needs only the WIN child under excluded_now).
- k18cal brackets: START PASS at staging (08:38Z) + driver re-run PASS
  (08:42Z) + reset-recovery PASS (08:56Z, post-env-reset) + END PASS
  (09:50Z, run manually at the stop marker per the 2315z/2330z known-gap
  lesson; er1/er2 + thirdEND rows in the k18cal raws). All pins
  node-exact on every bracket: gate `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- **IN PROGRESS notes (historical, see ck1-ck3 above):** k18cal START
  bracket PASS at staging (08:38Z, this host) and re-run PASS by the
  driver at slice start (08:42Z; raw files carry both runs, all pins
  node-exact): gate `88,0,15000000,2,2794769`, third
  `third,k18cal,5,88,88,2,3206199,1825665` ttOverwrites=66792.
- ck1 (08:47Z): 1/59 measured. 561738 (the dual-service key, first in
  priority order) LOSS(2) two-impl @15M: gate 4/4 fresh-cold node-exact,
  gate nodes 2,830,165 on all 4 passes, third A/B
  pair-identical 3,224,249 (ttOverwrites=76198), legal 88 match.
  Cross-battery node-exact determinism check PASS: identical gate/third
  node counts to the published 29046 verdict row for the same key
  (different host/session, 2026-12-19). 0 WIN so far,
  STOP_AT_WIN not fired. Verdict CSV published at closure.
- **env reset ~08:49Z (disclosed)**: the sandbox environment reset
  mid-battery (remote execution failure) and wiped the local working
  directory. Zero published measurement lost (ck1 was already pushed and
  fetch-back verified). Lost locally: the in-flight 507364 measurement
  beyond its already-published pp1/pp2 gate rows (its legal probe and
  k18cal-start.done were unpublished), plus the kit scratch. Recovery:
  kit re-staged from the published blobs (13/13 files sha-verified
  against the published MANIFEST, engines sha-pin verified), driver
  resumed at 08:56Z. Post-reset cross-reset determinism checks PASS:
  507364 pp3/pp4 fresh-cold node-exact 14,607,460 = its pre-reset
  published pp1/pp2 rows (4/4 node-exact), and the regenerated
  legal-507364.txt sha256 equals the pre-reset MANIFEST entry
  (f17f291e...). Reset-recovery k18cal bracket (rr1/rr2 + thirdRR,
  08:56Z host) PASS, pins node-exact.
- ck1 MANIFEST gap (disclosed, repaired at ck2): the ck1-published
  MANIFEST listed three then-unpublished local files
  (input/gate-507364.csv, output/raw/k18cal-start.done,
  output/raw/legal-507364.txt). All three are regenerated deterministically
  by the resume (gate csv by the driver, legal probe byte-identical
  pre/post reset) and are published at ck2 with a regenerated MANIFEST.
- ck2 (09:10Z): 3/59 measured, all LOSS(2) two-impl, 0 WIN,
  STOP_AT_WIN not fired. 507364: gate 4/4 node-exact 14,607,460 @15M
  (cross-reset), third A/B @15M INDET runlimit:cap pair-identical
  7,531,384 -> A30/B30 @30M both LOSS(2) node-identical 17,156,000 clean
  (first third-INDET-at-cap escalation of this battery, mechanized per
  the 0015z protocol note). 533703: gate 4/4 node-exact 9,736,102,
  third A/B pair-identical 11,303,068 clean. 0 legal mismatch.
- ck3 (09:33Z): 9/59 measured, all LOSS(2) two-impl, 0 WIN, 0 legal
  mismatch, STOP_AT_WIN not fired. Keys 4-9: 548363 (gate 4/4 node-exact
  4,200,948, third pair-identical 4,906,357), 556225 (5,749,297 /
  6,749,243), 503376 (8,078,573 / 9,519,803), 531094 (gate 4/4
  node-exact 13,420,466; third A/B @15M INDET runlimit:cap
  pair-identical 15,000,001 -> A30/B30 @30M both LOSS(2) node-identical
  15,743,197 clean; second third-INDET-at-cap escalation), 547045
  (3,656,342 / 4,241,724), 499198 (10,823,864 / 13,047,982). Gate nodes
  so far (9 keys): min 2,830,165 (561738) / max 14,607,460 (507364).
- Staging note: the first kit push (0e65d841) published this README with a
  UTF-8 encoding corruption of the title em dash (blob db959c7f; the
  base64->atob push route mangles non-ASCII bytes). Repaired by re-push with
  a pure-ASCII title and a regenerated MANIFEST; all other 9 kit files of
  the first push were fetch-back verified blob-exact and are unchanged.
- Verdicts are NOT consumed. Every row is adoption-pending scratch;
  WIN/LOSS adjudication is the chain owner's only. 11x11 empty board:
  UNKNOWN (unchanged).
