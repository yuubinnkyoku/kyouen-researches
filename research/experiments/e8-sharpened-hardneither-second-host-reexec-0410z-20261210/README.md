# e8 second-host re-execution: sharpened hard-neither (0410z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e8-sharpened-hardneither-20261209` (published
3bd1d042; items K2012/K2013: Lemma J blocked-side cap, the F/F'/F''
hard-neither criteria hierarchy, Proposition G'' and Corollary I, and
the K1994 Corollary E soft-classification erratum). This kit is
authored by the n11 long-term lane as a cross-lane verification (same
convention as the e3-e7/e10-e12 second-host re-execution kits). No s11
claims are changed by this kit.

## Method

The kit's single script (git blob bd88429b...) was fetched
zero-transcription and verified against the published git blob SHA-1
and the kit's own MANIFEST-sha256.txt pins before anything ran (5/5
MATCH, see `verify/input-pins-verified.txt`). Its dependency inputs
(the 7 pinned e3 files, the e4 kit's run1 e4.log, and the e7 kit's
run1 e7.log) were the same staged, git-blob-verified bytes used for the
earlier second-host re-executions, and the script's S0 gate re-verified
all 9 pins in-run on each execution (also parsing e7.log S9/S10 rows:
95/95, allHard=21, gList=21, accidental=0).

## Result: full reproduction

`node --no-warnings scripts/e8_sharpened_hardneither.js` x2: exit 0
both runs, ~6.3 s each, stderr empty.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 3b695da5..., 29,429 B; git blob 2d1dd612...).
- TOTAL_BAD=0 in both runs; all S0-S11 in-run gates OK.

Reproduced headline numbers (K2012/K2013):

- hard-neither classes: **F 16,646 / F' 26,422 / F'' 39,390**
  (MIXED total 44,254).
- all-hard branches: **F 21 / F' 21 / F'' 40** (19 new beyond F).
- realized hard-neither: F = F' = F'' = 2 (window-confirmed neither
  orbits).
- Corollary I violations 0 (2,216 PURE-class points checked, refined
  check 0, lone-soft-2-unit cap-open cases PURE+1 692 / PURE-1 692);
  Proposition G under F' 21/21, failures 0, accidental 0.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- Lemma J, Proposition G'' and Corollary I are paper-proved (K2012 is
  the canonical text); this kit's machine checks are reinforcement, not
  a substitute. All-hard branches are reductions, not proofs of global
  neither-freeness; realization decisions remain with the long-term
  lane.
- This kit changes no claims; it strengthens the independent
  verifiability of K2013's sharpened census (second host, byte-identical
  reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e8.log`, `output/run2/e8.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 5/5 kit + dependency pin verification
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
