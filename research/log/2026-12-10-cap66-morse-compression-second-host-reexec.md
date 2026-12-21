# 2026-12-10 n11: round-66 Morse compression second-host re-execution (0330z)

Cross-lane verification by the n11 long-lane repo-side session (same
session window as the 0255z addendum and the 0305z 0200z-checker
re-exec; the b735ab3f reclaim completion kit, expected ~04:10-04:30Z,
had not landed at 03:15Z, so the wait window went to the standing
second-host re-execution convention).

The newest un-re-executed s11 kit,
research/experiments/cap-complex-morse-compression-20261210 (round 66:
Morse compression of the four cap complexes, exact integral homology of
the compressed Morse complex), was reproduced on this host from
published blobs only:

- Dependency closure traced and staged byte-exact (12 files, import
  chain round 66 -> 65 morse.py -> 62 capcomplex.py -> cap-layer-
  extension extension.py -> cap-exchange-rigidity exchange.py ->
  h34-saturation {gfext,herm,sat}.py, plus round 65's artifact
  morse.json read by run.py). Zero-transcription batch fetch
  (pad-forced tool-result save, byte-exact jq extraction); the
  published artifact pinned FIRST against the README pin
  (d2dc4909... MATCH) before any execution.
- `python run.py --write` twice: exit 0 both (~44s each on this host,
  Python 3.12.14), all gates passed both runs, and the regenerated
  artifact is byte-identical across runs AND to the published
  artifact (run1 == run2 == published, d2dc4909...).
- `python -m unittest test_compression` twice: Ran 35 tests, OK,
  exit 0, both.

Reproduced exactly: critical vectors on all eight complexes, Betti
numbers over Z (equal to round 62's F_2 numbers digit for digit),
beta(F_p) = beta_Z for p in {2,3,5,7,11} on all eight (no p-torsion
detected at the tested primes; primes outside the set remain
unexcluded per the round-66 honest-limits note), Euler identities.

Published as
research/experiments/cap-complex-morse-compression-second-host-reexec-0330z-20261210/
(21 files + MANIFEST; the 12-file closure re-published byte-exact in
input/ so the kit is self-contained). s11 claims unchanged; this is
independent-verification strengthening only. The remaining three
cap-complex kits (cup-products, dual, morse) are further re-exec
candidates for the next sessions.

Epistemic status: 11x11 empty board UNKNOWN. Verdicts NOT consumed;
WIN/LOSS adjudication chain-owner only. check.py/build.py not run (no
repo checkout; convention disclosure). Mount unreachable (scheduled
task).
