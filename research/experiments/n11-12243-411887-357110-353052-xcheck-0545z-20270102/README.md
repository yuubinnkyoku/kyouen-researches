# n11-12243 411887+357110+353052 cross-lane xcheck (0545z lane, 2027-01-02)

Seventh cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 411887 (done 2026-12-30T00:59:55Z), 357110
(done 2026-12-30T14:53:47Z) and 353052 (done 2026-12-30T14:39:54Z).
Fourth batch of the same 0545z lane session (after batch 4
n11-12243-414394-414374-409461-xcheck-0545z-20270102, skip-ahead
batch 6 n11-12243-397469-391755-405745-xcheck-0545z-20270102 and
skip-ahead batch 7 n11-12243-413974-230064-34102-xcheck-0545z-20270102).

Key selection note: this is the RESERVED BATCH 5. Batches 6 and 7
deliberately skipped ahead past 411887 (6804912), 357110 (6836449),
353052 (6847857) on the presumption that the successor lane (0600z
nominal) was in flight on them. At this batch's start the latest
main was re-fetched and no other lane had published an xcheck of
these keys, so this lane took its own reserved batch 5. After this
kit the lightest un-xchecked keys are 413619 (7110373), 349939
(7110618), 395741 (7200668).

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 411887: key_lo 1153062242095204352; key_hi 34359738369; legal 115;
  quads 95,670.
- 357110: key_lo 1152921504607897600; key_hi 34359738369; legal 110;
  quads 95,670.
- 353052: key_lo 1152921504606914560; key_hi 34359738369; legal 111;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102,
n11-12243-397469-391755-405745-xcheck-0545z-20270102 and
n11-12243-413974-230064-34102-xcheck-0545z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 411887: legal 115==; gate g1-g4 @15M 4/4 node-exact 6804912
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8159337 ttHits=4131326 ttOverwrites=3965188
  clean == published A/B.
- 357110: legal 110==; gate g1-g4 @15M 4/4 node-exact 6836449
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8289632 ttHits=4167677 ttOverwrites=4095397
  clean == published A/B.
- 353052: legal 111==; gate g1-g4 @15M 4/4 node-exact 6847857
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8128881 ttHits=4186087 ttOverwrites=3934783
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b5.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 411887: exit 1,
G2+G5 FAIL; T2 third result 357110: exit 1, G3+G4+G5 FAIL;
T3 legal derived 353052: exit 1, G1 FAIL; T4 published pp1 nodes
353052: exit 1, G5 FAIL); restore sha256-checked byte-identical
(4/4 data files OK); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against the
GitHub API listing values, 12/12):
411887 done c2e0461ad48472029e686ea7d292e17e824f20aa gate
3fee83f3336d38d4a6f3a1870a8b682b328f9523 legal
dff6ed8e3633839e7f9debcde535e5396038b631 third
e0552ce08e37cce0f717d1663024175dd3c33244; 357110 done
9e5508ed166c776146f352b1bd2e9564d2df8531 gate
e4553132e452b8ce29d852accd1e1f1f2912d3dc legal
8cfd11f042eb43b9d15f4e903cd0f8693e21df99 third
f5acd48a5b01a61aac747a25b23320a4d05d9b94; 353052 done
2bcd2fc9d3dccc2a76fcccc9dba5fcee8d1592b3 gate
2b69276b04a60544d786a24acd8c13cc7776c91c legal
f58dcfb4a1e5060eef72723ea4cd500d60bdd610 third
a65abf64d471923d441533b1099ed658342b5819.

12243 xcheck coverage after this kit: 21/63 (54559 same-lane;
376975, 387417, 414334, 329680, 414387, 328199, 382480, 414284,
414394, 414374, 409461, 397469, 391755, 405745, 413974, 230064,
34102, 411887, 357110, 353052 cross-lane). Lightest un-xchecked
next: 413619 (7110373), 349939 (7110618), 395741 (7200668).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

Engines and the driver/verifier templates were recovered from the
published batch 7 kit on main after a sandbox environment reset
removed the earlier local batch workspaces; sha256 pins re-verified
after recovery.

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were compared.
The xcheck processes were run fresh-cold from the pinned engines
(3 keys x (1 legal probe + 4 gate passes + 2 third runs) = 21
processes). Drive facts disclosed in output/run-xcheck.log: the drive
spanned 4 bash invocations (sandbox tool wall caps, not engine
events); the skip-grep resume design completed every process with
zero data loss and no partial-line artifacts (gate files exactly 16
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
- `scripts/xcheck_verify_12243_3keys_b5.py` - G1..G5 fail-closed
  verifier
- `input/gate-{411887,357110,353052}.csv` - exact-replay inputs
  (11-field format; gate-411887.csv is byte-identical to the battery
  kit input CSV with the same name, blob SHA 4ac5fe07 verified;
  357110/353052 constructed from the published gate rows
  key,res,5,key_lo,key_hi,legal,0,0,0,0,0 - no kit CSVs exist for
  them)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
