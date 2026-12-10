# e6 second-host re-execution (0400z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e6-zclass-three-unit-second-host-reexec-0400z-20261210/`.

## What was re-executed

The s11 fast lane kit `e6-zclass-three-unit-20261209` (published
764630e0; K1996/K1997): lemma A' (ell=3 unit) integration, all-95-branch
scooping, the DEAD-class elimination (37,974 classes with v3(g)=0 are
unrealizable), and the neither-orbit bound updates on all 95 branches.

## How

Second host (sandbox host 2, non-mount, node v22.23.5).
Zero-transcription staging: 5/5 kit files match the published git blob
SHA-1; MANIFEST pins re-verified. Dependencies (7 pinned e3 files,
e4.log, e5.log) are the same git-blob-verified bytes used for the e4/e5
re-execs; the script's S0 gate re-verified all 9 pins in-run on each
execution.

## Result

- exit 0 x2, ~2.9 s each, TOTAL_BAD=0 x2, all S0-S9 gates OK.
- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 44121319..., 31,311 B).
- Reproduced: scooped 95/95; classes 117,170 with DEAD 37,974 / MIXED
  44,254 / boundLive 79,196; dichotomy failures 0; e5 full reproduction
  95/95 (e5-scooped 20/20 type-identical, DEAD-free); bound updates
  (neg(17305348,12046613) 18144->4788, pos(301729,60817) 14688->6180,
  pos(2026009,53353) 7344->3586, pos(577,145) 6732->1728, pos(89,17)
  208->36, neg(2137,1220) 144->18); MIXED=0 branches 0; hard-neither
  ledgers (pos(121138,35369) 6/6, pos(1465,2) 36/36,
  pos(8875105,825266) 36/36, neg(3809,3137)/neg(949,493) 2/22).

## Epistemic status

No claims changed. Lemma A' is paper-proved (K1996 canonical); the
machine run is reinforcement. **11x11 remains UNKNOWN**; verdicts not
consumed. check.py/build.py not run (no repo checkout on this host;
mount unreachable; disclosed per convention).

## Lane context

e-series second-host re-exec backlog after this kit: e7, e8, e9 remain
(e3-e6, e10-e12 done). The 11426 reclaim completion kit (b735ab3f lane)
had not landed on main as of 03:56Z; the pre-registered cross-read
protocol (1193dfdb, R1-R9) with pre-staged instruments stays ready.
