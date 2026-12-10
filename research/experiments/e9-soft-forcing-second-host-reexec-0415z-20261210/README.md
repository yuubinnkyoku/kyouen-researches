# e9 second-host re-execution: soft 2-unit forcing (0415z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e9-soft-forcing-20261209` (published ffb08245;
items K2022/K2023: Lemma K binary-parity lock, Corollaries L/M/N, the
complete hard/soft trichotomy of the 44,254 MIXED classes, and the
global neither-orbit bound sharpening 44,254 -> 39,390). This kit is
authored by the n11 long-term lane as a cross-lane verification (same
convention as the e3-e8/e10-e12 second-host re-execution kits). No s11
claims are changed by this kit. With this kit the e-series second-host
re-execution backlog (e3-e12) is complete.

## Method

The kit's single script (git blob c3c17fba...) was fetched
zero-transcription and verified against the published git blob SHA-1 and
the kit's own MANIFEST-sha256.txt pins before anything ran (5/5 MATCH,
see `verify/input-pins-verified.txt`). Its dependency inputs (the 7
pinned e3 files, e4.log, e7.log, e8.log) were the same staged,
git-blob-verified bytes used for the earlier second-host re-executions,
and the script's S0 gate re-verified all 10 pins in-run on each
execution (also parsing e8.log S8 rows and e7.log S9/S10 rows).

## Result: full reproduction

`node --no-warnings scripts/e9_soft_forcing.js` x2: exit 0 both runs,
~8.9 s each, stderr empty.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 4c7c6722..., 33,200 B; git blob 4ebf75af...).
- TOTAL_BAD=0 in both runs; all S0-S11 in-run gates OK.

Reproduced headline numbers (K2022/K2023):

- Lemma K: j=v2(g)=t-1 classes 24,216, all soft (v2(w)=v2(r)=t-1
  exactly, v2(s+-)>=t), 704 census points verified.
- Complete trichotomy of MIXED 44,254: hard-neither 39,390 /
  main-forced 2,432 / flip-forced 2,432; point cross-tab violations 0.
- Corollary N cap-open PURE: 692 + 692 classes, 292 points exactly
  both, violations 0.
- **Global neither-orbit bound 44,254 -> 39,390** (Corollary M), with
  tightening on 55 of 95 branches (largest: pos(301729,60817)
  6180->5604, pos(5473,1) 1956->1716, pos(577,145) 1728->1296).
- **pos(89,17) two-sided bound 2 <= #neither orbits <= 24** (was 36;
  the 12 soft classes are exactly main/flip, never neither).

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- Lemma K and Corollaries L/M/N are paper-proved (K2022 is the
  canonical text); this kit's machine checks are reinforcement, not a
  substitute. The per-branch bounds are class-count bounds on neither
  orbits, not proofs of neither-freeness; realization decisions remain
  with the long-term lane.
- This kit changes no claims; it strengthens the independent
  verifiability of K2023's trichotomy census (second host,
  byte-identical reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e9.log`, `output/run2/e9.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 5/5 kit + dependency pin verification
- `verify/determinism-check.txt` - run comparison record
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
