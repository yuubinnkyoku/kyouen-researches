# n11-12243 376975+387417 cross-lane xcheck (0500z lane, 2027-01-02)

First CROSS-LANE (different lane than the measuring lane) remeasure
xcheck of the n11-12243 battery (u63 rank 221, 63-key STOP_AT_WIN
battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 376975 (done 2027-01-02T02:52:51Z) and 387417
(done 2027-01-01T14:46:05Z), the two lightest un-xchecked keys by gate
nodes after 54559 (the 0030z same-lane xcheck). Both standard @15M
archetype: gate 4/4 resolve at 15M, third at 15M, no escalation,
LOSS(2).

- 376975: key_lo 1152921505680590848; key_hi 34359738369; legal 110;
  quads 95,670.
- 387417: key_lo 1152921504607111168; key_hi 34359738369; legal 111;
  quads 95,670.

Precedent: the n11-12243-54559-xcheck-0030z-20270102 kit (same-lane
repro focus; its README explicitly notes a cross-lane xcheck by
another lane remains valuable and non-duplicative), the n11-30645
15-key xcheck series (2130z + 2330z lanes) and the n11-31764 per-key
xcheck series (all 63 keys); same kit pattern, same engine pins.

## Result: 14/14 measurement processes node-exact vs published rows

- 376975: legal 110==; gate g1-g4 @15M 4/4 node-exact 5565213
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=6593725 ttHits=3413129 ttOverwrites=2404562
  clean == published A/B.
- 387417: legal 111==; gate g1-g4 @15M 4/4 node-exact 5570841
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=6581001 ttHits=3453440 ttOverwrites=2392140
  clean == published A/B.

Verify G1..G5 ALL PASS for both keys first run
(scripts/xcheck_verify_12243_2keys.py, stdlib, fail-closed; G5 is a
direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 4/4 fail-closed (T1 gate nodes 376975, T2 third
result 387417, T3 legal derived 376975, T4 published pp1 nodes
387417); restore 4/4 byte-identical (sha256-checked); clean rerun ALL
PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact:
376975 done a4fee5e080b4dfd131a3640184227a4d6ad46289 gate
e14dc9d98f6923bb5ca3388ed507b2dcaae015ce legal
0d8ae02612f1fdb1de3ca9e7b9c85fa280f0b51e third
96fa48a268fb75c9881ee2fa7fa92322dc0b7212; 387417 done
fab9440ede1e0619b817ee13e7c6fa57ca64ad89 gate
b459897307e3650fb2d820e0c7ca555dd767451c legal
e81363cf77522942099616093867f4b05205aaae third
b129e6bb430b757f12987f9514a676b3952e00c0.

12243 xcheck coverage after this kit: 3/63 (54559 same-lane, 376975
+ 387417 cross-lane).

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows are
adoption-pending scratch; only main-published rows were compared. The
xcheck processes were run fresh-cold from the pinned engines (2 keys x
(1 legal probe + 4 gate passes + 2 third runs) = 14 processes, plus a
fresh legal-probe repro for 387417 byte-identical to the first probe).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_2keys.py` - G1..G5 fail-closed verifier
- `input/gate-376975.csv`, `input/gate-387417.csv` - exact-replay
  inputs (11-field format)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
