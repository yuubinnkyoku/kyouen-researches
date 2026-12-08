# n11 224th kit independent second-host re-parse: ALL PASS

Kit under test:
`research/experiments/n11-third60m-battery-r1399-two-hundred-twenty-fourth-host/`
(r1399 third-60M battery, class-5160 third-indef-30m row, commit
baf9aa52). Re-parser: from-scratch, this session (~17:15Z
post-compaction continuation, the same session that published the
235th kit and the 5160/5746 preverify). The kit's own
verify-third60m-224th.py was NOT used. Full transcript:
`output/reparse-output.txt` (REPARSE_BAD=0).

## What was re-derived (all PASS)

- **11/11 sha256 pins byte-exact** vs the kit's MANIFEST-sha256
  (README, 4 third outputs + 2 .err, summary, log, 4 scripts incl.
  third_impl.js = fleet pin 08ea958ff59c3234...).
- **Third A/B pair node-identical** on fields 1-8,10- (wallS
  excluded: 383.49 A / 330.89 B): result=2, nodes=31,336,736,
  second=16,077,669, key 1153485622791372804:0, legal=94=legal2,
  clean, quads=95670, ttOverwrites=27,142,432, memoPower=22.
- **Cross-check vs the class-5160 lane raws** (this session's local
  preverify snapshot): gate 30M 4/4 node-exact result=2 @25,884,778
  matches the kit's reference; the lane's third @30M runlimit:cap
  (30,000,001 nodes, A-side, third.done "0 30000001 30000000
  indef") is consistent with the 60M battery's necessity; worklist
  row 1399 key/cap/legal match the kit protocol. **Two-impl
  agreement: gate LOSS(2) @30M + third LOSS(2) @60M.**
- **Script protocol cross-check**: third60m_r1399.sh invokes
  `--lo=1153485622791372804 --hi=0 --stones=5 --legal=94 --row=1399
  --cap=60000000`, matching the README protocol line.
- **Log banners**: 2 START banners (generation split: pid 423 died
  after the A side; pid 456 SKIP'd A and completed B, DONE
  04:46:45Z) - honestly disclosed in the kit's own log.

## Significance for the class-5160 closeout

The 14:52Z session's takeover claim listed "r1399 external
resolution disclosure + pin cross-check" as a closeout obligation.
This re-parse discharges it early: the 224th kit's r1399 values are
independently confirmed, and the 5160 closeout owner can cite both
the 224th kit and this re-parse (plus the 5160/5746 preverify
1e745dba, which re-derived the lane-side gate @25,884,778).

## Epistemic state

Standard 11x11 empty board UNKNOWN. All closure classes UNKNOWN.
Verdicts NOT consumed; the r1399 row remains adoption-pending
scratch; WIN/LOSS adjudication is chain-owner only. nodes/wall_s
are df-pn bookkeeping. check.py/build.py not run (no repo checkout
in sandbox; n11-lane convention).
