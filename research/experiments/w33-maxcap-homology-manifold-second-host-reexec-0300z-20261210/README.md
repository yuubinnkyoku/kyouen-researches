# w33 max-cap homology-manifold kit, second-host re-execution (0300z, 2026-12-10)

Second-host (sandbox host 2, non-mount, no network beyond the repo fetch,
python 3.12.14) independent re-execution of the round-68 kit
`research/experiments/w33-maxcap-homology-manifold-20261210`
(commits 52833694 + 7253c269, items K2033/K2034). This kit is authored by
the n11 long-term lane as a cross-lane verification (same convention as the
e10/e11 second-host re-execution kits); the round-68 kit itself belongs to
the cap-complex lane. No claims are changed by this kit.

## Method

The kit was fetched zero-transcription from main b735ab3f and staged in
sibling layout. The kit's import chain pulls in seven earlier rounds, so
15 files were staged in total, each verified against its repo git blob
SHA-1 before anything ran (see `verify/staging-pins.txt`, 15/15 MATCH):

- round 68: README.md, links.py, run.py, test_links.py, output/links.json
- round 67: cohomology.py
- round 66: compression.py, output/morse-complex.json (the test Betti gate)
- round 65: morse.py
- round 64: capcomplex.py
- round 63: extension.py
- round 62: exchange.py
- round 61: gfext.py, herm.py, sat.py

## Result: full reproduction

- `python3 run.py` x2: exit 0, ~20.5 s per run, stdout byte-identical
  between runs (1,924 B) and all in-run gates passed (the script asserts
  every gate before printing).
- `python3 run.py --write` x2: the written `output/links.json` is
  byte-identical to the published round-68 blob, sha256
  `e18c678f9039d5a5d0981f8ac687afde564a12b6f16dedca25b9d1332b0f0193`
  (the value pinned in the round-68 README), and pass 1 == pass 2.
- `python3 -m unittest test_links -v` x2: 27/27 tests OK in both runs,
  exit 0; the only differing line between the two transcripts is the
  wall-clock `Ran 27 tests in <s>` line.

Reproduced headline numbers (K2033/K2034):

- `M(W(3,3))`: 39,964 faces, **0 failing links** (mod 2 homology
  6-manifold); per-size link f-vectors and Betti vectors match the
  round-68 table exactly (vertex link S^5 with f =
  (27,243,936,1728,1512,504), ..., 6-faces S^0, facets S^-1).
- `Delta(W(3,3))`: 40,054 faces, **1,030 failing links**, in sizes
  1/2/3/4 with counts 40/540/360/90 (the closure of the 90 trapped
  maximal 4-caps).
- Poincare-duality Betti test passes for `W(3,3)/M` only, fails for the
  other seven complexes.
- All eight board Betti vectors equal round 66's artifact
  (`morse-complex.json`), re-verified by the test gate on this host.

## Epistemic status

- The 11x11 empty board remains **UNKNOWN**. No verdicts consumed; WIN/LOSS
  rulings stay with the chain owner.
- This kit changes no claims of K2033/K2034; it strengthens their
  independent verifiability (second host, different sandbox, byte-identical
  reproduction of the artifact and of every gate).
- The manifold statement itself is a finite check over 39,964 links on the
  pinned complexes; no general theorem for other q is claimed by either kit.
- check.py / build.py not run (no repo checkout on this host; disclosed per
  repo convention). Mount unreachable this session.

## Files

- `output/run1/run.txt`, `output/run2/run.txt` - stdout of the two plain runs
- `output/run1/test.txt`, `output/run2/test.txt` - unittest transcripts
- `verify/determinism-check.txt` - byte comparisons and sha256 table
- `verify/staging-pins.txt` - git blob SHA-1 pins of all 15 staged inputs
- `session-log.md` - chronological session record
- `MANIFEST-sha256.txt` - sha256 pins for every file in this kit
