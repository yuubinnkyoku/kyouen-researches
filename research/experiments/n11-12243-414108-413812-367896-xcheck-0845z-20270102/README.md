# n11-12243 414108+413812+367896 cross-lane xcheck (0845z lane, 2027-01-02)

Tenth cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 414108 (done 2026-12-31T01:54:56Z), 413812
(done 2026-12-30T00:42:11Z) and 367896 (done 2026-12-30T02:03:38Z).

Key selection note: this trio is exactly the batch 10 designated by
the 0800z lane's remaining-key ranking note (33fdc570,
research/log/2027-01-02-0850z-n11-12243-xcheck-remaining-ranking.md):
the lightest three un-xchecked keys by published pp1 gate nodes
(414108 7,183,193 < 413812 7,450,221 < 367896 7,462,686). This lane
reached the same trio independently from the battery verdict CSV
before reading that note (both selections agree; note that the older
batch 5/8 README chain had called 395741 (7,200,668) "lightest
un-xchecked next", overlooking 414108 at 7,183,193 - the ranking
note's census supersedes those informal next-key lists). No commit on
main touched any of the three keys between the ranking note
(08:38:42Z) and this batch's start.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 414108: key_lo 1152921504615237632; key_hi 34359738369; legal 114;
  quads 95,670.
- 413812: key_lo 1152921504606849026; key_hi 34359738369; legal 107;
  quads 95,670.
- 367896: key_lo 1161928703861590016; key_hi 34359738369; legal 112;
  quads 95,670.

Precedent: n11-12243-54559-xcheck-0030z-20270102,
n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102,
n11-12243-397469-391755-405745-xcheck-0545z-20270102,
n11-12243-413974-230064-34102-xcheck-0545z-20270102,
n11-12243-411887-357110-353052-xcheck-0545z-20270102,
n11-12243-402015-413065-385060-xcheck-0545z-20270102 and
n11-12243-413619-349939-395741-xcheck-0800z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 414108: legal 114==; gate g1-g4 @15M 4/4 node-exact 7183193
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8575124 ttHits=4437984 ttOverwrites=4380856
  clean == published A/B.
- 413812: legal 107==; gate g1-g4 @15M 4/4 node-exact 7450221
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9326120 ttHits=4781266 ttOverwrites=5131828
  clean == published A/B.
- 367896: legal 112==; gate g1-g4 @15M 4/4 node-exact 7462686
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=8993821 ttHits=4512898 ttOverwrites=4799527
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b10.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 413812: exit 1,
G2+G5 FAIL; T2 third result 414108 2->4: exit 1, G3+G5 FAIL; T3
legal derived 367896: exit 1, G1 FAIL; T4 published pp1 nodes 413812:
exit 1, G5 FAIL; T5 third result 367896 2->1 WIN: exit 1, G3+G4+G5
FAIL - G4 WIN detection exercised); restore cmp-verified
byte-identical (5/5 data files); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via the git blob sha1 construction and
matched against the GitHub API listing values; input CSVs
gate-413812.csv blob b3fff612001b1a6307dfc0bbc616e95885ed8a38 and
gate-367896.csv blob 90e2e49912694eab74a8c96c1482caec6a6a8979 are
byte-identical to the battery kit input CSVs with the same names;
gate-414108.csv constructed from the published gate rows - no kit
CSV exists for it, same as batch 8's gate-413065.csv and batch 9's
gate-349939.csv).

12243 xcheck coverage after this kit: 30/63 (27 by batches 1-9 plus
these three). The remaining 33 un-xchecked keys keep the ranking
note's order; next-lightest trio: 361029 (7,539,520), 410159
(7,696,063), 347118 (7,723,691). 406808 (rank 36) is a 30M-battery
archetype key per the ranking note and needs a nonstandard kit.

## Engine pins (sha256-verified against the standing pins)

- jsreplay.js 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
- third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

## Scope disclosure

The battery kit was NOT touched, no runner launched, no verdicts
consumed, no adjudication. The measurement-complete battery's rows
are adoption-pending scratch; only main-published rows were
compared. The xcheck processes were run fresh-cold from the pinned
engines (3 keys x (1 legal probe + 4 gate passes + 2 third runs) = 21
processes, 08:43:26Z-09:09:58Z wall on a 2-core sandbox, 3 keys
driven in parallel by the resume-safe skip-grep driver; the initial
background launch was killed by the sandbox wrapper after the legal
probes and resumed in foreground rounds with zero data loss - see
output/run-xcheck.log resume note; every process completed, gate
files exactly 16 lines = 4 gates x 4 rows, third files exactly 2
rows, all newline-terminated).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b10.py` - G1..G5 fail-closed
  verifier
- `input/gate-{414108,413812,367896}.csv` - exact-replay inputs
  (11-field format; 413812/367896 byte-identical to the battery kit
  CSVs, 414108 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
