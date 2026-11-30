# Independent LP / GF(2) attack on "no 0/1 solution of N x = 3*1 for W(3,7)"

**Verdict: NOT DECIDED.** The GF(2) affine solution space of `N x = 1 (mod 2)` has dimension
**175**, so the parity route cannot be enumerated (2^175 ≈ 5.7e52), and every LP relaxation in
sight is *strictly* feasible, so no plain LP/cutting-plane argument can refute feasibility.

Everything below is reproduced by the scripts in this directory (numpy/scipy + HiGHS, Python 3.12).

## 1. Board

`board.py` builds W(3,7): points = 1-dim subspaces of F_7^4 with
`B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod 7`; lines = totally isotropic 2-subspaces.

Verified (all assertions are exact integer checks):

| check | result |
|---|---|
| points / lines | 400 / 400 |
| points per line, lines per point | 8, 8 |
| each line is an 8-set | yes |
| collinear pairs, each on exactly one line | 11200 (= 400·56/2) |
| collinearity graph | SRG(400,56,6,8) (verified `A² = 56I + 6A + 8(J−I−A)`) |
| `N N^T` | `8I + A` |
| `N · 1` | `8 · 1` |
| `N` sha256 | `5ef1a1dd…d5e7cc` |

So `N` is the 400×400 point/line incidence matrix, and `|S| = 150` for any solution
(since `8·|S| = Σ_L (N x)_L = 3·400 = 1200`).

## 2. Exact ranks — the key structural fact

`rank(N) = 225` over GF(p) for p = 2, 1000003, 998244353, 2147483647. Since rank mod p ≤ rank
over Q, **rank_Q(N) = 225** and `ker_Q(N)` has dimension **175**.

This is consistent with the spectral picture: `M = N N^T = 8I + A` where `A` is the symplectic
graph SRG(400,56,6,8) with eigenvalues 56, 6 (mult. 224), −8 (mult. 175); hence
`M` has eigenvalues 64, 14, 0 (mult. 175) and nullity 175, so `rank N = 400 − 175 = 225`.

## 3. GF(2) route (step 4 of the brief)

`N x = 1 (mod 2)` is **consistent**: `rank_2(N) = 225 = rank_2([N | 1])`, and an explicit
particular solution of weight 56 plus 175 explicit nullspace basis vectors are stored (hex +
sha256) in `certificate.json` and re-verified bit-exactly there.

* **gf2_rank = 225**
* **gf2_affine_dimension = 400 − 225 = 175**

Consequences.

* Enumeration needs 2^175 candidates — not done, and not doable.
* Notably `rank_2(N) = rank_Q(N) = 225`, so the mod-2 relaxation is *exactly* the mod-2
  reduction of the rational affine hull: **the parity route adds no information beyond the LP
  equality system.** There is also no GF(2) infeasibility certificate of the familiar shape
  (a `w` with `w^T N = 0`, `w · 1 = 1`), because consistency holds: the only trivial obstruction
  `1^T N = 8·1^T` gives `w·1 = 0` for every left-null `w`, and `1·1 = 400` is even.

## 4. LP relaxation (step 2)

`min 0 s.t. N x = 3·1, 0 ≤ x ≤ 1` → **HiGHS status 0 (feasible/optimal)**, as expected.

The point `x* = (3/8)·1` is feasible **exactly, without floating point**: `N·1 = 8·1` ⟹
`N·(3/8)·1 = 3·1`, and `0 < 3/8 < 1`. It is in the *interior* of the box, so:

* the LP feasible region is a polytope of dimension 175 (not a single point);
* **LP infeasibility is impossible** — no amount of *valid* cutting can make this LP infeasible
  while `x*` remains, and `x*` would have to be cut too.

Random-objective vertices are heavily fractional: 225 of the 400 coordinates are strictly
between 0 and 1 (127 at 0, 48 at 1 in the trials run). The relaxation is nowhere near integral.

