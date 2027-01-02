# n11-12243 328199+382480+414284 cross-lane xcheck (0530z lane, 2027-01-02)

Third cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 328199 (done 2026-12-30T11:14:49Z), 382480
(done 2026-12-30T01:54:40Z) and 414284 (done 2026-12-30T21:20:33Z) -
the next three lightest un-xchecked keys by gate nodes. All standard
@15M archetype: gate 4/4 resolve at 15M, third at 15M, no escalation,
LOSS(2).

- 328199: key_lo 1152921504606850048; key_hi 34359738369; legal 112;
  quads 95,670.
- 382480: key_lo 1157425104234219520; key_hi 34359738369; legal 110;
  quads 95,670.
- 414284: key_lo 1152956688978937856; key_hi 34359738369; legal 115;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102 and
n11-12243-414334-329680-414387-xcheck-0515z-20270102 (this lane's
first two cross-lane batches); same kit pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 328199: legal 112==; gate g1-g4 @15M 4/4 node-exact 6091310
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7191277 ttHits=3711664 ttOverwrites=2998728
  clean == published A/B.
- 382480: legal 110==; gate g1-g4 @15M 4/4 node-exact 6242312
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7446415 ttHits=3802515 ttOverwrites=3252842
  clean == published A/B.
- 414284: legal 115==; gate g1-g4 @15M 4/4 node-exact 6360919
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=7495604 ttHits=3921279 ttOverwrites=3302410
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b3.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 328199: exit 1, 5
FAIL; T2 third result 414284: exit 1, 3 FAIL; T3 legal derived
382480: exit 1, 1 FAIL; T4 published pp1 nodes 382480: exit 1, 1
FAIL); restore 4/4 byte-identical (sha256-checked); clean rerun ALL
PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1, method cross-checked
against GitHub API values in the 0515z kit):
328199 done 715a2fabe95235fa3409ad8fa6d4c23678fcb2fd gate
4a0cc8e3c4f647f250d8402c9409a9e2e4a0d838 legal
5887c158423d19bf3f1822093745b658f8f76119 third
b90d4e71964f62b4fa128a64617a8c5be23d5a00; 382480 done
e69eac1e24d4a3f6b9c7e2780054d0bc56caf820 gate
f67b0ad3708c813167d10a608e97070dc2b19bb1 legal
9a5c780ef25aa618dd9e68ca469af0d611114ba9 third
7c7836e035913d2d7a3ff939eacb45f1477e7998; 414284 done
6ce9802932042acdf868984ef54785231bb2739a gate
5c6a70cac5f0c60ffde244803f44da16518796a2 legal
9cd0ee4fcb44ee35a98a254b7cd8bda0ad38247d third
7d3cf07336ad275ef5b959e692e577203ffdf49f.

12243 xcheck coverage after this kit: 9/63 (54559 same-lane; 376975,
387417, 414334, 329680, 414387, 328199, 382480, 414284 cross-lane).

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
- `scripts/xcheck_verify_12243_3keys_b3.py` - G1..G5 fail-closed
  verifier
- `input/gate-{328199,382480,414284}.csv` - exact-replay inputs
  (11-field format)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
