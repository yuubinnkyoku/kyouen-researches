# e9 second-host re-execution (0415z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e9-soft-forcing-second-host-reexec-0415z-20261210/`.

## What was re-executed

The s11 fast lane kit `e9-soft-forcing-20261209` (published ffb08245;
K2022/K2023): Lemma K (binary-parity lock: j=v2(g)=t-1 classes have
v2(w)=v2(r)=t-1 exactly and the soft 2-unit always cuts through on both
sides), Corollaries L/M/N, the complete hard/soft trichotomy of the
44,254 MIXED classes, and the global neither-orbit bound sharpening.

## How

Second host (sandbox host 2, non-mount, node v22.23.5).
Zero-transcription staging: 5/5 kit files match the published git blob
SHA-1; MANIFEST pins re-verified. Dependencies (7 pinned e3 files,
e4.log, e7.log, e8.log) are the same git-blob-verified bytes used for
the earlier re-execs; the script's S0 gate re-verified all 10 pins
in-run on each execution and parsed the e7/e8 ledger rows.

## Result

- exit 0 x2, ~8.9 s each, TOTAL_BAD=0 x2, all S0-S11 gates OK, stderr
  empty.
- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 4c7c6722..., 33,200 B).
- Reproduced: Lemma K 24,216 soft classes / 704 points; trichotomy
  hard-neither 39,390 / main-forced 2,432 / flip-forced 2,432 of MIXED
  44,254 with point cross-tab violations 0; Corollary N cap-open PURE
  692+692 classes, 292 points exactly both; global #neither orbits
  <= 39,390 (from 44,254), tightening on 55/95 branches; pos(89,17)
  2 <= #neither orbits <= 24 (was 36).

## Epistemic status

No claims changed. Lemma K / Corollaries L/M/N are paper-proved (K2022
canonical); the machine run is reinforcement. The bounds are class-count
bounds on neither orbits, not proofs of neither-freeness. **11x11
remains UNKNOWN**; verdicts not consumed. check.py/build.py not run
(no repo checkout on this host; mount unreachable; disclosed per
convention).

## Lane context

With this kit the s11 e-series second-host re-execution backlog
(e3-e12) is complete: e3 (ea785890, parallel session), e4-e9 (this
session, a1e37aea/63ae2e4b/c8777475/2ee03448/f41107aa + this kit),
e10 (5229a6e6), e11 (e9bbb70e), e12 (586a84e5). The 11426 reclaim
completion kit (b735ab3f lane) had not landed on main as of 04:12Z;
the pre-registered cross-read protocol (1193dfdb, R1-R9) with
pre-staged instruments stays ready.
