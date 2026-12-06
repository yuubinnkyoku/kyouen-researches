# Lattice and congruence obstructions for m-ovoids of W(3,7)

Question (Q9.1): does `W(3,7)` have a 3-ovoid?  K1745/K1746 closed the spectral
and parameter routes and K1747 retracted the local-search floor.  This
experiment attacks the *arithmetic* of the cover system instead, which nobody
had done: the m-ovoid condition is linear over `Z`, so it has a Smith normal
form, p-adic images and congruence obstructions, and those are decidable.

## Setup

`N` is the 400x400 point-line incidence matrix of `W(3,7)` (`N[x][L] = 1` iff
`x` lies on the isotropic line `L`).  A point set `S` with `|S ∩ L| = m` for all
400 lines satisfies the exact integer system

    N^T 1_S = m * 1                      (P_m)

so "`m*1 ∈ im_Z(N^T)`" is *necessary* for an m-ovoid, and a failure at any prime
power is a proof of non-existence.  The transposed system `N t = m*1` is the
line side, i.e. m-covers of `W(3,7)`, i.e. (K1733 duality) m-ovoids of
`Q(4,7)`.  The two sides are genuinely different systems.

## Result 1 — arithmetic blindness (the main point)

**`m*1 ∈ im_Z(N^T)` and `m*1 ∈ im_Z(N)` for every integer m.**

Both sides carry an explicit certificate `u ∈ {-1,0,1}^400`:

| side | line/point sums | `sum(u)` | `+1` | `-1` | `0` |
|---|---|---|---|---|---|
| points | all 400 equal 1 | 50 | 125 | 75 | 200 |
| lines  | all 400 equal 1 | 50 | 125 | 75 | 200 |

`u` is constant on the 16 Singer orbits (projective order 25), so it is
described by 16 small integers; `m*u` solves (P_m) for every `m`.  The
certificate is checked in exact integer arithmetic on all 400 equations, so
this is a proof.  Note `sum(u) = 50 = q²+1`: the signed ovoid has exactly the
net weight a 1-ovoid would have, and every line carries one more `+` point than
`-` points.

**Calibration.** `m = 1` is the ovoid case, where no solution exists (m=1 and
m=7 are absent at q=7).  It passes the arithmetic test.  So the test is
*provably blind*: it cannot separate a cell with solutions (m=2) from a cell
without (m=1).  Consequence: no congruence, Smith-normal-form, lattice,
integrality or LP-integrality argument can decide Q9.1 — in either direction.

## Result 2 — the Singer lattice is saturated

The 16x16 orbit matrix `M` (`M[Λ][i] = |O_i ∩ L_Λ|`, row and column sums 8) has

    SNF(M) = diag(1,1,1,1,1,1,1,1,1, 0,0,0,0,0,0,0)

i.e. rank 9 with every invariant factor 1.  The augmented matrix `[M | 1]` has
the same SNF, so `M a = 1` is solvable over `Z` (witnesses in
`output/integral_certificates.json`), and by saturation solvability over `Z`
coincides with solvability over `Q`.  The same holds for `M^T` on the line side.
So even inside the symmetric ansatz the obstruction to an odd m is not
arithmetic.

## Result 3 — exact rank and the prime scan

* `N N^T = A_W + 8 I` and `N^T N = A_L + 8 I`, with `A_W`, `A_L` both
  `SRG(400,56,6,8)` (checked on all pairs, not sampled).
* `(A_W - 56I)(A_W - 6I)(A_W + 8I) = 0` exactly; `A_W 1 = 56*1`; `trace A_W = 0`.
  Hence the spectrum is `56^1 6^224 (-8)^175` and `rank_Q(A_W + 8I) = 225`, so
  **`rank_Q(N) = 225` exactly** (no numerical rank was trusted).
* `rank_{F_p}(N) = 225` for all **62** primes `p ≤ 293`.  So no invariant factor
  of `N` is divisible by a prime ≤ 293; in particular the 2-part is trivial and
  the mod-2 image is exactly the reduction of the integral image at 2.  Every
  mod-2 code argument is therefore no stronger than the integral one, which is
  blind.

## Result 4 — per-cell anatomy of the 12 excluded cells

