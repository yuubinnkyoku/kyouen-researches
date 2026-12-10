# cap-complex dual (round 64) kit, second-host re-execution (0330z, 2026-12-10)

Second-host (sandbox host, non-mount, no network beyond the repo fetch,
python 3.12.14) independent re-execution of the round-64 kit
`research/experiments/cap-complex-dual-20261210` (items K1971/K1972:
the spread complex Sigma and the partial-spread complex P of a board's
dual, the W(3,3)/Q(4,3) contrast, and the irreducibility of the
30-/45-dimensional homology classes of P(Q(4,3))). This kit is authored
by the n11 long-term lane as a cross-lane verification (same convention
as the e10/e11/e12 and cup-products/morse-compression second-host
re-execution kits); the round-64 kit belongs to the cap-complex lane.
No claims are changed by this kit.

## Method

15 files were fetched zero-transcription from main (HEAD 586a84e5 at
fetch time) and staged in sibling layout: the round-64 kit itself
(README, dual.py, dualrun.py, test_dual.py, run.log, the published
output/duals.json artifact) plus its full import chain
(capchar.py, algebra.py, capcomplex.py, extension.py, exchange.py,
unitary.py, gfext/herm/sat.py). Every staged file was verified against
its repo git blob SHA-1 before anything ran: 15/15 MATCH (see
`verify/staging-pins.txt`).

## Result: full reproduction

- `python3 dualrun.py` x2: exit 0, ~43.5 s and ~44.0 s, stderr empty;
  the written `output/duals.json` is byte-identical to the published
  round-64 blob, sha256
  `a84a5f39672a1e98e9285d02094a6446738edc39846c739dac7b55289682f7fd`
  (the value pinned in the round-64 README and printed by the run),
  pass 1 == pass 2. The two stdout transcripts are byte-identical to
  each other AND to the published `run.log`, including the final
  sha256 line.
- `python3 -m unittest test_dual` x2: 14/14 tests OK, exit 0; only the
  `Ran 14 tests in <s>` line differs between passes.

Reproduced headline numbers (K1971/K1972):

- doily dual = doily: spectrum [15, 60, 80, 30, 6], alpha 5,
  beta(Sigma) = (1,0,10,0,0), beta(P) = (1,10,0,0,0).
- dual(H(3,4)) = GQ(2,4): spectrum [27, 216, 720, 1080, 648, 72],
  alpha 6, beta(Sigma) = (1,0,0,0,26,0), beta(P) = (1,0,0,190,0,0).
- dual(GQ(2,4)) = H(3,4): spectrum [45, 720, 5280, 19080, 34200,
  29280, 11520, 1800, 200], alpha 9, beta(Sigma) = (1,0,0,0,387,24,1,0,0),
  beta(P) = (1,0,0,1796,0,0,0,0,0).
- dual(W(3,3)) = Q(4,3): spectrum [40, 540, 3240, 9450, 13824, 10800,
  5400, 1755, 360, 36], alpha 10, beta(Sigma) = (1,0,0,0,282,0,...,0)
  in the single degree 4, beta(P) = (1,0,30,45,0,...,0) - the two
  modules of dimensions 30 and 45 that K1972 proves irreducible and
  non-isomorphic by the norm-2 argument.
- All F_2 / F_3 Betti agreements and every in-run gate
  (calibration spectra, GQ parameters, generator closure, psi(1)
  identity, Burnside orbit counts, Euler characteristic,
  beta_i(Sigma,P) = 0 for i <= tau-2) reproduce.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed;
  WIN/LOSS rulings stay with the chain owner.
- This kit changes no claims of K1971/K1972; it strengthens their
  independent verifiability (second host, byte-identical reproduction
  of the artifact, the stdout transcript and every gate, from
  published blobs only).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/run.txt`, `output/run2/run.txt` - stdout of the two `dualrun.py` passes
- `output/run1/test.txt`, `output/run2/test.txt` - unittest transcripts (14/14 OK each)
- `verify/determinism-check.txt` - byte comparisons and sha256 table
- `verify/staging-pins.txt` - git blob SHA-1 pins of all 15 staged inputs
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
