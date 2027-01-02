# n11-12243 413974+230064+34102 cross-lane xcheck (0545z lane, 2027-01-02)

Sixth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 413974 (done 2026-12-30T11:16:29Z), 230064
(done 2026-12-30T19:44:40Z) and 34102 (done 2026-12-30T02:27:27Z).
Third batch of the same 0545z lane session (after batch 4,
n11-12243-414394-414374-409461-xcheck-0545z-20270102, and skip-ahead
batch 6, n11-12243-397469-391755-405745-xcheck-0545z-20270102).

Key selection note: this batch again SKIPS AHEAD past the three keys
411887 (6804912), 357110 (6836449), 353052 (6847857) reserved for
batch 5. Rationale: the successor lane (0600z nominal) was presumed
in flight on exactly those three keys at publication time of batch 6
(the lane cadence publishes one batch per lane); taking the next
three avoids a near-certain duplicate-compute race. If those three
keys are still un-xchecked when a later lane reads this, they remain
the lightest un-xchecked and should be taken next.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 413974: key_lo 1152921504606853120; key_hi 34359738369; legal 110;
  quads 95,670.
- 230064: key_lo 1441151880758560768; key_hi 34359738369; legal 106;
  quads 95,670.
- 34102: key_lo 1152921504741066752; key_hi 34359738369; legal 111;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102 and
n11-12243-397469-391755-405745-xcheck-0545z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 413974: legal 110==; gate g1-g4 @15M 4/4 node-exact 6985070
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8320511 ttHits=4339900 ttOverwrites=4126294
  clean == published A/B.
- 230064: legal 106==; gate g1-g4 @15M 4/4 node-exact 7014309
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8321804 ttHits=4358963 ttOverwrites=4127574
  clean == published A/B.
- 34102: legal 111==; gate g1-g4 @15M 4/4 node-exact 7028073
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8445375 ttHits=4323431 ttOverwrites=4251156
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b7.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 413974: exit 1,
G2+G5 FAIL; T2 third result 34102: exit 1, G3+G4+G5 FAIL;
T3 legal derived 230064: exit 1, G1 FAIL; T4 published pp1 nodes
230064: exit 1, G5 FAIL); restore sha256-checked byte-identical
(4/4 data files OK); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against the
GitHub API listing values, 12/12):
413974 done bbc311081cfb1240280f070e4e82399fb14d39bc gate
c396ee002e83f087a857d00773e7ed3af3bb0717 legal
f8180d69815102f175d34e79a3ae7e2d7a82db3f third
bb98df20874b0d23554efdcb6ee6057f655f643b; 230064 done
ce7e3cd5f8ee337032f68524c0352647a47f5606 gate
28d842789840e7553673e03f29ddf1720c001774 legal
3304ec2b8c40b0302ce3ca5b3849cfc6815213d6 third
528dfea102130e91d1a2fea7ac6b5b13c2f4ae9c; 34102 done
4f33ca8f1dc29091a123f338c156069ea469c180 gate
4e5f4fa5892624d1014d9b5d85dcc06ee682d8f5 legal
e44d500cb464dcdef75492f79dd29d3f4744509d third
3b521e3e4ce09e083542b70b03308a33095b205f.

12243 xcheck coverage after this kit: 18/63 by this lane's three
batches alone (54559 same-lane; 376975, 387417, 414334, 329680,
414387, 328199, 382480, 414284, 414394, 414374, 409461, 397469,
391755, 405745, 413974, 230064, 34102 cross-lane); 21/63 if batch 5
(411887, 357110, 353052) also landed on a parallel lane. The three
skipped keys 411887/357110/353052 remain the lightest un-xchecked if
no other lane took them.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were compared.
The xcheck processes were run fresh-cold from the pinned engines
(3 keys x (1 legal probe + 4 gate passes + 2 third runs) = 21
processes). Drive facts disclosed in output/run-xcheck.log: the drive
spanned 3 bash invocations (sandbox tool wall caps, not engine
events; two gate processes were interrupted mid-run at the wall cap
and rerun by the skip-grep resume design); every output file is
line-complete with no partial-line artifacts (gate files exactly 16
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
- `scripts/xcheck_verify_12243_3keys_b7.py` - G1..G5 fail-closed
  verifier
- `input/gate-{413974,230064,34102}.csv` - exact-replay inputs
  (11-field format; constructed from the published gate rows
  key,res,5,key_lo,key_hi,legal,0,0,0,0,0; 413974 also has a CSV in
  the battery kit input dir in the same format)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
