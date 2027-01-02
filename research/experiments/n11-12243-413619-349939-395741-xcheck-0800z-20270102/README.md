# n11-12243 413619+349939+395741 cross-lane xcheck (0800z lane, 2027-01-02)

Ninth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 413619 (done 2026-12-30T21:24:02Z), 349939
(done 2026-12-30T19:34:34Z) and 395741 (done 2026-12-31T01:59:31Z).

Key selection note: these are exactly the three keys the batch 8
README (n11-12243-402015-413065-385060-xcheck-0545z-20270102) named
"lightest un-xchecked next" after deliberately skipping ahead past
them to avoid a then-presumed in-flight successor lane batch. No
commit on main touched any of the three between batch 8 (07:32Z)
and this batch's start (07:59Z), so the presumption did not
materialize and this batch takes the designated keys per the batch
8 README's instruction.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 413619: key_lo 1152991873351026688; key_hi 34359738369; legal 115;
  quads 95,670.
- 349939: key_lo 1152921504606849024; key_hi 34359738371; legal 108;
  quads 95,670.
- 395741: key_lo 1152921504606849088; key_hi 34359738369; legal 114;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102,
n11-12243-397469-391755-405745-xcheck-0545z-20270102,
n11-12243-413974-230064-34102-xcheck-0545z-20270102,
n11-12243-411887-357110-353052-xcheck-0545z-20270102 and
n11-12243-402015-413065-385060-xcheck-0545z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 413619: legal 115==; gate g1-g4 @15M 4/4 node-exact 7110373
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8508550 ttHits=4218242 ttOverwrites=4314326
  clean == published A/B.
- 349939: legal 108==; gate g1-g4 @15M 4/4 node-exact 7110618
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8566011 ttHits=4377494 ttOverwrites=4371751
  clean == published A/B.
- 395741: legal 114==; gate g1-g4 @15M 4/4 node-exact 7200668
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8447258 ttHits=4290527 ttOverwrites=4253018
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b9.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 349939: exit 1,
G2+G5 FAIL; T2 third result 413619 2->4: exit 1, G3+G5 FAIL; T3
legal derived 395741: exit 1, G1 FAIL; T4 published pp1 nodes
349939: exit 1, G5 FAIL; T5 third result 413619 2->1 WIN: exit 1,
G3+G4+G5 FAIL - G4 WIN detection exercised); restore sha256-checked
byte-identical (4/4 data files OK); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against
the GitHub API listing values; input CSVs gate-413619.csv blob
3893cc9f6b6ba9294f5aef6c93c61ade971a3979 and gate-395741.csv blob
78fc3ce13fa845e0a855415dc10a71d2e248789f are byte-identical to the
battery kit input CSVs with the same names; gate-349939.csv
constructed from the published gate rows - no kit CSV exists for
it, same as batch 8's gate-413065.csv).

12243 xcheck coverage after this kit: 27/63 (24 by the 0545z lane's
five batches plus the prior four, plus these three). The remaining
36 un-xchecked keys keep their published priority order for later
batches.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were
compared. The xcheck processes were run fresh-cold from the pinned
engines (3 keys x (1 legal probe + 4 gate passes + 2 third runs) =
21 processes, 07:59:46Z-08:15:02Z wall on a 2-core sandbox, 3 keys
driven in parallel by the resume-safe skip-grep driver; every
process completed with zero data loss, gate files exactly 16
lines = 4 gates x 4 rows, third files exactly 2 rows, all
newline-terminated).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b9.py` - G1..G5 fail-closed
  verifier
- `input/gate-{413619,349939,395741}.csv` - exact-replay inputs
  (11-field format; 413619/395741 byte-identical to the battery kit
  CSVs, 349939 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
