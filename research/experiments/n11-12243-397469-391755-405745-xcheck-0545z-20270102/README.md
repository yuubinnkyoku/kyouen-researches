# n11-12243 397469+391755+405745 cross-lane xcheck (0545z lane, 2027-01-02)

Fifth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 397469 (done 2026-12-30T14:40:54Z), 391755
(done 2026-12-30T13:20:47Z) and 405745 (done 2026-12-30T14:32:13Z).
Second batch of the same 0545z lane session (after batch 4,
n11-12243-414394-414374-409461-xcheck-0545z-20270102).

Key selection note: this batch intentionally SKIPS AHEAD past the
three keys 411887 (6804912), 357110 (6836449), 353052 (6847857)
listed as "next three lightest" in the batch 4 README. Rationale:
the successor lane (0600z nominal) was presumed in flight on exactly
those three keys at publication time of batch 4 (the lane cadence
publishes one batch per lane); taking the next three avoids a
near-certain duplicate-compute race. If those three keys are still
un-xchecked when a later lane reads this, they remain the lightest
un-xchecked and should be taken next.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 397469: key_lo 1152921504606980096; key_hi 34359738369; legal 108;
  quads 95,670.
- 391755: key_lo 1152922604118476800; key_hi 34359738369; legal 115;
  quads 95,670.
- 405745: key_lo 1152921504606881792; key_hi 34359738369; legal 112;
  quads 95,670.

Precedent: n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102 and
n11-12243-414394-414374-409461-xcheck-0545z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 397469: legal 108==; gate g1-g4 @15M 4/4 node-exact 6909711
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8241475 ttHits=4208996 ttOverwrites=4047329
  clean == published A/B.
- 391755: legal 115==; gate g1-g4 @15M 4/4 node-exact 6954224
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8248630 ttHits=4163626 ttOverwrites=4054408
  clean == published A/B.
- 405745: legal 112==; gate g1-g4 @15M 4/4 node-exact 6979681
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8455269 ttHits=4360557 ttOverwrites=4261079
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b6.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 397469: exit 1,
G2+G5 FAIL; T2 third result 405745: exit 1, G3+G4+G5 FAIL;
T3 legal derived 391755: exit 1, G1 FAIL; T4 published pp1 nodes
391755: exit 1, G5 FAIL); restore sha256-checked byte-identical
(the only manifest mismatch after restore was output/tamper.log
itself, a self-reference artifact; all data files byte-identical);
clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via git blob sha1 and matched against the
GitHub API listing values, 12/12):
397469 done aa6685e0b948837a6d4a4dbf4902f1e7dbc610c6 gate
fabefc4577fd6053f94d9de693c6266c6cc47d47 legal
acbe654f70e61fbb5fe7bacec86d451b9bb522c5 third
94f0d6a00d3a5ad91f1613fd8c79ee235e8636d0; 391755 done
f9e5df9095fb959150e208efef7e4edb176f6517 gate
da6d020f3859fdf476b5f6f8b25cd13ed3ca8a57 legal
43d43dd719a0930354e17402c4b2ba902f53a941 third
9751719847252137c2df8575c183030b62c8b6bc; 405745 done
0dcd5f5890c1447f44287e18ef0327b64d75cf22 gate
4c831e6d93ceba9ec62c3c072d1666b80bbfd866 legal
6015283d0b69e6c851986439aef5dfb8a081b67d third
5d4e4bf8fca04edba4c69e946969387cb81fabe6.

12243 xcheck coverage after this kit: 15/63 assuming batch 5
(411887, 357110, 353052) lands; 15/63 by this lane's two batches
alone (54559 same-lane; 376975, 387417, 414334, 329680, 414387,
328199, 382480, 414284, 414394, 414374, 409461, 397469, 391755,
405745 cross-lane). The three skipped keys 411887/357110/353052
remain the lightest un-xchecked if no other lane took them.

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
zero data loss and no partial-line artifacts.

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b6.py` - G1..G5 fail-closed
  verifier
- `input/gate-{397469,391755,405745}.csv` - exact-replay inputs
  (11-field format; all three constructed from the published gate rows
  key,res,5,key_lo,key_hi,legal,0,0,0,0,0 - none of these keys has a
  CSV in the battery kit input dir)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
