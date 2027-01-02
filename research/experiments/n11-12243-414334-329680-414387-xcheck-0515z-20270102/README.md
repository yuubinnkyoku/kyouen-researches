# n11-12243 414334+329680+414387 cross-lane xcheck (0515z lane, 2027-01-02)

Second cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 414334 (done 2026-12-30T20:07:48Z), 329680
(done 2026-12-29T19:42:33Z) and 414387 (done 2026-12-30T21:17:19Z) -
the next three lightest un-xchecked keys by gate nodes after 54559,
376975 and 387417. All standard @15M archetype: gate 4/4 resolve at
15M, third at 15M, no escalation, LOSS(2).

- 414334: key_lo 1152921504606849025; key_hi 34359738369; legal 101;
  quads 95,670.
- 329680: key_lo 1224979098644776960; key_hi 34359738369; legal 104;
  quads 95,670.
- 414387: key_lo 1152939096792893440; key_hi 34359738369; legal 104;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102 (first
cross-lane batch, this lane) and n11-12243-54559-xcheck-0030z-20270102
(same-lane repro); same kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 414334: legal 101==; gate g1-g4 @15M 4/4 node-exact 5565213
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=6593725 ttHits=3413129 ttOverwrites=2404562
  clean == published A/B.
- 329680: legal 104==; gate g1-g4 @15M 4/4 node-exact 6004012
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7187202 ttHits=3688071 ttOverwrites=2994273
  clean == published A/B.
- 414387: legal 104==; gate g1-g4 @15M 4/4 node-exact 6022333
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7138327 ttHits=3620782 ttOverwrites=2945783
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 414334 - first
attempt was a no-op pattern, correctly exit 0, retried matching:
exit 1, 5 FAIL; T2 third result 329680: exit 1, 3 FAIL; T3 legal
derived 414387: exit 1, 1 FAIL; T4 published pp1 nodes 329680: exit
1, 1 FAIL); restore 4/4 byte-identical (sha256-checked); clean rerun
ALL PASS exit 0. See output/tamper.log for the no-op disclosure.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and cross-checked
against the GitHub API values for 414334 done/gate/third and 414387
legal/third):
414334 done 1096cd2701234cc205f9d0727bcc26a42759e890 gate
36fa1ed0ad82af384c624b7c7f5d0e9095fe3035 legal
1a5beace4b7a2040cea2d7b2b0ab7101548b3a66 third
f450daa02d43ba7a5b3bff44e844e813f4100e67; 329680 done
84d84204eee8ace321b776e89343b6fe7a95bda4 gate
2f2d8a7d29f05c91d0e684bf5685766bc61367be legal
7dfe99886f05190303da41636c10a6e828e28962 third
acfab794ece41c15cce1d895fe95211e682fef2a; 414387 done
38d94f66371fdf0afaefc885a462885e58b08260 gate
673746a7c5d333dc0c0ca973b586ea0448165b8b legal
4b61851f7c5d9dfb5f4f56a9135781b3df6e9dbb third
2c0193a6074ad1ac99edcaa8c96d590ea671ed15.

12243 xcheck coverage after this kit: 6/63 (54559 same-lane; 376975,
387417, 414334, 329680, 414387 cross-lane).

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
zero data loss.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys.py` - G1..G5 fail-closed verifier
- `input/gate-{414334,329680,414387}.csv` - exact-replay inputs
  (11-field format)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
