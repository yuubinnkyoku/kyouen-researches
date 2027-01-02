# n11-12243 414394+414374+409461 cross-lane xcheck (0545z lane, 2027-01-02)

Fourth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 414394 (done 2026-12-30T19:33:54Z), 414374
(done 2026-12-30T01:54:17Z) and 409461 (done 2026-12-30T01:05:11Z) -
the next three lightest un-xchecked keys by gate nodes. All standard
@15M archetype: gate 4/4 resolve at 15M, third at 15M, no escalation,
LOSS(2).

- 414394: key_lo 1188950301625812992; key_hi 34359738369; legal 96;
  quads 95,670.
- 414374: key_lo 1152921504611043328; key_hi 34359738369; legal 105;
  quads 95,670.
- 409461: key_lo 1152921504606849032; key_hi 34359738369; legal 110;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102 and
n11-12243-328199-382480-414284-xcheck-0530z-20270102 (the first three
cross-lane batches); same kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 414394: legal 96==; gate g1-g4 @15M 4/4 node-exact 6525738
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7839720 ttHits=4096894 ttOverwrites=3645943
  clean == published A/B.
- 414374: legal 105==; gate g1-g4 @15M 4/4 node-exact 6607699
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8027961 ttHits=4099239 ttOverwrites=3833828
  clean == published A/B.
- 409461: legal 110==; gate g1-g4 @15M 4/4 node-exact 6608928
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7859532 ttHits=4074656 ttOverwrites=3665526
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b4.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 414394: exit 1,
G2+G5 FAIL; T2 third result 409461: exit 1, G3+G4+G5 FAIL;
T3 legal derived 414374: exit 1, G1 FAIL; T4 published pp1 nodes
414374: exit 1, G5 FAIL); restore sha256-checked byte-identical
(the only manifest mismatch after restore was output/tamper.log
itself, which grows while the tamper session is being logged - a
self-reference artifact, all 27 data files byte-identical); clean
rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against the
GitHub API listing values, 12/12):
414394 done 057587cf462b576a53753b5459018eb71a0ad60f gate
b158d9b4086784d93305231f2ecb43bd29416808 legal
2d7b98a246b7b2b95ab999ae82a1de8e3d5c845d third
451ffe818f0c5242f608a6cef263bcbc2f52543c; 414374 done
768d9e04a8e1d22372f1cf8da73f930f5d3c7e90 gate
0e48cba409f499109eeb55a8567eb56c9dc93134 legal
ef15c0df00de45cfbcbd302d67bd3c81c8aa8d94 third
15247939fd0bd544ab0065745852362531662191; 409461 done
340be2aa0c34cca4b99f52081e18396cfe783327 gate
f14261a5f385ac2fa87d0c181a3208a516ea9ace legal
a32d16fd26f6c178523c71100e106071d67f112d third
87ca06a232dfa67953e5c20273cab5da011994da.

12243 xcheck coverage after this kit: 12/63 (54559 same-lane;
376975, 387417, 414334, 329680, 414387, 328199, 382480, 414284,
414394, 414374, 409461 cross-lane). Next three lightest un-xchecked
by gate nodes: 411887 (6804912), 357110 (6836449), 353052 (6847857).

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
events); the skip-grep resume design completed every process with
zero data loss and no partial-line artifacts (each interrupted
pipeline appends only after the node process exits).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b4.py` - G1..G5 fail-closed
  verifier
- `input/gate-{414394,414374,409461}.csv` - exact-replay inputs
  (11-field format; 409461 byte-identical to the battery kit input,
  414394/414374 constructed from the published gate rows
  key,res,5,key_lo,key_hi,legal,0,0,0,0,0)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
