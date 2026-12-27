# round35 — F7 fingerprints of the 30 round34 c52 covers, and exact index/SNF of `L_ex ⊂ K_Z`

Task: `task-165` (round35 algebra follow-up to K3555/K3560). Scratch only; no tracked edits,
no commits. All tracked inputs were read read-only. Evidence: machine-readable
[`results/c52_f7_fingerprints.json`](results/c52_f7_fingerprints.json) and
[`results/index_snf_certificate.json`](results/index_snf_certificate.json).

## Bottom line

1. **F7 fingerprints (K3560 definition).** The 30 tracked round34 candidates are all valid
   distinct 100-line 2-covers. Their 35-coordinate F7 fingerprints `F(C)=D·1_C mod7` are
   **30/30 pairwise distinct**, with **0** hits in literal `known10080`, **0** hits in
   orbit39000 (38,996 distinct fingerprints), and **0** hits in the three K3550 fingerprints.
   Their `w25·1_C mod7` values have histogram `{0:6,1:7,2:3,3:1,4:4,5:4,6:5}`.
2. **Exact index and SNF.** For `L_ex = row_Z(1_U-1_V)` over all 1176 tracked spreads and
   `K_Z = ker_Z(N)` (saturated rank 175, K3430/K3555):
   **`[K_Z : L_ex] = 7^35 = 378818692265664781682717625943` exactly**, with no other prime
   dividing the index. The nonzero Smith invariant factors of the 1175×400 spread-difference
   generator matrix `R` are **`1` (140 times) and `7` (35 times)** (plus 225 zeros). Equivalently
   **`K_Z/L_ex ≅ (Z/7)^35`**, and in particular `7·K_Z ⊆ L_ex`. The round33 lower bound
   `7^35 | [K_Z:L_ex]` is therefore sharp.

---

## Part 1 — F7 35-coordinate fingerprints for the 30 new known-orbit c52 covers

### Inputs and definitions

- `research/experiments/w37-f7-module-round34-20261227/results/bases_f7.npz`:
  `D_dual_complement` (35×400 over F7), `w25` (400, support 25).
- `research/experiments/w37-orbit-exit-round34-20261227/c52_outside_candidates.json`:
  30 candidates with `U_hex` / `U_mask`.
- Literal known10080: `w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`.
- Orbit39000 occurrences: `w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv`.
- K3550 A1–A3 literal masks: the three hex strings used in round34's `01_dual_fingerprints.py`.
- `N.npy` from `w37-bminus-round24-20261227/out/` for an independent cover-load check.

For a 0/1 line mask `C`, `F(C) = D_dual_complement · 1_C mod 7 ∈ F7^35`, and
`w25(C) = w25 · 1_C mod 7`. All arithmetic is exact integer dot products reduced mod 7.

### Validation

- All 30 `U_mask` decimal strings equal `int(U_hex,16)`; each has 100 bits; the 30 masks are
  pairwise distinct; each satisfies `loads = 1_C N^T = 2` at all 400 points. (The tracked
  candidate check flags `not_in_sampled_orbit` / `not_in_literal` are also true.)
- Reproduced tracked round34 values exactly: literal10080 fingerprints are 10,080 distinct;
  orbit39000 rows give 38,996 distinct fingerprints (= 38,996 distinct orbit masks);
  K3550 gives the three saved fingerprints; `w25` histograms over literal/orbit match
  `dual_fingerprints.json`.

### New results

| set | rows/occurrences | distinct F7^35 fingerprints |
|---|---:|---:|
| round34 c52 candidates | 30 | **30** |
| literal known10080 | 10,080 | 10,080 |
| orbit39000 occurrences | 39,000 | 38,996 |
| K3550 A1–A3 | 3 | 3 |

- Candidate fingerprints intersecting literal-known fingerprints: **0**.
- Candidate fingerprints intersecting orbit39000 fingerprints: **0**.
- Candidate fingerprints intersecting K3550 fingerprints: **0**.
- Candidate masks themselves intersecting literal/orbit mask sets: **0 / 0**.
- Known∪orbit distinct fingerprints: 49,069; plus K3550: 49,072. The 30 candidates are
  additional distinct sampled fingerprints.
