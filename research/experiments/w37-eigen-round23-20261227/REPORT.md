# Round23 eigen/lattice report: spectral reformulation and the B-pseudo split of E_{-8}

Scope: scratch-only exploration; no tracked edits, no commits, no new cover claimed or found.
Canonical geometry: `research/experiments/w37-quotient-exact-20261206/quotient.py::geometry(7)`
(sorted points, `sorted(L)` lines), identical to round21 `common.get_geom()`.
Known 10080 masks: tracked
`research/experiments/w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json["mask_hex"]`,
bit `i` = line `i` in that canonical ordering (same convention as its `analyze_orbits.py`).

## 1. Exact spectral / incidence reformulation (all verified)

Let `N` be the 400x400 point-by-line 0/1 incidence matrix (rows points, cols lines).
Each point lies on 8 lines and each line has 8 points. Two distinct lines meet in 0 or 1 point, hence

```
N^T N = 8 I + H ,        H = line-intersection adjacency matrix (0/1, zero diagonal).
```

`scripts` 01 constructs `H` directly as intersection adjacency and verifies exactly:
- row sum 56; zero diagonal; entries 0/1;
- `H^2 = 48 I + 8 J - 2 H`, i.e. srg(400,56,6,8), equivalently `(H-6I)(H-56I) = 8(J-I-H)`;
  sampled rows confirm adjacent common neighbours = 6 (616 checks), nonadjacent = 8 (3773 checks);
- real/integer-checked spectrum of `H`: `56^1, 6^224, (-8)^175`;
  this follows from `H^2+2H-48I = 8J`: on `1` eigenvalue56, on `1^perp` the two roots 6 and -8;
- `A := H+8I = N^T N` is integer PSD, spectrum `64^1, 14^224, 0^175`, rank 225, nullity 175;
  exact integer identities `A(A-14I)(A-64I)=0`, `P=(H-6I)(H-56I)=896 * Proj_{E_{-8}}`, `P^2=896P`;
- `rank(N)=225` (singular values squared `64^1, 14^224`).

For a 100-line mask `s in {0,1}^400`, put `w = 4s - 1`. Then
`||w||^2 = 16*100 - 8*100 + 400 = 1200`, `sum_i w_i = 0`, entries are `3` on `S`, `-1` outside.
Let `l_p = (N s)_p = sum_{l ni p} s_l` be the point load, `e(S)=sum_p C(l_p,2)`.
Since every line has 8 points, `sum_p l_p = 8*100 = 800`, and
`e(S) = (sum l_p^2 - 800)/2`. Hence `E := sum_p (l_p-2)^2 = sum l_p^2 - 1600 = 2e(S)-800 >= 0`.

Moreover

```
N w = 4 N s - N 1 = 4(l - 2*1),        ||N w||^2 = 16 E.
```

Because `sum w_i=0`, `w` is orthogonal to the E_56 line. Decompose `w = w_6 + w_{-8}` in the
orthogonal eigenspaces `E_6` (dim224) and `E_{-8}` (dim175). Then exactly

```
w^T A w = w^T(H+8I)w = 14 ||w_6||^2 + 0*||w_{-8}||^2 = 16 E,
so                     E = (7/8) ||w_6||^2 = 2e(S)-800 >= 0.
```

Consequently the following are equivalent:
1. `S` is a line-side 2-cover: `l_p = 2` for all 400 points, i.e. `N s = 2*1`;
2. `E=0`, i.e. `e(S)=400` and `sum_p C(l_p,2)=400` (Hoffman/line-incidence lower bound attained);
3. `N w = 0`;
4. `A w = 0`;
5. `H w = -8 w`, i.e. `w in E_{-8}`.

So 2-covers are **exactly** the vectors `w` with entries in `{-1,3}`, norm^2 1200, `sum w=0`,
lying in `E_{-8}=ker(H+8I)`. Conversely an integer `w in ker(A)` with all entries `-1 mod 4`
gives `s=(w+1)/4 in Z^400` and `Ns=2*1`; if additionally entries are `{-1,3}` then `s in {0,1}`
is a 2-cover. (If one only assumes `w in ker(A)` and `w ≡ -1 mod 4`, `s` may be a nonbinary integer
solution of `Ns=2*1`; the norm/box condition is what makes it a cover. Equivalently
`||w||^2=1200` plus entries `-1 mod4` and coordinates in `{-1,3}`.)

## 2. All tracked known 10080 masks verified exactly

