# Odd-q norm model: norm-one geometry, quadric census, and 2-ovoid pairing (1400z session)

## Contents

- `scripts/norm_model.py` — the norm model: GF(q^2)-module E, norm form B,
  symplectic polarity sigma, point/line orbit labels (K1822 normal form).
- `scripts/structure_analysis.py` — quadric census: incidence matrices
  between point orbits and line orbits, profiles, tangent counts.
- `scripts/census_q3_q17.py` — complete census enumeration for m-ovoids
  over the point-orbit basis, q = 3..17, cross-checked against the
  K1822 closed form.
- `scripts/pairing_q3_q17.py` — verification of the 2-ovoid pairing
  theorem K3051: Z_c ∪ Z_{tau^2/c} is a 2-ovoid of W(3,q)_tau, for
  q = 3,5,7,11,13,17 (both directions: membership and non-membership).
- `scripts/line_orbit_structure.py` — verification of the line-orbit
  structure theorem B (tau_K-multiplication involution, twin/asymmetric
  pair split, tangent-line counting) and Conjecture C (census solution
  signatures at m=(q+1)/2), q = 3,5,7,11,13,17.
- `notes/norm-model.md` — definitions and basic lemmas.
- `notes/quadric-census.md` — the census setup and closed forms.
- `notes/pairing.md` — the 2-ovoid pairing theorem K3051 (statement,
  proof outline, full proof in the K item).
- `notes/line-orbit-structure.md` — Theorem B, tangent counting, parity
  lemma, Prop 8.2, Conjecture C (addendum).
- `outputs/` — logs of all runs.
- `outputs/MANIFEST-sha256` — checksums of all kit files.

## How to reproduce

```
python3 scripts/structure_analysis.py 3 5 7
python3 scripts/census_q3_q17.py 3 5 7 11 13 17
python3 scripts/pairing_q3_q17.py 3 5 7 11 13 17
python3 scripts/line_orbit_structure.py 3 5 7 11 13 17
```

## Results

- Census closed form (K1822) reproduced exactly at q = 3,5,7,11,13,17.
- 2-ovoid pairing (K3051): proved for all odd q; machine-verified both
  directions at q = 3,5,7,11,13,17.
- Line-orbit structure (Theorem B): proved for all odd q; the census
  value 2(q-1) at m=(q+1)/2 is structurally explained as
  2 spread orbits × (q-1)/2 twin pairs × 2 members, conditional on
  Conjecture C (verified q ≤ 17).

## K items

- K3051: 2-ovoid pairing theorem (proved).
- K3052: line-orbit structure theorem B + Conjecture C (proved / verified).
