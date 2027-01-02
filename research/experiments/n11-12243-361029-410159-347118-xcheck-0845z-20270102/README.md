# n11-12243 361029+410159+347118 cross-lane xcheck (0845z lane, 2027-01-02)

Eleventh cross-lane remeasure xcheck batch of the n11-12243 battery
(u63 rank 221, 63-key STOP_AT_WIN battery, experiment dir
research/experiments/n11-12243-battery-1913z-20261229/, measurement
complete 63/63). Keys: 361029 (done row KEY_DONE 02:57:31Z), 410159
(done row KEY_DONE 14:33:04Z) and 347118 (done row KEY_DONE
02:03:39Z).

Key selection note: this trio is exactly the batch 11 designated by
the 0800z lane's remaining-key ranking note (33fdc570,
research/log/2027-01-02-0850z-n11-12243-xcheck-remaining-ranking.md):
the next three lightest un-xchecked keys by published pp1 gate nodes
after batch 10 (361029 7,539,520 < 410159 7,696,063 < 347118
7,723,691), ranks 4-6 of the 36-key census. No commit on main
touched any of the three keys between the ranking note and this
batch's start.

All standard @15M archetype: gate 4/4 resolve at 15M, third at 15M,
no escalation, LOSS(2).

- 361029: key_lo 1152921506754332672; key_hi 34359738369; legal 111;
  quads 95,670.
- 410159: key_lo 1152921504606865408; key_hi 34359738369; legal 114;
  quads 95,670.
- 347118: key_lo 1170935903116331008; key_hi 34359738369; legal 112;
  quads 95,670.

Precedent: n11-12243-54559-xcheck-0030z-20270102,
n11-12243-376975-387417-xcheck-0500z-20270102,
n11-12243-414334-329680-414387-xcheck-0515z-20270102,
n11-12243-328199-382480-414284-xcheck-0530z-20270102,
n11-12243-414394-414374-409461-xcheck-0545z-20270102,
n11-12243-397469-391755-405745-xcheck-0545z-20270102,
n11-12243-413974-230064-34102-xcheck-0545z-20270102,
n11-12243-411887-357110-353052-xcheck-0545z-20270102,
n11-12243-402015-413065-385060-xcheck-0545z-20270102,
n11-12243-413619-349939-395741-xcheck-0800z-20270102 and
n11-12243-414108-413812-367896-xcheck-0845z-20270102; same kit
pattern, same engine pins.

## Result: 21/21 measurement processes node-exact vs published rows

- 361029: legal 111==; gate g1-g4 @15M 4/4 node-exact 7539520
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9113730 ttHits=4550839 ttOverwrites=4919430
  clean == published A/B.
- 410159: legal 114==; gate g1-g4 @15M 4/4 node-exact 7696063
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9186045 ttHits=4536922 ttOverwrites=4991754
  clean == published A/B.
- 347118: legal 112==; gate g1-g4 @15M 4/4 node-exact 7723691
  result=2 LOSS == published pp1-pp4; third X/Y @15M pair-identical
  result=2 expansion=9277117 ttHits=4534386 ttOverwrites=5082822
  clean == published A/B.

Verify G1..G5 ALL PASS for all three keys first run
(scripts/xcheck_verify_12243_3keys_b11.py, stdlib, fail-closed; G5 is
a direct published-vs-xcheck field-exact comparison, tag and wall_s
excluded). Tamper 5/5 fail-closed (T1 gate nodes 347118
7723691->7723692: exit 1, G2+G5 FAIL; T2 third expansion 347118
9277117->9277118: exit 1, G3+G5 FAIL; T3 legal derived 347118
112->111: exit 1, G1 FAIL; T4 published pp1 nodes 347118: exit 1, G5
FAIL; T5 third result 347118 2->1 WIN: exit 1, G3+G4+G5 FAIL - G4
WIN detection exercised); restore cmp-verified byte-identical (5/5
data files); clean rerun ALL PASS exit 0.

Published rows fetched from main and git-blob-SHA verified byte-exact
(blob SHAs computed locally via the git blob sha1 construction and
matched against the GitHub API listing values; done-361029 blob
52dd2c23..., gate-361029 blob 6ef41f4c..., all 12 published files
OK). Input CSVs: gate-347118.csv blob 3cea62818afb7133a02dccfb4e7ebb
03e297adb5 is byte-identical to the battery kit CSV of the same name
(matched against the GitHub API blob SHA); gate-361029.csv (blob
b8dbc27971322a7788048cd4a6514ca87f633ce3) and gate-410159.csv (blob
9d4906da8a632b0dacd284b02e406e9231f0347c) were constructed from the
published gate rows - no kit CSV exists for them, same as batch 8's
gate-413065.csv, batch 9's gate-349939.csv and batch 10's
gate-414108.csv.

12243 xcheck coverage after this kit: 33/63 (30 by batches 1-10
plus these three). The remaining 30 un-xchecked keys keep the
ranking note's order; next-lightest trio: 412723 (8,073,489), 398966
(8,124,846), 411366 (8,147,404). 406808 (rank 36) is a 30M-battery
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
processes, driven in parallel by the resume-safe skip-grep driver in
foreground `timeout 290` rounds; 21/21 processes completed at
09:55:00Z on a 2-core sandbox). Environment reset disclosure: the
sandbox environment was reset once at ~09:30Z and the work directory
was wiped; the first partial drive (legal probes + first gate rows)
was lost, nothing had been published from it, the kit was rebuilt
from main (published rows re-fetched and blob-SHA re-verified) and
the full 21-process drive was re-run from scratch - every row in
output/ comes from the post-reset re-drive (see output/run-xcheck.log
reset note; gate files exactly 16 lines = 4 gates x 4 rows, third
files exactly 2 rows, all newline-terminated).

## Epistemic state

11x11 empty board UNKNOWN. This xcheck is an independent-verification
statement about the published 12243 measurement evidence, not a
verdict. WIN/LOSS adjudication is the chain owner's exclusive right.

## Files

- `run_xcheck.sh` - resume-safe driver (skip-grep), engine sha pins
  enforced at start
- `scripts/jsreplay.js`, `scripts/third_impl.js` - pinned engines
- `scripts/xcheck_verify_12243_3keys_b11.py` - G1..G5 fail-closed
  verifier
- `scripts/tamper_b11.sh` - 5-case fail-closed tamper suite
- `input/gate-{361029,410159,347118}.csv` - exact-replay inputs
  (11-field format; 347118 byte-identical to the battery kit CSV,
  361029/410159 constructed from the published gate rows)
- `published/` - battery kit rows (done/gate/legal/third per key),
  blob-SHA verified
- `output/` - xcheck rows (legal/xcheck-gate/xcheck-third per key) +
  run log + verify log + tamper log
- `MANIFEST-sha256`
