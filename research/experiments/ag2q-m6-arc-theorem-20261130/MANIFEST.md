# K1476 kit: M_6 arc theorem (parity dichotomy of h)

- id: `ag2q-m6-arc-theorem-20261130`
- item: K1476
- date: 2026-11-30
- language: pure Python 3 (no third-party packages)

## Files

- `arc_theorem.py` : checks the char-2 identity
  D = (s1 s2 + s3)(s1^4 + s1^2 s2 + s2^2) on 500 random triples per
  field per modulus, then completely enumerates all distinct triples of
  nonzero t at q = 8, 16, 32, 64, 128 with BOTH primitive moduli per
  degree, comparing the direct collinear count with the characterisation
  count (cube-root triples + B-route triples). Asserts zero collinear
  triples for odd h. Status: ARC_THEOREM_OK (0.4 s; 3 consecutive runs
  identical).
- `PROOF.md` : full hand proof (Newton recursion, factorisation,
  cube-root-of-unity dichotomy, INF/N line analysis, corollary for
  degenerate quadrics), even-h characterisation, limitations.

## Reproduce

```
python3 arc_theorem.py
```

## Relation to K1475

Closes K1475's CONJECTURE ("M_6 is an arc for every odd h", there
verified at h = 3, 5, 7 only) as a universal theorem, and upgrades the
K1475 census observation (zero degenerate quadrics with k >= 6 at
q = 8/32/128) to a corollary valid for every odd h.