- `w25` values on the 30 candidates:
  `[6,0,6,4,5,4,2,0,6,1,5,1,5,0,3,1,4,0,1,0,2,1,2,1,6,1,0,5,6,4]`,
  histogram `{0:6,1:7,2:3,3:1,4:4,5:4,6:5}`; all seven F7 values occur.
  Literal histogram `{0:1420,1:1492,2:1423,3:1423,4:1492,5:1420,6:1410}`;
  orbit hist `{0:5468,1:5691,2:5717,3:5521,4:5635,5:5602,6:5366}`;
  K3550 values `[1,3,4]`. Candidate per-index fingerprints/pairs/profiles are in the JSON.

**Scope.** This is distinctness on finite tracked/sampled sets only. It is not a global
injectivity theorem and not an orbit-membership test; round34 already proved all 30 are
known Sp-orbit transports via positive spwalk hits. No new cover/trade/orbit is claimed.

---

## Part 2 — Exact `[K_Z : L_ex] = 7^35` and Smith invariants

### Generator matrix `R`

From tracked `w37-spread-pack-round6-20261226/exactcover_all.json` (1176 spreads, each 50
lines, every point on exactly one line: `N 1_U = 1` verified exactly), let `S` be the
1176×400 indicator matrix and

```
R[i] = 1_{spread i+1} - 1_{spread 0},   i = 0..1174        (R is 1175×400, entries in {-1,0,1})
```

Each row of `R` is itself an exchange vector, and every `1_U - 1_V` is a difference of two
rows of `R` (or a row/zero). Hence `row_Z(R) = L_ex = row_Z(1_U-1_V : all tracked spreads)`.
Exact integer multiplication gives `N R^T = 0`, so `L_ex ⊆ K_Z`.

Rank: modular Gaussian elimination gives `rank(R mod 1000003)=175`. Thus `rank_Q R ≥175`;
since rows of `R` lie in `ker_Q N` of dimension 175 (N rank225, K3555), `rank_Q R=175`.
`K_Z=ker_Z(N)` is primitive/saturated in `Z^400` (kernel of an integer map), and
`L_ex ⊆ K_Z` has the same rank 175.

### Determinantal divisor equals the index

Let `d = gcd` of all 175×175 minors of `R`. For an integer matrix of rank 175, the product
of its 175 nonzero Smith invariant factors equals `d` and equals `|tors(Z^400/L_ex)|`.
Because `K_Z` is primitive, the torsion subgroup of `Z^400/L_ex` is exactly `K_Z/L_ex`
(if `m x ∈ L_ex` then `N(m x)=0`, so `N x=0`). Therefore

```
d = |tors(Z^400/L_ex)| = [K_Z : L_ex].
```

### One explicit maximal minor gives the upper bound

Sampling 12 random 175-row/175-column nonsingular minors of `R` (selected over
F_1000003; exact GMP Bareiss determinants) is recorded in
`results/sampled_minors_seed20261228.json`. Sample 0 (seed 20261228) has rows/columns listed
in the certificate and exact determinant

```
Delta = -177351916805817681374485757301340217669878940953500
|Delta| = 2^2 · 3^2 · 5^3 · 7^35 · 13 · 119993 · 66694912729
v7(Delta) = 35.
```

- Factorization was verified by `sympy.factorint`, product recheck and primality of all factors.
- Independent NumPy modular determinants of the same minor at primes 1000003, 1000033,
  1000037 agree with `±Delta mod p` (sign convention differs only; certificate records both).
- Because `d` divides every maximal minor, **`d | Delta`**, so every prime divisor of `d`
  is among `{2,3,5,7,13,119993,66694912729}`, and **`v7(d) ≤ 35`**.

### Full modular ranks rule out every prime other than 7

`scripts/rankmod_multi.cpp` does exact Gaussian elimination over `F_q` with `__int128`
products on the full 1175×400 matrix `R`:

