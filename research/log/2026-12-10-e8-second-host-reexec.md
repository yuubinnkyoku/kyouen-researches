# e8 second-host re-execution (0410z, 2026-12-10, n11 long-term lane)

Companion log for the kit
`research/experiments/e8-sharpened-hardneither-second-host-reexec-0410z-20261210/`.

## What was re-executed

The s11 fast lane kit `e8-sharpened-hardneither-20261209` (published
3bd1d042; K2012/K2013): Lemma J (blocked-side cap) and the
F/F'/F'' hard-neither criteria hierarchy, Proposition G'' and
Corollary I, the sharpened all-hard census (40 branches under F''),
and the K1994 Corollary E soft-classification erratum.

## How

Second host (sandbox host 2, non-mount, node v22.23.5).
Zero-transcription staging: 5/5 kit files match the published git blob
SHA-1; MANIFEST pins re-verified. Dependencies (7 pinned e3 files,
e4.log, e7.log) are the same git-blob-verified bytes used for the
earlier re-execs; the script's S0 gate re-verified all 9 pins in-run on
each execution and parsed e7.log S9/S10 rows (95/95, allHard=21,
gList=21, accidental=0).

## Result

- exit 0 x2, ~6.3 s each, TOTAL_BAD=0 x2, all S0-S11 gates OK, stderr
  empty.
- run1 == run2 == published run1 == published run2, all byte-identical
  (sha256 3b695da5..., 29,429 B).
- Reproduced: hard-neither F 16,646 / F' 26,422 / F'' 39,390 (MIXED
  44,254); all-hard branches F 21 / F' 21 / F'' 40 (19 new beyond F);
  realized hard-neither 2/2/2 (window-confirmed neither orbits);
  Corollary I violations 0 (2,216 PURE-class points, refined 0,
  lone-soft-2-unit cap-open PURE+1 692 / PURE-1 692); Proposition G
  under F' 21/21, failures 0, accidental 0.

## Epistemic status

No claims changed. Lemma J / Proposition G'' / Corollary I are
paper-proved (K2012 canonical); the machine run is reinforcement.
All-hard branches are reductions, not proofs of global
neither-freeness. **11x11 remains UNKNOWN**; verdicts not consumed.
check.py/build.py not run (no repo checkout on this host; mount
unreachable; disclosed per convention).

## Lane context

e-series second-host re-exec backlog after this kit: e9 remains (last
item). The 11426 reclaim completion kit (b735ab3f lane) had not landed
on main as of 04:07Z; the pre-registered cross-read protocol (1193dfdb,
R1-R9) with pre-staged instruments stays ready.