For each of the 12 representatives of K1741 the orbit-quotient {0,1} system
(`nvars` variables, `m = 3`, `|S| = 150`) is considered *without* the {0,1}
condition and without the fixed-line forcing:

| cell | nvars | integer relaxation | smallest found `max|a|` |
|---|---|---|---|
| p3_00 | 144 | solvable | 4 |
| p3_01 | 140 | solvable | 1 |
| p5_02 | 80 | solvable | 1 |
| p7_03 | 106 | solvable | 4 |
| p7_04 | 64 | solvable | 4 |
| p7_05 | 58 | solvable | 4 |
| q7_211a | 106 | solvable | 4 |
| q7_211b | 106 | solvable | 4 |
| q7_22a | 64 | solvable | 4 |
| q7_22b | 64 | solvable | 4 |
| q7_4a | 58 | solvable | 4 |
| q7_4b | 58 | solvable | 4 |

All twelve are integrally solvable, so **every one of the 12 cells is empty for
a Boolean reason, not a congruence reason**.  No prime in {2,3,5,7,11,13,17,19}
produces a rank gap `rank([A|c]) > rank(A)` in any unforced cell.  The single
arithmetic inconsistency in the whole census is `p3_00` *after* the fixed-line
forcing, at `p = 2` (rank 79 -> 80) — and that cell is the one the census
already marks `trivial_fail`, so the inconsistency is the size lemma itself, not
an independent obstruction.  This corrects the parenthetical in K1610 that
credits mod 3 / mod 7 arithmetic for the exclusion.

## What this does not do

It does not decide Q9.1 and gives no bound on the number of 3-ovoids.  It
removes one family of possible proofs: everything that looks only at whether
the *linear* system is solvable — congruences mod p^k, Smith normal form,
lattice saturation, LP integrality, binary codes.  A genuinely nonlinear use of
the 0/1 condition (for instance counting {0,1} solutions with character sums
mod p) is outside its scope; but such an argument could only prove
non-existence by showing a count is non-zero mod p, which is counting again.
What remains is exactly the Boolean condition: the {0,1} points of a
175-dimensional affine space over `Q` (400 variables, 400 equations), where the
symmetry route is closed (K1610) and the spectral route is closed (K1746).

## Files

| file | role |
|---|---|
| `structure.py` | exact matrix identities, minimal polynomial, rank 225 |
| `rank_scan.py` | rank of `N` mod every prime ≤ 300 (deterministic) |
| `probe_lattice.py` | mod-2 membership of `m*1` in `im(N^T)` and `im(N)`, m=0..8 |
| `integral_certificates.py` | Singer orbit matrix, SNF, `{-1,0,1}` certificates |
| `cell_anatomy.py` | integer relaxation of the 12 quotient cells, unforced and forced |
| `verify.py` | re-checks every stored certificate in exact integer arithmetic |

`verify.py` ends with `ALL CHECKS PASS` (36 checks).  The two deterministic
outputs are byte-stable across reruns; the two solver outputs are not, but
`verify.py` re-verifies them exactly, so the solver is only used to *find*, never
to prove.

    sha256  structure.json            22c5e5bd69c5e8b9dc75f4ff4da99712b4df6a1cec53a481f0ff3e1398f0adcd
    sha256  rank_scan.json            4cb81dad4770ab423db6bdb4dfe70ae0ad565429d6659e75756c08be35a23a53
    sha256  integral_certificates.json 738b6234c190792fbfe346d8f76b443f1ce2da42f29d3f9cc0443f6c7b7106b5
    sha256  cell_anatomy.json         a5294209e5055935710f9c7cf0cc6fc4032a859027d2c67b37a0ce1e49120a8a
    sha256  probe_mod2.json           90014cc0172dea93d22090fee7b5432dca3438ddd69f1c115270e18c2787e42a

## Reproduce

```sh
python structure.py
python rank_scan.py
python probe_lattice.py
python integral_certificates.py
python cell_anatomy.py
python verify.py
```

The scripts import the geometry from
`../w37-line-side-factor-dictionary-20261205/geom.py` and the orbit-quotient
model from `../w37-quotient-exact-20261206/quotient.py`, so no geometry is
re-implemented here.
