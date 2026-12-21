# 2026-12-10 cap-complex cup-products (round 67) second-host re-execution (0315z)

Long-term-lane repo-side scheduled session (~03:1xZ-03:2xZ), sandbox
second host, mount unreachable, immediately after the w33 (round-68)
second-host re-execution kit (60339263) in the same session.
Cross-lane independent reproduction of the cap-complex lane's round-67
kit research/experiments/cap-complex-cup-products-20261210 in its
final audited state at main b735ab3f (items K2020/K2021, last
kit-affecting commit 4225fb79): the cup-product ring that shows
M(W(3,3)) is not a wedge of spheres, plus the Bockstein section.

All 16 input files (the round-67 kit plus the rounds 61-66 import
chain already staged for the w33 re-execution, including the round-66
morse-complex.json artifact) were fetched zero-transcription and
verified against their repo git blob SHA-1: 16/16 MATCH. Executed with
python 3.12.14:

- `python3 run.py --write` x2: exit 0, ~70 s per run; written
  output/cohomology-ring.json byte-identical to the published blob
  (sha256 fceafe14..., the README pin), pass 1 == pass 2; stdout
  differs only in one wall-clock figure.
- `python3 bockstein.py --write` x2: exit 0; written
  output/bockstein.json byte-identical to the published blob (sha256
  464a855a..., the README pin), pass 1 == pass 2.
- `python3 -m unittest test_cohomology` x2 + verbose: 36/36 OK, exit 0,
  only the wall-clock summary line differs.

Reproduced headline numbers: W(3,3)/M has non-zero cup products
H^2 x H^2 -> H^4 and H^2 x H^4 -> H^6 (rank 1 each, "not a wedge of
spheres"); W(3,3)/delta H^3 x H^3 -> H^6 rank 0 of 7,921 pairs; doily,
GQ(2,4), H(3,4) show no non-zero product; Bockstein Sq^1 = 0 on all 8
complexes; all eight Betti vectors equal round 66's artifact.

Kit: research/experiments/cap-complex-cup-products-second-host-reexec-0315z-20261210/

Epistemic status: 11x11 empty board UNKNOWN. No verdicts consumed;
WIN/LOSS adjudication chain-owner only. This kit changes no claims of
K2020/K2021. check.py/build.py not run (no repo checkout; convention
disclosure). Mount unreachable.
