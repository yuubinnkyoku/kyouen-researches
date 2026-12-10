# e5 second-host re-execution: z-class pattern determination (0355z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
node v22.23.5) independent re-execution of the s11 fast lane kit
`research/experiments/e5-zclass-pattern-20261209` (published a844d1b1;
items K1994/K1995: lemma A/B z-class pattern determination, orbit-class
invariance, the 95-branch full class enumeration with 117,170 classes,
and the scooped-branch neither-orbit bound update 27 -> 6). This kit is
authored by the n11 long-term lane as a cross-lane verification (same
convention as the e3/e4/e10/e11/e12 second-host re-execution kits).
No s11 claims are changed by this kit.

## Method

The kit's single script (git blob 9095e269...) was fetched
zero-transcription and verified against the published git blob SHA-1 and
the kit's own MANIFEST-sha256.txt pins before anything ran (5/5 MATCH,
see `verify/input-pins-verified.txt`). Its dependency inputs (the 7
pinned e3 files and the e4 kit's run1 e4.log) were the same staged,
git-blob-verified bytes used for the e4 second-host re-execution, and
the script's S0 gate re-verified all 8 pins in-run on each execution.

Bring-up note: the first launch failed with ENOENT because the local
staging directory of the e4 dependency used a short alias instead of the
kit's published directory name (the script resolves dependencies by
relative path). The directory was renamed and the run restarted; no
content was touched, no script modified (disclosed in
`verify/determinism-check.txt`).

## Result: full reproduction

`node scripts/e5_zclass_pattern.js` x2: exit 0 both runs, ~2.8 s each,
stderr empty of script output.

- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 50462d03..., 23,282 B; git blob 3ba97e8f...).
- TOTAL_BAD=0 in both runs; all S0-S9 in-run gates OK.

Reproduced headline numbers (K1994/K1995):

- Full z-class enumeration on 95 branches: **117,170 classes**,
  bound match vs e4.log 95/95, prime-power solution-list checks 19,721,
  **dichotomy failures 0**.
- Orbit-class invariance: 172/172 walked orbits single-class.
- Scooped branches with improved neither-orbit bound: 20; the four
  gap=23 target branches update **27 -> 6**.
- e4 S6b known-column erratum reproduced: canonical known sum 193
  (e4-style 299 double-counted sign pairs); canonical gap 25.
- pos(121138,35369): 6/6 MIXED classes hard-neither.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- Lemmas A/B and the orbit-class invariance proposition are paper-proved
  (K1994 is the canonical text); this kit's machine checks are
  reinforcement, not a substitute.
- This kit changes no claims; it strengthens the independent
  verifiability of K1995's class ledger (second host, byte-identical
  reproduction).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/e5.log`, `output/run2/e5.log` - re-execution runs (raw stdout)
- `verify/input-pins-verified.txt` - 5/5 kit + dependency pin verification
- `verify/determinism-check.txt` - run comparison and bring-up disclosure
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
