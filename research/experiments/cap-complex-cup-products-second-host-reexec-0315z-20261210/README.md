# cap-complex cup-products (round 67) kit, second-host re-execution (0315z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
python 3.12.14) independent re-execution of the round-67 kit
`research/experiments/cap-complex-cup-products-20261210` in its final
audited state at main b735ab3f (items K2020/K2021, last kit-affecting
commit 4225fb79). This kit is authored by the n11 long-term lane as a
cross-lane verification (same convention as the e10/e11 and w33
second-host re-execution kits); the round-67 kit belongs to the
cap-complex lane. No claims are changed by this kit.

## Method

16 files were fetched zero-transcription from main b735ab3f and staged
in sibling layout: the round-67 kit itself (README, bockstein.py,
cohomology.py, run.py, test_cohomology.py, both published artifacts)
plus its import chain (round-66 compression.py and the
morse-complex.json artifact, round-65 morse.py, capcomplex.py,
extension.py, exchange.py, gfext/herm/sat.py). Every staged file was
verified against its repo git blob SHA-1 before anything ran:
16/16 MATCH (see `verify/staging-pins.txt`).

## Result: full reproduction

- `python3 run.py --write` x2: exit 0, ~70 s per run; the written
  `output/cohomology-ring.json` is byte-identical to the published
  round-67 blob, sha256
  `fceafe1458be282a4d95fd7e3d2146eed3108db448acd2084d0bca7dd3494be9`
  (the value pinned in the round-67 README), pass 1 == pass 2. The two
  stdout transcripts differ only in one wall-clock figure (1.2s vs
  1.3s on the H(3,4)/delta line).
- `python3 bockstein.py --write` x2: exit 0, ~10 s per run; the written
  `output/bockstein.json` is byte-identical to the published blob,
  sha256 `464a855a154fa5d2c71b6b8f7cb5a62eb8b28a8cea8ef20066cb0215dccfba6e`
  (the README pin), pass 1 == pass 2; stdout differs only in the
  wall-clock line (6s vs 5s).
- `python3 -m unittest test_cohomology` x2 (+ one verbose run): 36/36
  tests OK, exit 0; only the `Ran 36 tests in <s>` line differs.

Reproduced headline numbers (K2020/K2021, post-audit state):

- `W(3,3)/M`: `H^2 x H^2 -> H^4` rank 1 (1 pair, non-zero) and
  `H^2 x H^4 -> H^6` rank 1 (1 pair, non-zero) - **not a wedge of
  spheres**; live=2 nonzero=2.
- `W(3,3)/delta`: `H^3 x H^3 -> H^6` rank 0 of 7,921 pairs - consistent
  with a wedge.
- doily, GQ(2,4), H(3,4) (both delta and M): no non-zero product.
- Bockstein `Sq^1` is zero on all 8 complexes (classes 10/10/26/190/
  91/3/412/1796, bockstein_nonzero=0 everywhere).
- All eight Betti vectors equal round 66's artifact (in-run gate).

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner.
- This kit changes no claims of K2020/K2021; it strengthens their
  independent verifiability (second host, byte-identical reproduction of
  both artifacts and every gate, in the state that survived the lane's
  own audit rounds 42ddf1bc/7fcc18f1/4225fb79).
- check.py / build.py not run (no repo checkout on this host; disclosed
  per repo convention). Mount unreachable this session.

## Files

- `output/run1/run.txt`, `output/run2/run.txt` - stdout of the two `run.py --write` passes
- `output/run1/bockstein.txt`, `output/run2/bockstein.txt` - stdout of the two `bockstein.py --write` passes
- `output/run1/test.txt`, `output/run2/test.txt` - unittest transcripts (plain)
- `output/test-verbose.txt` - unittest verbose transcript (36/36 ok)
- `verify/determinism-check.txt` - byte comparisons and sha256 table
- `verify/staging-pins.txt` - git blob SHA-1 pins of all 16 staged inputs
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
