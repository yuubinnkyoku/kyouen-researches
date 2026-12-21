# e4 second-host re-execution: global neither threshold (0350z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e4-global-neither-threshold-20261209`
(published 970980bc, manifest erratum a844d1b1; items K1992/K1993:
threshold theorem for global neither-freeness, S4 z-side local
solvability, z-class orbit-count upper bound). This kit is authored by
the n11 long-term lane as a cross-lane verification (same convention as
the e3/e10/e11/e12 second-host re-execution kits). No s11 claims are
changed by this kit.

## Method

The kit's single script (git blob e9a7a13c...) and its 7 pinned inputs
(branches_110.txt plus analysis.log and search-1..5.log from the e3 kit)
were fetched zero-transcription and verified before anything ran:
5/5 kit files and 7/7 e3 inputs match the published git blob SHA-1,
and all 7 input sha256 values match the pins hard-coded in the
published script's S0 gate (see `verify/input-pins-verified.txt`).
The published MANIFEST pins were re-verified against the staged bytes.

## Result: full reproduction

`node scripts/e4_global_neither_threshold.js` x2: exit 0 both runs,
~2.8 s each, stderr empty of script output.

- run1 == run2 byte-identical (sha256 04ed2c05..., 11,710 B raw stdout).
- Both runs are byte-identical to the published run1/run2 logs on all
  11,709 published bytes. Disclosed 1-byte difference: the published
  blobs omit the final 0x0A after "TOTAL_BAD=0" that raw stdout emits;
  this kit's logs keep the raw capture (see
  `verify/determinism-check.txt`).
- TOTAL_BAD=0 in both runs; the S0 pin gate re-verified all 7 inputs
  on this host in each run.

Reproduced headline numbers (K1992/K1993):

- **PASS 9 branches = global neither-freeness** by the threshold
  theorem: pos(37,1), pos(409,13), pos(1018,101), neg(33973,17876),
  pos(21865,3074), neg(2137,1220), neg(46804,28013), pos(5849,233),
  pos(8753,850).
- T4'-inverse counterexamples: 9; 86 branches remain OPEN (formal class
  group territory).
- S4 z-side local obstruction: structurally void (566 mixed patterns
  x 2 representatives, 0 violations, 0 undecided).
- z-class orbit upper bound ledger: 95/95 branches known <= bound.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- The threshold theorem and S4 lemma are paper-proved universal
  propositions (K1992 is the canonical text); this kit's machine checks
  are reinforcement, not a substitute for the proofs.
- The PASS-9 conclusion composes the theorem with K1979's in-window
  complete enumeration, whose completeness rests on K1979's
  iter==est ledger, not on this kit.
- This kit changes no claims; it strengthens the independent
  verifiability of K1993's machine verification (second host,
  byte-identical reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e4.log`, `output/run2/e4.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 12/12 staging pin verification
- `verify/determinism-check.txt` - run comparison and 1-byte disclosure
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
