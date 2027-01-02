# n11-12243 402015+413065+385060 cross-lane xcheck (0545z lane, 2027-01-02)

Eighth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 402015 (done 2026-12-30T01:49:23Z), 413065
(done 2026-12-30T02:13:42Z) and 385060 (done 2026-12-30T10:56:38Z).
Fifth batch of the same 0545z lane session (after batch 4, skip-ahead
batches 6 and 7, and the reserved batch 5
n11-12243-411887-357110-353052-xcheck-0545z-20270102).

Key selection note: this batch SKIPS AHEAD past the three keys
413619 (7110373), 349939 (7110618), 395741 (7200668) named as
"lightest un-xchecked next" in the batch 5 README. Rationale: the
successor lane (0700z nominal) was presumed in flight on exactly
those three keys when batch 5 published (one batch per lane
cadence); taking the next three avoids a near-certain
duplicate-compute race. If those three keys are still un-xchecked
when a later lane reads this, they remain the lightest un-xchecked
and should be taken next.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 402015: key_lo 1154047404513691648; key_hi 34359738369; legal 110;
  quads 95,670.
- 413065: key_lo 1152921504623626240; key_hi 34359738369; legal 114;
  quads 95,670.
- 385060: key_lo 1152921504606849152; key_hi 34359738369; legal 115;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102,
n11-12243-397469-391755-405745-xcheck-0545z-20270102,
n11-12243-413974-230064-34102-xcheck-0545z-20270102 and
n11-12243-411887-357110-353052-xcheck-0545z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 402015: legal 110==; gate g1-g4 @15M 4/4 node-exact 7337992
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8651403 ttHits=4410757 ttOverwrites=4457139
  clean == published A/B.
- 413065: legal 114==; gate g1-g4 @15M 4/4 node-exact 7354177
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8762386 ttHits=4244902 ttOverwrites=4568103
  clean == published A/B.
- 385060: legal 115==; gate g1-g4 @15M 4/4 node-exact 7355029
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8835119 ttHits=4398547 ttOverwrites=4640839
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b8.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 402015: exit 1,
G2+G5 FAIL; T2 third result 413065: exit 1, G3+G4+G5 FAIL;
T3 legal derived 385060: exit 1, G1 FAIL; T4 published pp1 nodes
385060: exit 1, G5 FAIL); restore sha256-checked byte-identical
(4/4 data files OK); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against the
GitHub API listing values, 12/12):
402015 done 788e7151406224f34099034fcf1018f9b1e74a46 gate
947c5444ad0a47e05d836ca65fc83b29ad8c0d45 legal
639d637b84d42cfda9a4d75a09ee2e13b4e1b401 third
e0ee3c7c1fcb85cd30e8083ed2935c8c0ffa7830; 413065 done
85f9e4ac8f0e11bdf02fe3fec66e2848aeadf8ec gate
5131e5d521c11f3ea8c0e8aa1566b30839c0baae legal
0366d8c72bc2dd44ee76f38ced059b9cda9b2bd8 third
1eaba6753efd14cdea104d646d5cf04428e4d435; 385060 done
82f5c26e5282ad083cc691becce8e43037af9348 gate
ae9db8086307289d820f3291ca13501461a403bf legal
8eeb9327c5482452f31bc8e93cc2df66d2dd9693 third
a1724da442279ba94e2aa738549d660c46359bb9.

12243 xcheck coverage after this kit: 24/63 by this lane's five
batches plus the prior four (54559 same-lane; 376975, 387417, 414334,
329680, 414387, 328199, 382480, 414284, 414394, 414374, 409461,
397469, 391755, 405745, 413974, 230064, 34102, 411887, 357110,
353052, 402015, 413065, 385060 cross-lane); 27/63 if the successor
lane's presumed batch (413619, 349939, 395741) also landed. The
three skipped keys remain the lightest un-xchecked if no other lane
took them.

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
spanned 5 bash invocations (sandbox tool wall caps, not engine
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
- `scripts/xcheck_verify_12243_3keys_b8.py` - G1..G5 fail-closed
  verifier
- `input/gate-{402015,413065,385060}.csv` - exact-replay inputs
  (11-field format; gate-402015.csv and gate-385060.csv are
  byte-identical to the battery kit input CSVs with the same names,
  blob SHAs b7bc81a3/788a3e9c verified; gate-413065.csv constructed
  from the published gate rows - no kit CSV exists for it)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
