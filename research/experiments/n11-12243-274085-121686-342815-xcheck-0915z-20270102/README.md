# n11-12243 274085+121686+342815 cross-lane xcheck (0915z lane, 2027-01-02)

Thirteenth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 274085 (done 2026-12-30T20:07:36Z), 121686
(done 2026-12-30T19:55:01Z) and 342815 (done 2026-12-30T21:13:59Z).

Key selection note (skip-ahead): ranking-note ranks 13-15
(research/log/2027-01-02-0850z-n11-12243-xcheck-remaining-ranking.md),
deliberately skipping past ranks 10-12 (333227+403328+413366) which
the still-in-session 0845z lane was presumed to take next (it had
published batches 10 and 11 in ranking order; 0545z-lane skip-ahead
precedent). At batch start (10:07Z) no commit on main had touched any
of the three keys. Ranks 10-12 remain un-xchecked for the next batch.

Env-reset note: a sandbox reset (~10:07-10:12Z) destroyed the first
b13 workspace after ~5 minutes of gate compute. The kit was rebuilt
from main only (engines, driver and verifier template recovered from
the published batch 12 kit
n11-12243-412723-398966-411366-xcheck-0915z-20270102 with sha256 pins
re-verified; published rows re-fetched from the battery kit with
blob-SHA re-verification) and every measurement process was rerun
fresh-cold from zero. No pre-reset row was reused. This is the second
demonstration (after the 1036z 2026-12-30 full-kit rebuild) that a
published xcheck kit suffices to recover the entire toolchain.

All three keys standard @15M archetype: gate 4/4 resolve at 15M,
third at 15M, no escalation, LOSS(2).

- 274085: key_lo 5764607523034236928; key_hi 34359738369; legal 108;
  quads 95,670.
- 121686: key_lo 1729382256910272512; key_hi 34359738369; legal 102;
  quads 95,670.
- 342815: key_lo 1152930300699871232; key_hi 34359738369; legal 114;
  quads 95,670.

Precedent: batches 1-12 (n11-12243-376975-387417-xcheck-0500z-20270102
through n11-12243-412723-398966-411366-xcheck-0915z-20270102); same
kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 274085: legal 108==; gate g1-g4 @15M 4/4 node-exact 8554228
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=10437884 ttHits=5151782 ttOverwrites=6243580
  clean == published A/B.
- 121686: legal 102==; gate g1-g4 @15M 4/4 node-exact 8641093
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=10324869 ttHits=5308163 ttOverwrites=6130565
  clean == published A/B.
- 342815: legal 114==; gate g1-g4 @15M 4/4 node-exact 8949798
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=10882031 ttHits=5329230 ttOverwrites=6687727
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b13.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 274085: exit 1,
G2+G5 FAIL; T2 third result 121686 2->4: exit 1, G3+G5 FAIL; T3
legal derived 342815: exit 1, G1 FAIL; T4 published pp1 nodes
274085: exit 1, G5 FAIL; T5 third result 121686 2->1 WIN: exit 1,
G3+G4+G5 FAIL - G4 WIN detection exercised); restore cmp-verified
byte-identical; clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against
the GitHub API listing values; input CSVs gate-274085.csv blob
c965bed084bfa776c05ba7b7de90454d06b12b77 and gate-342815.csv blob
c6034e5abb34a9792fd47d5e4898949c81954b12 are byte-identical to the
battery kit CSVs with the same names; gate-121686.csv constructed
from the published gate rows - no kit CSV exists for it, batch-8
precedent).

12243 xcheck coverage after this kit: 39/63 (36 after batch 12 plus
these three); the remaining 24 un-xchecked keys keep the ranking
note's order, starting with ranks 10-12 (333227+403328+413366).
406808 (rank 36) remains flagged as a 30M-battery archetype key
needing a nonstandard kit.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were
compared. The xcheck processes were run fresh-cold from the pinned
engines (3 keys x (1 legal probe + 4 gate passes + 2 third runs) =
21 processes, 10:14:20Z-10:37:08Z wall on a 2-core sandbox, 3 keys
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
- `scripts/xcheck_verify_12243_3keys_b13.py` - G1..G5 fail-closed
  verifier
- `input/gate-{274085,121686,342815}.csv` - exact-replay inputs
  (11-field format; 274085/342815 byte-identical to the battery kit
  CSVs, 121686 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