For each of the 10080 distinct tracked masks (`S_known.npy`, 10080x400 int8):
- 100 selected lines, every point load exactly 2;
- `N w = 0` exactly, `H w = -8 w` exactly (int64 equality, no tolerance);
- entries in `{-1,3}`, `||w||^2=1200`, `sum w=0`;
- pairwise sample check: `w_S . w_T = 16 |S cap T| - 400` (diagonal 1200; 30000 deterministic
  random pairs plus all pairs with S[0], exact). The full 10080x10080 Gram was not stored.

## 3. Integral lattice and modular invariants

`L := E_{-8} ∩ Z^400 = ker_Z(A) = ker_Z(N)` as lattices, because `w^T N^T N w = ||N w||^2`.
`ker_Z(N)` is saturated (primitive) in `Z^400`: if `k x in ker_Z(N)` for `k !=0`, then
`N x=0`. It has rank 175. Every known difference lies in `L`:
`w_S - w_T = 4(s_S - s_T)`, and `N(s_S-s_T)=N s_S-N s_T=2*1-2*1=0`.

Modular ranks (independent Gaussian elimination over F_p, script 02; saved JSON):

| p | rank(N) | nullity(N) | rank(A=N^T N) | nullity(A) | rank(R) known differences accepted mod p |
|---|---|---|---|---|---|
| 2 | 225 | 175 | **50** | **350** | 91 |
| 3 | 225 | 175 | 225 | 175 | 91 |
| 5 | 225 | 175 | 225 | 175 | 91 |
| 7 | 225 | 175 | **141** | **259** | 91 |
| 11,13,17,19 | 225 | 175 | 225 | 175 | 91 |

Here `R = S_known - S_known[0]` (10080x400 integer differences). Remarks:
- `rank_Fp(N)=225` for every tested prime, so no tested prime divides any nonzero Smith invariant
  of `N`; we did **not** compute the full Smith normal form of `N` or `A`.
- For an integer matrix `A` of rational rank 225, the SNF has 225 nonzero invariant factors and
  175 zero ones. `rank_Fp(A)=50` at p=2 means `a_2=225-50=175` of the nonzero invariant factors are
  divisible by 2; at p=7, `a_7=225-141=84` are divisible by 7. This describes the 2- and 7-primary
  SNF counts but not their valuations; full SNF/Howell basis remains open follow-up.
  Note `L mod p` always has dimension 175 (kernel of a saturated sublattice), while
  `ker(A mod p)` has dimension `175+a_p`; e.g. at p=2 the mod-2 kernel is 350-dimensional,
  far larger than the reduction of the integer lattice.
- Mod 2, `w = 4s-1 ≡ 1` (all-ones), explaining rank(W mod2)=1.

## 4. New structural finding: pseudo-involution B splits E_{-8} as 91 + 84

Use the tracked explicit pseudo-involution matrix
`B = [0,0,6,0, 0,0,0,6, 1,0,0,0, 0,1,0,0]` (round17 `centralizer.py`/`orbits.py`, row-major action
`Q.apply`). Script 03 verifies:
- `B` is an involution on points and lines; point action has **0 fixed points** (200 transpositions),
  line action has **8 fixed lines and 196 transpositions**;
- with `PB` the induced 400x400 line permutation matrix and `PP` the point one:
  `PB^2=I`, `PP^2=I`, `PP N = N PB`, and `PB H = H PB`;
- all 10080 known `W` are B-invariant: `W PB = W` exactly.

Since `B` is an orthogonal involution commuting with `H`, it preserves `E_{-8}` and splits it
orthogonally into its `(+1)`- and `(-1)`-eigenspaces:

```
E_{-8} = E_+ ⊕ E_- ,      dim E_+ = 91 ,    dim E_- = 84   (91+84=175).
```

Computed by restricting `PB` to an orthonormal basis of `E_{-8}` (eigenvalues numerically ±1;
dimensions stable). Singular-value ranks of the known orbit:
- `rank(W_known) = 91` (nonzero singular values down to 158.39; next/largest = `2.0e-12`);
- `rank(s_known - s_0) = 91`;
- coefficients of known W in an eigenbasis of E have rank 91;
- projection of every known W onto `E_-` is zero to `1.5e-14`;
- projection onto `E_+` has rank 91 = dim E_+.

Together with mod-p rank 91 and the real SVD gap: the Q-span of the known 10080 masks
(equivalently of their W-vectors or their differences) is **exactly E_+**, the 91-dimensional
B-fixed subspace. The known Sp-orbit does not just span a random 91-dimensional subspace: it
spans the whole B-fixed half of the 175-dimensional eigenspace. The remaining 84-dimensional
B-anti-invariant half `E_-` is completely unseen by the known census. (No group-theoretic claim
that E_+ is an Sp-submodule is made; B alone gives the invariant orthogonal splitting.)

