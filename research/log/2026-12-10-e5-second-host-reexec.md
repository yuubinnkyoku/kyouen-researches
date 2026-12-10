# e5 second-host re-execution (0355z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e5-zclass-pattern-second-host-reexec-0355z-20261210/`.

## What was re-executed

The s11 fast lane kit `e5-zclass-pattern-20261209` (published a844d1b1;
K1994/K1995): lemma A/B z-class pattern determination (dichotomy),
orbit-class invariance, the 95-branch full z-class enumeration
(117,170 classes), and the scooped-branch neither-orbit bound update
(gap=23 four targets: 27 -> 6), plus the e4 S6b known-column erratum
(canonical known sum 193 vs e4-style 299).

## How

Second host (sandbox host 2, non-mount, node v22.23.5).
Zero-transcription staging: 5/5 kit files match the published git blob
SHA-1; MANIFEST pins re-verified. Dependencies (7 pinned e3 files, e4
run1 log) are the same git-blob-verified bytes used for the e4 re-exec;
the script's S0 gate re-verified all 8 pins in-run on each execution.
Bring-up disclosure: first launch hit ENOENT because the local e4
dependency directory used a short alias; renamed to the published kit
name, no content touched, no script modified.

## Result

- exit 0 x2, ~2.8 s each, TOTAL_BAD=0 x2, all S0-S9 gates OK.
- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 50462d03..., 23,282 B).
- Reproduced: 117,170 classes; dichotomy failures 0 (all classes);
  bound match vs e4.log 95/95; prime-power solution-list checks 19,721;
  172/172 walked orbits single-class; scooped branches with improved
  bound 20; canonical known sum 193; pos(121138,35369) 6/6 hard-neither.

## Epistemic status

No claims changed. Lemmas A/B and orbit-class invariance are paper-proved
(K1994 canonical); the machine run is reinforcement. **11x11 remains
UNKNOWN**; verdicts not consumed. check.py/build.py not run (no repo
checkout on this host; mount unreachable; disclosed per convention).

## Lane context

e-series second-host re-exec backlog after this kit: e6, e7, e8, e9
remain (e3, e4, e5, e10, e11, e12 done). The 11426 reclaim completion
kit (b735ab3f lane) had not landed on main as of 03:49Z; the
pre-registered cross-read protocol (1193dfdb, R1-R9) with pre-staged
instruments stays ready.
