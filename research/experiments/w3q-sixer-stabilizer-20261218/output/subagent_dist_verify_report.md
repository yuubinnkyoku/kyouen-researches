# Independent verification report — K3077 configuration-point distributions

**Verdict: PASS.** All eight claimed items verify exactly against an independent
exact-rational recomputation. No numerical, structural, or cross-check discrepancy was found.

- Verified: 2026-12-24 03:50 JST (2026-12-23 18:50 UTC)
- Repository: `C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches`
- Revision: `bc0d4f052a3f82f16c5bea392838e17b18137911`
- Read-only compliance: no repository file was created, modified, or deleted by this
  verification. All scratch writes are under `C:\Users\yuubi\zeta_round11\`.

## Deliverables and provenance

- Independent verifier: [`dist_verify.py`](<C:\Users\yuubi\zeta_round11\dist_verify.py>)
  (SHA-256 `6fe57164bd2941c3a6a7b47be532ec60032241bfb97dbcf48de1365a092a276d`)
- Machine-readable verification result:
  [`dist_verify_result.json`](<C:\Users\yuubi\zeta_round11\dist_verify_result.json>)
  (SHA-256 `d4bf4ba5bbe3023d38ad352ba19372a9c42d738c2436bdb13c6cc5b724249dca`)
- Scratch reproducibility copy (script + inputs): `C:\Users\yuubi\zeta_round11\repro_original\`

Files verified (SHA-256):

| File | SHA-256 |
|---|---|
| `config_point_distributions.py` | `3527c961bda98116d2056f780f7fea8a08f5c731c940cbd6c13f4a85867e8362` |
| `output/config_point_distributions.json` | `061a7d2bb11091b84ebbf67e1e7d7a158b207d0e978227f26005fd18847d46ab` |
| `output/config_point_distributions.log` | `282252f3ea3eb984f90f557c34959794bc90cd3849527e5fb758d71a05e1a323` |
| `output/field_spectrum.json` | `e9c923c6625d56b6c2169e9aac232743fc024e077ac02059a3fe3b739f7e6bb0` |
| `output/we6_set_census.json` | `e0e4f04de1173ed296ae6c3bb2902c43df87be72bc0f41d7a0a8d6c8403bffed` |
| `output/f2_isomorphism_classes.json` | `47bdc328fa150dc18368fc81b23c55a7df37da1eccc33dd7937c6611ab4d34ac` |
| `output/config_stats_10sets.json` | `a6397ca783744e3c712538b4464cd43e279b0851487203c1f9b20c8c04880eff` |

The repository paths above are relative to
`research/experiments/w3q-sixer-stabilizer-20261218/`. Hashes were rechecked after the
verification run; the five checked output/input files were unchanged.

Revision note: while verification was in progress, the computation files were updated
to serialize the two empty mismatch lists in the output JSON. The final artifacts were
then re-read, and every check, hash, and scratch-copy reproduction below was rerun
against the revised files.

## Method

I did not import or execute the checked-in computation for the independent calculation.
I read only the source JSON data, then rebuilt everything from the stated definitions
using Python `fractions.Fraction` for every arithmetic operation (decimal numbers below
are display-only).

For each scheme `S` and class `C` (C1..C25):

- `pi_S(C)` = number of entries equal to `1` in `cycle_types[S][C]`.
- `P_C(q) = q^4 + a q^3 + b q^2 + c q + d`, using `[1] + abcd` from `field_spectrum.json`.
- For each possible value `k` of `X_S`, the coefficient vector is

  `c_j(k) = sum_{C: pi_S(C)=k} (|C| / 51840) * [1,a,b,c,d]_j`, `j=0..4`,

  and `P(X_S=k;q) = sum_j c_j(k) / q^j`.

- Haar distribution: `c_0(k)`.
- `q=2` distribution: exact evaluation of the coefficient arrays at `q=2`.
- `q=2` census cross-check: group the 36 orbits in `f2_isomorphism_classes.json` by
  `pi_S(orbit.class)` and weight each orbit by `orbit.size / n_forms`, where
  `n_forms = 322560`.
- Moments: `E[X^r] = sum_k k^r P(X= k)`, for `r=1..4`.
- Total variation: `TV(P_q, Haar) = (1/2) sum_k |P_q(k) - Haar(k)|`, also checked against
  the equivalent `sum_k max(0, P_q(k)-Haar(k))`.

As an independent arithmetic route, I also formed
`Pr[C](q) = |C| P_C(q) / (51840 q^4)` directly for every class and `q`, regrouped by
`pi_S(C)`, and compared it with the coefficient-array route at all 10×24 scheme/`q`
pairs. Both routes agreed exactly.

## Source-data sanity checks

These checks validate the inputs used by the new computation without relying on its
output:

| Check | Result |
|---|---|
| 25 field-spectrum classes, unique labels C1..C25; class sizes sum to 51840 | PASS |
| Product of `factorisation` factors equals `[1]+abcd` for every class | PASS (25/25) |
| `sum_C |C| P_C(q) = 51840 q^4` at all 24 q values | PASS (24/24) |
| `P_C(q) >= 0` for every class at every one of the 24 q values | PASS (600/600) |
| All 10 schemes have cycle types for all 25 classes; every cycle-type partition sums to the scheme size; identity C1 has `pi_S(C1)=size(S)` | PASS (250/250 entries) |
| 36 F2 isomorphism orbits; orbit sizes sum to `n_forms = 322560` | PASS |
| Every class C has `|C| P_C(2)/(51840*16) = forms_C/322560`; per-class forms/mass equal orbit aggregations | PASS (25/25) |
| F2 census total mass equals 16 | PASS |

## Claimed results: exact recomputation

### 1 & 4. Supports, support sizes, and P(X=0)

The full value lists below are the recomputed support sets (and equal the JSON's
`values` lists).

| Scheme | `|V_S|` | Full support `V_S` (ascending) | `P(X=0; q=2)` | `P(X=0; Haar)` | `P(X=0)` coefficients `[c0,c1,c2,c3,c4]` |
|---|---:|---|---:|---:|---|
| lines27 | 9 | 0, 1, 2, 3, 5, 7, 9, 15, 27 | 19/45 | 371/810 | 371/810, -1/27, -1/10, -1/81, 4/27 |
| ds36 | 10 | 0, 1, 2, 3, 4, 6, 8, 12, 16, 36 | 121/192 | 1183/2592 | 1183/2592, 229/864, 3/32, 349/2592, 7/432 |
| tri45 | 12 | 0, 1, 2, 3, 4, 5, 6, 7, 9, 13, 15, 45 | 289/720 | 19/45 | 19/45, -1/18, 0, 1/18, 0 |
| sixers72 | 7 | 0, 2, 4, 6, 12, 30, 72 | 9079/11520 | 34469/51840 | 34469/51840, 787/3456, 21/640, 199/10368, -35/1728 |
| int135 | 12 | 0, 1, 2, 3, 6, 7, 9, 11, 15, 18, 45, 135 | 449/720 | 271/405 | 271/405, -5/54, 0, -11/162, 4/27 |
| skew216 | 9 | 0, 1, 2, 4, 6, 18, 20, 66, 216 | 1631/2304 | 6385/10368 | 6385/10368, 403/3456, 17/128, -425/10368, 157/1728 |
| pairs351 | 11 | 0, 1, 3, 4, 6, 11, 15, 31, 36, 111, 351 | 121/288 | 143/324 | 143/324, -1/27, 0, -31/324, 4/27 |
| flags135 | 12 | 0, 1, 2, 3, 6, 7, 9, 11, 15, 18, 45, 135 | 449/720 | 271/405 | 271/405, -5/54, 0, -11/162, 4/27 |
| sixerline432 | 8 | 0, 2, 6, 8, 24, 36, 120, 432 | 4787/5760 | 43049/51840 | 43049/51840, 151/3456, -39/640, -317/10368, -59/1728 |
| dsline432 | 8 | 0, 2, 6, 8, 24, 36, 120, 432 | 4787/5760 | 43049/51840 | 43049/51840, 151/3456, -39/640, -317/10368, -59/1728 |

All support sizes and all 20 zero probabilities match the claims exactly. The
`zero_prob_coeffs` arrays also match exactly; evaluating each at `q=2` and taking
`c0` reproduces the two P(X=0) columns above. The short names used in the claim
(`lines`, `ds`, ...) correspond to the JSON keys `lines27`, `ds36`, ..., respectively.

### 2. Coefficient sums, nonnegativity, and normalization at 24 q

- For every one of the 10 schemes, the coefficient arrays across all support values sum
  coefficientwise to `[1, 0, 0, 0, 0]` — **10/10 PASS**.
- Evaluating all 98 support entries at all 24 `q` values gives **2,352 probabilities**;
  none is negative (0 failures). (24 of the 98 q=2 entries are exactly zero: 74 are
  nonzero.)
- For every scheme and every one of the 24 q values, the probabilities sum to exactly
  `1` — **240/240 PASS**.
- The alternate direct-class-probability route agreed with the coefficient route for
  **240/240** scheme/`q` probability vectors.

### 3. q=2 distribution versus the 36-orbit size-weighted census

- Direct `sum(orbit.size)/322560` by `pi_S(orbit.class)` equals the formula distribution
  at q=2 for **all 10 schemes exactly**.
- The per-class-forms route (`forms_C/322560`) gives the same q=2 distribution for
  **all 10 schemes exactly**.
- At class level, all 25 field-spectrum q=2 masses equal the F2 census forms/322560
  masses exactly.
- Consequently the q=2 moments computed from the 36-orbit census (`sum orbit.size *
  pi^r / 322560`) also equal the reported q=2 moments for all 10 schemes.

### 5. Total-variation distances

| Scheme | TV(q=2), exact (decimal) | TV(q=128), exact (decimal) |
|---|---|---|
| lines27 | 67/1080 (0.062037037) | 144430777/289910292480 (0.000498191) |
| ds36 | 901/5184 (0.173804012) | 722384725/347892350976 (0.002076460) |
| tri45 | 229/5184 (0.044174383) | 249172531/347892350976 (0.000716235) |
| sixers72 | 6589/51840 (0.127102623) | 14077755827/6957847019520 (0.002023292) |
| int135 | 559/6912 (0.080873843) | 67745093/57982058496 (0.001168380) |
| skew216 | 1001/10368 (0.096547068) | 1616048791/1391569403904 (0.001161314) |
| pairs351 | 823/6912 (0.119068287) | 2222329/1811939328 (0.001226492) |
| flags135 | 559/6912 (0.080873843) | 67745093/57982058496 (0.001168380) |
| sixerline432 | 625/20736 (0.030140818) | 815368975/1391569403904 (0.000585935) |
| dsline432 | 625/20736 (0.030140818) | 815368975/1391569403904 (0.000585935) |

- All 10 q=2 values match the claimed fractions (lines 67/1080, ds 901/5184, tri
  229/5184, sixers 6589/51840, int/flags 559/6912, skew 1001/10368, pairs 823/6912,
  sixerline/dsline 625/20736).
- All **240/240** TV entries (10 schemes × 24 q values) match the JSON exactly.
- At `q=128`, all 10 are strictly `< 0.003`. The maximum is ds36:
  `722384725/347892350976 = 0.002076460...`.
- The top three at q=2 are ds36 `0.173804012...`, sixers72 `0.127102623...`, and
  pairs351 `0.119068287...`, matching `checks["max_tv_at_q2"]`.

### 6. Moments (Haar and q=2)

| Scheme | Haar moments `E[X], E[X^2], E[X^3], E[X^4]` | q=2 moments `E[X], E[X^2], E[X^3], E[X^4]` |
|---|---|---|
| lines27 | 1, 3, 15, 116 | 1, 43/16, 91/8, 135/2 |
| ds36 | 1, 3, 16, 152 | 1/2, 15/16, 3, 271/16 |
| tri45 | 1, 3, 17, 198 | 1, 41/16, 157/16, 413/8 |
| sixers72 | 1, 5, 55, 1345 | 9/16, 35/16, 251/16, 389/2 |
| int135 | 1, 8, 173, 10043 | 1, 6, 1011/16, 4257/4 |
| skew216 | 1, 10, 474, 56546 | 9/16, 51/16, 947/16, 2210 |
| pairs351 | 2, 32, 2252, 411921 | 25/16, 249/16, 3427/8, 180727/8 |
| flags135 | 1, 8, 173, 10043 | 1, 6, 1011/16, 4257/4 |
| sixerline432 | 1, 26, 3066, 825516 | 3/4, 87/8, 1651/4, 53797/2 |
| dsline432 | 1, 26, 3066, 825516 | 3/4, 87/8, 1651/4, 53797/2 |

- All 40 Haar moments and all 40 q=2 moments match the claimed values.
- Against `config_stats_10sets.json` (K3070), for all 10 schemes:
  - the full `E[X]` coefficient array in `u` equals K3070's `mean_coeffs`;
  - the full `E[X^2]` coefficient array in `u` equals K3070's `second_moment_coeffs`;
  - K3070's `haar_mean` and `haar_second_moment` equal the Haar moments here;
  - evaluating K3070's mean/second-moment arrays at q=2 equals the q=2 moments here.
  All 60 boolean comparison flags in the verifier are true. This checks more than the
  required first two scalar moments: the entire first- and second-moment polynomials
  agree with K3070.

### 7. `checks` block and mismatch state

- The entire `checks` block in the output JSON equals the independently recomputed
  checks block exactly (48 leaf values, including the list order of `max_tv_at_q2`).
- `distributions_sum_to_1_coeffwise` is JSON `true`.
- `q2_distribution_matches_36_orbit_census` is JSON `true`.
- Top-level `mismatches` and `q2_mismatches` fields are present in the output JSON and
  are both exactly `[]`; the independent lists are also empty. The log records
  `mismatches 0 q2_mism 0`, and the script asserts both lists are empty before writing.
- `zero_prob_q2_minus_haar` matches for all 10 schemes: lines27 -29/810, ds36 901/5184,
  tri45 -1/48, sixers72 12773/103680, int135 -59/1296, skew216 1909/20736, pairs351
  -55/2592, flags135 -59/1296, sixerline432 17/25920, dsline432 17/25920.
- `support_sizes`, `haar_zero_probabilities`, and `q2_zero_probabilities` in `checks`
  also match the recomputation.

**Minor code-granularity observation (not a numerical defect):** the `checks` boolean
`distributions_sum_to_1_coeffwise` is computed from the single `mismatches == []` list,
which additionally covers negative probabilities, q-sum failures, and K3070
comparisons. All of those components pass independently, and the top-level
`mismatches` list is genuinely empty.

### 8. Symmetry

- `per_scheme["flags135"]` and `per_scheme["int135"]` are exactly equal in the claimed
  JSON and in my recomputation: coefficient arrays, q=2/Haar probabilities, moments, and
  all 24 TV values.
- `per_scheme["sixerline432"]` and `per_scheme["dsline432"]` are likewise exactly equal.
- Stronger source-level check: for each pair the raw `cycle_types[S]` dictionaries are
  literally identical for all 25 classes, so the `pi_S` maps are identical.
- All symmetry checks are true.

## Whole-output comparison and reproducibility

- Exact structural comparison of `per_scheme` and `checks`: **1,212/1,212 leaf values
  match**, with zero diffs. Breakdown of the 1,164 `per_scheme` leaves: 98 support-value
  entries, 10 support sizes, 490 distribution-coefficient strings (98×5), 98 Haar
  probabilities, 98 q=2 probabilities, 50 zero-probability coefficients, 80 moments,
  and 240 TV strings; plus 48 `checks` leaves.
- Metadata checks also pass: the exact top-level key set, the 10 scheme names and their
  order, the 24 q values, the formula string, and the two empty mismatch arrays match;
  the title is present/nonempty.
- In a scratch copy (not in the repo), I ran the checked-in
  `config_point_distributions.py` against copied input JSONs. It reproduced
  `config_point_distributions.json` and its stdout log **byte-for-byte**, with the same
  SHA-256 hashes as the repository artifacts (`061a7d...46ab` for JSON and
  `282252...a323` for log). This confirms the checked-in script and artifacts are
  mutually consistent, in addition to my independent recomputation.
- The K3077 note present at verification time states the same numerical summary
  (supports, zero probabilities, TV, Haar moments) and marks independent verification as
  pending; these numbers match this report.

## Scope limitations

- I treated `field_spectrum.json` and `we6_set_census.json` as the authoritative source
  inputs. I checked their internal algebraic and census consistency (above), but did not
  re-derive the 25 W(E6) class sizes, cycle types, or the 25 polynomials `P_C` from the
  original W(E6) group/geometry data or literature. In particular, the correctness of
  the new distribution computation is verified conditional on those source datasets.
- `P(X_S=k;q)` is the form-weighted (stack) distribution implied by
  `|C|P_C(q)/(51840 q^4)`, not a uniform distribution over F_q-isomorphism classes.
  This matches the stated definition and the K3077 limitations.
- The K3077 `run.py` CFGDIST gates were not part of this verification request and were
  not audited here.
