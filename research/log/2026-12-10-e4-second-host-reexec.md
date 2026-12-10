# e4 second-host re-execution (0350z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e4-global-neither-threshold-second-host-reexec-0350z-20261210/`.

## What was re-executed

The s11 fast lane kit `e4-global-neither-threshold-20261209`
(published 970980bc, manifest erratum a844d1b1; K1992/K1993):
the threshold theorem that turns in-window neither-freeness into
**global** neither-freeness for 9 branches, the S4 z-side local
solvability check (structural void: 566 mixed patterns, 0 obstructions),
and the z-class orbit-count upper bound ledger (95/95 known <= bound).

## How

Second host (sandbox host 2, non-mount, node v22.23.5). Zero-transcription
staging: 5/5 kit files and 7/7 pinned e3 inputs match the published git
blob SHA-1; the 7 input sha256 pins hard-coded in the published script's
S0 gate all MATCH before anything ran. Two independent executions.

## Result

- exit 0 x2, ~2.8 s each, TOTAL_BAD=0 x2, all S0-S7 in-run gates OK.
- run1 == run2 byte-identical (sha256 04ed2c05..., 11,710 B).
- Both runs byte-identical to the published run1/run2 logs on all
  11,709 published bytes; disclosed 1-byte difference: the published
  blobs omit the final 0x0A after "TOTAL_BAD=0" that raw stdout emits.
  This kit's logs keep the raw capture.
- Reproduced: PASS 9 branches (pos(37,1), pos(409,13), pos(1018,101),
  neg(33973,17876), pos(21865,3074), neg(2137,1220), neg(46804,28013),
  pos(5849,233), pos(8753,850)), T4'-inverse counterexamples 9,
  OPEN 86, mixed 566 / obstruction 0.

## Epistemic status

No claims changed. The threshold theorem and S4 lemma are paper-proved
(K1992 canonical); the machine run is reinforcement. The PASS-9 global
conclusion composes the theorem with K1979's in-window enumeration,
whose completeness rests on K1979's iter==est ledger. **11x11 remains
UNKNOWN**; verdicts not consumed. check.py/build.py not run (no repo
checkout on this host; mount unreachable; disclosed per convention).

## Lane context

e-series second-host re-exec backlog after this kit: e5, e6, e7, e8, e9
remain (e3, e10, e11, e12 done by parallel sessions / this lane).
The 11426 reclaim completion kit (b735ab3f lane) had not landed on main
as of 03:42Z; the pre-registered cross-read protocol (1193dfdb, R1-R9)
with pre-staged instruments stays ready.
