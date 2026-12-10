# e7 second-host re-execution: hard-neither census (0405z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e7-hardneither-census-20261209` (published 9cb0e97e;
items K1998/K1999: Proposition G hard-neither census, the 21 all-hard
branches with complete reduction, and the pos(89,17) two-sided
neither-orbit bound 2 <= # <= 36). This kit is authored by the n11
long-term lane as a cross-lane verification (same convention as the
e3-e6/e10-e12 second-host re-execution kits). No s11 claims are changed
by this kit.

## Method

The kit's single script (git blob 952e773e...) was fetched
zero-transcription and verified against the published git blob SHA-1 and
the kit's own MANIFEST-sha256.txt pins before anything ran (5/5 MATCH,
see `verify/input-pins-verified.txt`). Its dependency inputs (the 7
pinned e3 files, the e4 kit's run1 e4.log, and the e5 kit's run1 e5.log)
were the same staged, git-blob-verified bytes used for the e4/e5/e6
second-host re-executions, and the script's S0 gate re-verified all 9
pins in-run on each execution.

## Result: full reproduction

`node scripts/e7_hardneither_census.js` x2: exit 0 both runs, ~3.0 s
each, stderr empty of script output.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 d633ef9d..., 45,737 B; git blob 16a3a592...).
- TOTAL_BAD=0 in both runs; all S0-S10b in-run gates OK.

Reproduced headline numbers (K1998/K1999):

- **21 all-hard branches** (complete reduction "global neither-free
  ⟺ all MIXED classes unrealized"): 3 known + 3 e4-PASS + **15 new
  non-PASS complete-reduction targets**.
- **pos(89,17) two-sided bound: 2 <= #neither orbits <= 36** (first
  positive window-confirmed lower bound, an instance of Corollary H).
- Proposition G equivalence on the 95 candidates: condition branches
  with MIXED>0 all-hard 21/21, failures 0, accidental all-hard outside
  the condition 0.
- Window-realized MIXED 50, realized hard-neither 2 (pos(89,17));
  S8/S10 hard-count cross-checks 13/13.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- Proposition G and Corollary H are paper-proved (K1998 is the
  canonical text); this kit's machine checks are reinforcement, not a
  substitute. The 21-branch all-hard equivalence is a reduction, not a
  proof of global neither-freeness (realization judgments remain with
  the long-term lane).
- This kit changes no claims; it strengthens the independent
  verifiability of K1999's census (second host, byte-identical
  reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e7.log`, `output/run2/e7.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 5/5 kit + dependency pin verification
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