Moment functional (step 5): `min Σ_L (Σ_{p∈L} x_p − 3)² = 0`, attained at every feasible point,
in particular at `x*`. It is useless as a separator for this polytope.

## 5. Cutting planes (step 3)

Families considered, all *derivable* and hence safe:

1. line equalities `Σ_{p∈L} x_p = 3` — already present;
2. point-star identities `8x_p + Σ_{q ~ p} x_q = 24` — linear combinations of (1), no new cut;
3. mod-k Chvátal–Gomory cuts from line subsets `T`: with `a_p = #{lines of T through p}`,
   `Σ_p a_p x_p = 3|T|` and for `x ∈ {0,1}^400`,
   `Σ_p (a_p mod k) x_p ≤ S − ((S − 3|T|) mod k)`, `S = Σ_p (a_p mod k)`.

420 multipliers were tested (all 400 single lines, 8-line stars through selected points, sampled
line pairs; k = 2, 3): **0 violated at `x*`**. There is a clean reason, which is a small lemma
worth recording: at `x*` the left-hand side equals `3S/8`, while the right-hand side is at least
`S − (k−1)`; and `3S/8 ≤ S − (k−1)` whenever `S ≥ 8(k−1)/5`. So this whole family provably never
separates the uniform point. Any cut family that would decide the problem must cut `(3/8)·1`,
i.e. it must genuinely use integrality in a way that excludes the interior point.

"Odd hole"/parity cuts: by §3 the parity information is already fully contained in the rational
affine hull, so no parity cut can help either.

## 6. Complete decision attempts

| attempt | budget | outcome |
|---|---|---|
| MIP, `N x = 3·1`, x binary (HiGHS branch & bound) | 120 s | time limit, **no incumbent, no dual bound** |
| MIP + symmetry break `x_{p0} = 1` (valid: Sp(4,7) transitive on points) | 90 s | time limit, no incumbent, no dual bound |
| simulated annealing over 150-subsets | 33 s, 3 restarts | no exact 3-ovoid; best `Σ_L |Σ_{p∈L}x_p − 3| = 82` |

Neither MIP run produced a bound, so they give no information either way; the failure to find a
3-ovoid is not evidence of non-existence. `enumeration_done = false`, `solutions_checked = 0`.

## 7. Necessary conditions derived (for future work)

If `x ∈ {0,1}^400` solves `N x = 3·1`, then `z := 8x − 3·1` satisfies `N z = 0` **exactly**,
`z_p ∈ {−3, +5}`, with exactly 150 entries equal to +5. Consequently

* every `p ∈ S` has exactly **16** collinear partners in `S` (its 8 lines each contribute 2);
* `S` spans exactly **1200** collinear pairs.

Both numbers check out against the design's parameters, so the usual eigenvector/integrality
obstruction for m-ovoids is **vacuous** here (the relevant multiplicity 175 is an integer and
the derived counts are consistent). There is no easy counting contradiction.

## 8. Honest conclusion

* **GF(2) affine dimension: 175** (rank 225, consistent).
* **Enumeration: not completed** — 2^175 candidates.
* **Infeasibility: not proved.** `proved_infeasible = false`, `certificate = null`.

What would settle it: (a) a complete separation oracle for a cut family that separates
`x* = (3/8)·1`; (b) an exhaustive search reduced by the Sp(4,7)-action (e.g. partition by the
stabiliser of a point and a line, then exact cover search); (c) a long branch-and-bound budget
with a better formulation; or (d) a structural theorem on m-ovoids of W(3,q), q odd, at m = 3.

## Files

| file | purpose |
|---|---|
| `board.py` | builds W(3,7) and runs the verification suite |
| `probe.py` | ranks, GF(2) affine space, LP, CG-cut probe, MIP → `probe_log.json` |
| `certificate.py` | independent re-verification of every certified claim → `certificate.json` |
| `local_search.py` | annealing search for an actual 3-ovoid → `local_search.json` |
| `mip_fixed.py` | symmetry-broken MIP attempt → `mip_fixed.json` |
| `result.json` | machine-readable summary |
