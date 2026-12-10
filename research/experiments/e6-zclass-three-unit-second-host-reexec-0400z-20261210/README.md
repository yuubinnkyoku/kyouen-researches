# e6 second-host re-execution: three-unit z-class scope (0400z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e6-zclass-three-unit-20261209` (published 764630e0;
items K1996/K1997: lemma A' for the ell=3 unit, all-95-branch scooping,
DEAD-class elimination 37,974, and the neither-orbit bound updates on all
95 branches). This kit is authored by the n11 long-term lane as a
cross-lane verification (same convention as the e3/e4/e5/e10/e11/e12
second-host re-execution kits). No s11 claims are changed by this kit.

## Method

The kit's single script (git blob e56cbace...) was fetched
zero-transcription and verified against the published git blob SHA-1 and
the kit's own MANIFEST-sha256.txt pins before anything ran (5/5 MATCH,
see `verify/input-pins-verified.txt`). Its dependency inputs (the 7
pinned e3 files, the e4 kit's run1 e4.log, and the e5 kit's run1 e5.log)
were the same staged, git-blob-verified bytes used for the e4/e5
second-host re-executions, and the script's S0 gate re-verified all 9
pins in-run on each execution.

## Result: full reproduction

`node scripts/e6_zclass_three_unit.js` x2: exit 0 both runs, ~2.9 s
each, stderr empty of script output.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 44121319..., 31,311 B; git blob 0de65738...).
- TOTAL_BAD=0 in both runs; all S0-S9 in-run gates OK.

Reproduced headline numbers (K1996/K1997):

- **scooped 95/95** (e5 was 20/95); unscooped branches 0.
- Full re-classification of the 117,170 classes: **DEAD 37,974**
  (v3(g)=0, unrealizable), **MIXED 44,254**, boundLive 79,196;
  dichotomy failures 0.
- e5 full reproduction: typeE5 counts, bounds, canonicalKnown all match
  e5.log S9 on 95/95; e5-scooped 20 branches type-identical and
  DEAD-free 20/20.
- Neither-orbit bound updates on all 95 branches, including
  neg(17305348,12046613) 18144->4788, pos(301729,60817) 14688->6180,
  pos(2026009,53353) 7344->3586, pos(577,145) 6732->1728,
  pos(89,17) 208->36, neg(2137,1220) 144->18; MIXED=0 branches: 0.
- hard-neither classes: pos(121138,35369) 6/6, pos(1465,2) 36/36,
  pos(8875105,825266) 36/36, neg(3809,3137)/neg(949,493) 2/22.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- Lemma A' is paper-proved (K1996 is the canonical text); this kit's
  machine checks are reinforcement, not a substitute.
- This kit changes no claims; it strengthens the independent
  verifiability of K1997's class ledger and bound updates (second host,
  byte-identical reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e6.log`, `output/run2/e6.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 5/5 kit + dependency pin verification
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
