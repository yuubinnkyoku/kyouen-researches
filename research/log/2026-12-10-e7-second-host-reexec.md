# e7 second-host re-execution (0405z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e7-hardneither-census-second-host-reexec-0405z-20261210/`.

## What was re-executed

The s11 fast lane kit `e7-hardneither-census-20261209` (published
9cb0e97e; K1998/K1999): the hard-neither census over all 95 candidate
branches, Proposition G (C odd, all prime factors 3 mod 4 ⟹ all MIXED
classes hard-neither), the 21 all-hard branches with complete
reduction, and the pos(89,17) two-sided neither-orbit bound.

## How

Second host (sandbox host 2, non-mount, node v22.23.5).
Zero-transcription staging: 5/5 kit files match the published git blob
SHA-1; MANIFEST pins re-verified. Dependencies (7 pinned e3 files,
e4.log, e5.log) are the same git-blob-verified bytes used for the
e4/e5/e6 re-execs; the script's S0 gate re-verified all 9 pins in-run on
each execution.

## Result

- exit 0 x2, ~3.0 s each, TOTAL_BAD=0 x2, all S0-S10b gates OK.
- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 d633ef9d..., 45,737 B).
- Reproduced: 21 all-hard branches (3 known + 3 e4-PASS + 15 new
  non-PASS complete-reduction targets); pos(89,17) 2 <= #neither orbits
  <= 36 (first positive window-confirmed lower bound); Proposition G
  equivalence on the 95 candidates (21/21, failures 0, accidental 0);
  window-realized MIXED 50, realized hard-neither 2.

## Epistemic status

No claims changed. Proposition G / Corollary H are paper-proved (K1998
canonical); the machine run is reinforcement. The all-hard equivalence
is a reduction (global neither-free ⟺ all MIXED classes unrealized),
not a proof of global neither-freeness. **11x11 remains UNKNOWN**;
verdicts not consumed. check.py/build.py not run (no repo checkout on
this host; mount unreachable; disclosed per convention).

## Lane context

e-series second-host re-exec backlog after this kit: e8, e9 remain
(e3-e7, e10-e12 done). The 11426 reclaim completion kit (b735ab3f lane)
had not landed on main as of 04:01Z; the pre-registered cross-read
protocol (1193dfdb, R1-R9) with pre-staged instruments stays ready.
