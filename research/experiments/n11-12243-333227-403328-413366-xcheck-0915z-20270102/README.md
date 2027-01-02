# n11-12243 333227+403328+413366 cross-lane xcheck (0915z lane, 2027-01-02)

Fourteenth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 333227 (done 2026-12-31T15:03:02Z), 403328
(done 2026-12-31T01:50:59Z) and 413366 (done 2026-12-31T05:56:48Z).

Key selection note: ranking-note ranks 10-12
(research/log/2027-01-02-0850z-n11-12243-xcheck-remaining-ranking.md),
the trio the 0845z lane's batch 10 README named next-lightest but
never took (its session ended after batch 11). This batch takes the
designated-order trio back in sequence after this lane's skip-ahead
batches 12 and 13. At batch start (10:43Z) no commit on main had
touched any of the three keys.

All three keys standard @15M archetype: gate 4/4 resolve at 15M,
third at 15M, no escalation, LOSS(2).

- 333227: key_lo 1152921504608946176; key_hi 34359738369; legal 109;
  quads 95,670.
- 403328: key_lo 1152921504606849056; key_hi 34359738369; legal 113;
  quads 95,670.
- 413366: key_lo 1152921538966587392; key_hi 34359738369; legal 115;
  quads 95,670.

Precedent: batches 1-13 (n11-12243-376975-387417-xcheck-0500z-20270102
through n11-12243-274085-121686-342815-xcheck-0915z-20270102); same
kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 333227: legal 109==; gate g1-g4 @15M 4/4 node-exact 8256635
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9949114 ttHits=4874847 ttOverwrites=5754813
  clean == published A/B.
- 403328: legal 113==; gate g1-g4 @15M 4/4 node-exact 8432144
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=10390062 ttHits=5041769 ttOverwrites=6195759
  clean == published A/B.
- 413366: legal 115==; gate g1-g4 @15M 4/4 node-exact 8459488
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=10021281 ttHits=5094168 ttOverwrites=5826977
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b14.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 333227: exit 1,
G2+G5 FAIL; T2 third result 403328 2->4: exit 1, G3+G5 FAIL; T3
legal derived 413366: exit 1, G1 FAIL; T4 published pp1 nodes
333227: exit 1, G5 FAIL; T5 third result 403328 2->1 WIN: exit 1,
G3+G4+G5 FAIL - G4 WIN detection exercised); restore cmp-verified
byte-identical; clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against
the GitHub API listing values; input CSV gate-403328.csv blob
83789d2520bc958542340daf48a1ebf047447bad is byte-identical to the
battery kit CSV with the same name; gate-333227.csv and
gate-413366.csv constructed from the published gate rows - no kit
CSVs exist for them, batch-8 precedent).

12243 xcheck coverage after this kit: 42/63 (39 after batch 13 plus
these three); the remaining 21 un-xchecked keys keep the ranking
note's order, starting with 414381 (9,059,977) + 255172 (9,360,591)
+ 338143 (9,781,813). 406808 (rank 36) remains flagged as a
30M-battery archetype key needing a nonstandard kit.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were
compared. The xcheck processes were run fresh-cold from the pinned
engines (3 keys x (1 legal probe + 4 gate passes + 2 third runs) =
21 processes, 10:43:36Z-11:07:20Z wall on a 2-core sandbox, 3 keys
driven in parallel by the resume-safe skip-grep driver across 5
driver invocations under the 300s bash cap - see the resume note in
output/run-xcheck.log; every process completed with zero data loss,
gate files exactly 16 lines = 4 gates x 4 rows, third files exactly
2 rows, all newline-terminated, machine-checked).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b14.py` - G1..G5 fail-closed
  verifier
- `input/gate-{333227,403328,413366}.csv` - exact-replay inputs
  (11-field format; 403328 byte-identical to the battery kit CSV,
  333227/413366 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
