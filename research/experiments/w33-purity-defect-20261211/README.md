# Round 80: the purity defect of the cap complex

`Δ` contains `M`, and on the three single-size trapping boards they differ in exactly one
dimension: `Δ` is `M` with `n` extra cells glued on, where the extra cells are the maximal
caps that are not maximum. The relative chain complex is then `Z^n` in that one degree with
zero differentials, so the long exact sequence of the pair

    H_k(M) -> H_k(Δ) -> Z^n -> H_{k-1}(M) -> H_{k-1}(Δ) -> 0

gives the rank formula that the corpus had been missing (K1899 Theorem B stops one degree
below it):

    rank H_k(Δ) = n - b_{k-1}(M) + b_{k-1}(Δ)

Hence 89 = 90 - 1 (W(3,3)), 26 = 216 - 190 (GQ(2,4)), 10 = 20 - 10 (doily). The theorem is
proved, not fitted: the numbers come from round 78's Smith normal form, recomputed here.

- `defect.py` — face arithmetic, the profile, the gates, and `predicted_rank`.
- `run.py` — the four boards plus five controls; writes `output/defect.json`
  (sha256 `b154cb53a1fb8aea04d2e369ec6698130f1bb4d92be3d56d64820571f25dce1f`, byte-identical
  over two runs).
- `test_defect.py` — 16 tests. The controls are the substance: `rp2_vs_skeleton` satisfies the
  rank formula while carrying `Z/2`, and `two_degree_defect` is a four-vertex complex on which
  the formula's hypothesis fails and the naive answer is wrong.

`H(3,4)` traps caps in four sizes, so its defect spans four degrees and the formula does not
apply; that is recorded as the hypothesis' boundary rather than patched.

Reproduce: `uv run --locked python run.py`, then
`uv run --locked python -m unittest discover -s . -p 'test_*.py'`.