## 5. Consequences for a new (non-known) 2-cover; concrete reduced formulation

Let `s` be any 2-cover, `w=4s-1`, and let `e := s - B s = (w - B w)/4`. Then:
- `e` has entries `+1` on one line of a B-pair and `-1` on its mate, `0` on unchanged pairs and on
  the 8 fixed lines; in particular `e ∈ {-1,0,1}^400`, `B e = -e`;
- `N e = N s - N B s = 2*1 - 2*1 = 0`, so `e ∈ L ∩ E_-`;
- writing `k = #{B-line-pairs {i,B i} : s_i + s_{B i}=1}` (mixed pairs), `k = ||e||^2 / 2`, and
  `e=0` iff `s` is B-invariant.
- Define `w_+ := (w+B w)/2 = 2(s+B s)-1`, `w_- := (w-B w)/2 = 2e`. Then
  `w = w_+ + 2e` is the orthogonal B-eigenvector decomposition.
- `w_+ ∈ L ∩ E_+`, is integer, and its values are: `3` on fixed selected lines and on pairs with
  both lines selected; `-1` on fixed unselected lines and on pairs with neither selected; `+1` on
  every line of a mixed pair. Thus exactly `2k` coordinates of `w_+` equal `+1`, and
  `||w_+||^2 = 1200 - 8k`, `||2e||^2 = 8k`, `w_+ · e = 0`.
- Conversely any such pair `(e,w_+)` with `e ∈ L∩E_-`, `w_+ ∈ L∩E_+` and the matching entry
  pattern yields a 2-cover `s`; `s=(w_++2e+1)/4`.

By the tracked complete B-fixed census K3446 (10080 B-fixed covers = known orbit), any cover
outside the known orbit has `e != 0`, hence necessarily has a nonzero component in the
84-dimensional `E_-`. Conversely every new cover must satisfy this; a B-fixed candidate would
already be among the known 10080.

Reduced necessary-condition search space: `e` is determined by 196 ternary variables `x_P ∈ {-1,0,1}`
(one per B-pair of lines, `e_i=x_P`, `e_{B i}=-x_P`), subject to 400 point equations `N e=0`
(equivalent to 200 equations, one per B-pair of points, since B has no fixed points and `PP N=N PB`
makes the other 200 negatives). This is a 196-variable signed kernel problem inside the
84-dimensional lattice `L_- := L∩E_-`; it is strictly smaller than the original 400-binary cover
problem, though we did **not** enumerate it. The known differences `s_i-s_0` all have `x=0`.

## 6. Status / limitations / next steps

- Verified: exact srg/eigen/incidence reformulation; all 10080 tracked masks satisfy `Hw=-8w`,
  `Nw=0`, norm 1200, sum 0 exactly; already known covers all 2-covers.
- New verified structural fact: `E_{-8} = E_+^{(B)} ⊕ E_-^{(B)}`, dimensions **91 + 84**, and the
  known 10080 W span exactly the 91-dimensional B-fixed part; 84 dimensions are unscanned.
- No new cover was constructed or found; no nonexistence proof is claimed. In particular we did
  not rule out nonzero `e ∈ L∩E_-` with ternary entries, and did not run a CP-SAT/LLL search on
  the 196-variable reduced system.
- Not computed: full SNF of `A` or `N`; explicit saturated Z-basis/Howell basis of `L`, `L_+`,
  `L_-`; shortest-vector/minimum-support analysis of `L_-`; p-adic higher valuations beyond mod p.
- Recommended follow-up: compute a saturated integer basis of the 84-dimensional `L_-` (kernel of
  the 200x196 signed incidence matrix), run LLL/short-vector and support-bounded enumeration for
  `e ∈ {-1,0,1}^{196}` (`k ≤ 100`), then test the pattern condition for `w_+ ∈ L∩E_+`; alternatively
  add B-skew variables to CP-SAT. Also inspect whether `E_+` is an Sp(4,7)-submodule and what its
  rational structure is; the 91/84 split may reflect a reducibility of the 175-dimensional module.

## Files
- `01_spectral_verify.py`, `out/01_spectral.json`, `out/H.npy`, `out/N.npy`, `out/S_known.npy`
- `02_modp_ranks.py`, `out/02_modp_ranks.json`, `out/nullA_mod2_basis.npy`, `out/nullN_mod2_basis.npy`
- `03_B_eigenspace_rank.py`, `out/03_B_eigenspace.json`, `out/Qplus.npy`, `out/Qminus.npy`,
  `out/line_perm_B.npy`
- `results.json` compact machine-readable summary.