| q | rank(R mod q) |
|---:|---:|
| 7 | **140** |
| 2 | 175 |
| 3 | 175 |
| 5 | 175 |
| 13 | 175 |
| 119993 | 175 |
| 66694912729 | 175 |
| 1000003 (selection prime) | 175 |

All listed q are prime. If a prime q divided `d`, every 175×175 minor would vanish mod q
and rank would be <175. Hence none of `2,3,5,13,119993,66694912729` divides `d`; the only
possible prime divisor is 7.

### Exact 7-adic valuation and invariant factors

- `rank(R mod7)=140` (independently recomputed here; agrees with round33/K3555). Over F7,
  rank equals the number of nonzero Smith factors not divisible by 7. Of the 175 nonzero
  invariants, exactly 140 have 7-valuation 0, so at least 35 have valuation ≥1:
  **`v7(d) ≥ 35`**.
- `d | Delta` and `v7(Delta)=35` give **`v7(d) ≤ 35`**.

Therefore `v7(d)=35`, no other prime divides `d`, and **`d = 7^35`**, i.e.
**`[K_Z:L_ex] = 7^35 = 378818692265664781682717625943`**.

Since exactly 35 Smith invariants are divisible by 7 and their 7-valuations sum to 35, each
equals 7; the other 140 are coprime to 7 and their product divides `7^35`, so all equal 1.
Hence the Smith diagonal of the 1175×400 matrix `R` is

```
1 (140 times), 7 (35 times), 0 (225 times),
```

and `K_Z/L_ex ≅ (Z/7)^35`. A corollary is `7·K_Z ⊆ L_ex`.

### Corroborating sample information

- The first greedy minor from `02_select_minor.py` was pure `7^70`
  (`results/minor_det.txt`), showing individual minors can overestimate `v7(d)`.
- Across 12 random exact minors, 11 had `v7=35` and one had `v7=36`; their gcd was
  `2·7^35`. This is consistent with, and weaker than, the single-minor + full-rank proof
  above (the proof uses only sample 0's factorization plus full `rank mod q` tests).

### Scope and limits

- Exact integer-lattice statement for the **linear signed** exchange span inside `K_Z`.
  It does not claim nonnegative/conformal generation, `{-1,0,1}` coefficient bounds, new
  trades/covers, or orbit membership. It does not change K3430 (`K_Z` is saturated rank175;
  `L_ex` is a strict index-`7^35` sublattice).
- Computations are exact integer (GMP Bareiss) and exact modular Gaussian arithmetic;
  no Lean/DRAT formalization. Round33's lower bound is achieved exactly.
- Timebox: work finished well inside the 25-minute window. All scratch artifacts live under
  `scratch/snf-lattice-round35` (~3.3 MB), no commits/tracked edits.

## Files

| file | role |
|---|---|
| `scripts/01_fingerprints_c52.py` | independent F7 fingerprints + w25 for 30 candidates |
| `scripts/02_select_minor.py` | first 175×175 minor selection over F_1000003 (det `7^70`) |
| `scripts/03_sample_minors.py` | random exact maximal minors, v7/factorization/gcd |
| `scripts/det_tool.exe`, `scripts/rankmod_multi.exe` | compiled scratch tools (`rankmod_multi.cpp` source included) |
| `scripts/04_build_certificate.py` | end-to-end validation + `index_snf_certificate.json` |
| `results/c52_f7_fingerprints.json` | part1 full per-candidate certificate |
| `results/index_snf_certificate.json` | part2 exact index/SNF certificate |
| `results/sampled_minors_seed20261228.json` | 12 sampled exact minors (rows, cols, determinants, factors) |
| `results/R_exchange_1175.npy`, `S_spreads.npy` | generator matrix and spread indicators |
| `results/minor_s78692_0.txt`, `minor_det.txt` | exact minor 0 input and first pure-`7^70` determinant |
| `results/rank_mod_primes.txt` | full-R modular rank table |
