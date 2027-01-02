# n11-12243 412723+398966+411366 cross-lane xcheck (0915z lane, 2027-01-02)

Twelfth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 412723 (done 2026-12-30T11:24:25Z), 398966
(done 2026-12-31T02:36:49Z) and 411366 (done 2026-12-31T09:59:27Z).

Key selection note (skip-ahead): the 0845z lane's batch 10 kit
(n11-12243-414108-413812-367896-xcheck-0845z-20270102) named
361029+410159+347118 as the next-lightest trio. This batch
deliberately skips ahead past that trio (0545z-lane skip-ahead
precedent) because the 0845z lane was presumed still in session and
likely to take its own designated trio next; these three are
ranking-note ranks 7-9 (research/log/2027-01-02-0850z-n11-12243-xcheck-remaining-ranking.md).
At batch start (09:39Z) no commit on main had touched any of the
three keys. The presumption materialized: the 0845z lane published
its batch 11 on the designated trio (df404df3, 10:00:47Z, coverage
33/63) while this batch was computing; zero key overlap, so both
batches stand. This kit is batch 12.

Race disclosure: this lane also ran a fresh-cold remeasure of the
batch 10 trio (414108+413812+367896, 09:20:26Z-09:35:40Z) before
noticing the 0845z lane's batch 10 publication (f9fe1932, 09:16:31Z).
That duplicate run concorded node-exact with both the published
battery rows and the 0845z kit (gate 4/4 7183193/7450221/7462686,
third pair-identical, verify G1-G5 ALL PASS, tamper 5/5 fail-closed)
and is NOT published as a kit to avoid duplication; it is recorded
here as a post-publication concordance witness only.

All three keys standard @15M archetype: gate 4/4 resolve at 15M,
third at 15M, no escalation, LOSS(2).

- 412723: key_lo 1152921504606857216; key_hi 34359738369; legal 113;
  quads 95,670.
- 398966: key_lo 1152921504875284480; key_hi 34359738369; legal 110;
  quads 95,670.
- 411366: key_lo 1152921573326325760; key_hi 34359738369; legal 114;
  quads 95,670.

Precedent: batches 1-10 (n11-12243-376975-387417-xcheck-0500z-20270102
through n11-12243-414108-413812-367896-xcheck-0845z-20270102); same
kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 412723: legal 113==; gate g1-g4 @15M 4/4 node-exact 8073489
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9661132 ttHits=4806733 ttOverwrites=5466832
  clean == published A/B.
- 398966: legal 110==; gate g1-g4 @15M 4/4 node-exact 8124846
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9742468 ttHits=4868915 ttOverwrites=5548167
  clean == published A/B.
- 411366: legal 114==; gate g1-g4 @15M 4/4 node-exact 8147404
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9480256 ttHits=4828610 ttOverwrites=5285956
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b12.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 398966: exit 1,
G2+G5 FAIL; T2 third result 412723 2->4: exit 1, G3+G5 FAIL; T3
legal derived 411366: exit 1, G1 FAIL; T4 published pp1 nodes
398966: exit 1, G5 FAIL; T5 third result 412723 2->1 WIN: exit 1,
G3+G4+G5 FAIL - G4 WIN detection exercised); restore cmp-verified
byte-identical; clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against
the GitHub API listing values; input CSV gate-412723.csv blob
364e19afa44b4240f6f3dedf42f764f7e0fd4f70 is byte-identical to the
battery kit CSV with the same name; gate-398966.csv and
gate-411366.csv constructed from the published gate rows - no kit
CSVs exist for them, batch-8 precedent).

12243 xcheck coverage after this kit: 36/63 (33 after the 0845z
lane's batch 11 plus these three); the remaining 27 un-xchecked keys
keep the ranking note's order. 406808 (rank 36)
remains flagged as a 30M-battery archetype key needing a nonstandard
kit.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were
compared. The xcheck processes were run fresh-cold from the pinned
engines (3 keys x (1 legal probe + 4 gate passes + 2 third runs) =
21 processes, 09:39:26Z-10:01:27Z wall on a 2-core sandbox, 3 keys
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
- `scripts/xcheck_verify_12243_3keys_b12.py` - G1..G5 fail-closed
  verifier
- `input/gate-{412723,398966,411366}.csv` - exact-replay inputs
  (11-field format; 412723 byte-identical to the battery kit CSV,
  398966/411366 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
