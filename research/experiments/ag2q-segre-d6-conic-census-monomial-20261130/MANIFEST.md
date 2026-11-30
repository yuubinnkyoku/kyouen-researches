# K1475 kit: Segre-type d=6 monomial curve, complete quadric census (q=8..128)

- id: `ag2q-segre-d6-conic-census-monomial-20261130`
- item: K1475
- date: 2026-11-30
- language: pure Python 3 (no third-party packages)

## Files

- `probe_k1475.py` : main kit. Sections `S1` (full census q=8/16/32 + family
  census + full<->family identity + K1469 calibration), `S2` (full census
  q=64), `S3` (family census q=64 + identity vs S2), `S4` (family census
  q=128), `S5` (examples, Frobenius orbit stats with orbit-expansion ==
  weighted-count assertions, tau-mirror and lambda spot checks, final
  `out/probe_k1475.json`).
- `verify_k1475.py` : independent verification kit. Second primitive modulus
  per degree, transposed grid layout ((g0,c) instead of (c,g0)),
  single-pass histograms instead of `list.count`, tally loops with
  (f outer, e inner) and reversed x, quadric classification cross-validated
  by projective point counting (conic q+1 zeros, degenerate rank-2 quadric
  1 or 2q+1 zeros, double line polar rank 0). Sections `V1..V5` compare all
  representation-independent aggregates of `out/s1.json .. out/s4.json`
  and `out/probe_k1475.json`.
- `fresh_run.sh` : two full passes of both kits, byte-compare all outputs.
  Status: FRESH_RUN_OK (2 passes, byte-identical; 3m16s total).
- `arc_test.py` : complete enumeration of collinear triples in the affine
  part of M_6 for q=8..128; asserts zero triples for odd h (M_6 is an
  arc there), prints the even-h triple counts. Status: ARC_TEST_OK.
- `out/s1.json`, `out/s2.json`, `out/s3.json`, `out/s4.json` : per-section
  census outputs (full k-histograms, typed k>=6 tables, family case tables).
- `out/probe_k1475.json` : final combined output (censuses for all q,
  orbit stats, 54 worked examples with roots / mirror / lambda checks).

## Reproduce

```
sh fresh_run.sh          # everything, with determinism check
python3 probe_k1475.py S1   # individual sections also possible
python3 verify_k1475.py ALL
```

## Calibration anchors

K1469 (independent kit and algorithm) published for d=6 conics k>=6:
q=8 {9:1} and q=32 {6:16368, 7:1023, 8:930}. Both reproduced exactly
(asserted in S1/V1).

## Known limitations

- q=128 is censused by the family (orbit-weighted) algorithm only; no full
  brute census at q=128 (would need ~4e12 quadric evaluations). The family
  machinery is validated by exact full<->family identity at q=8/16/32/64
  and by orbit-expansion == weighted-count at every q.
- The type label `line_pair` in the JSONs follows K1469/K1472/K1474 and
  means "degenerate quadric with polar rank 2 and nucleus on the quadric".
  Over GF(2^h) such a quadric has 2q+1 zeros (genuine line pair) or,
  for k<=1 relevance only, a single zero; every k>=6 quadric of this type
  is a genuine line pair. `conic` means polar rank 2 with nucleus off the
  quadric (q+1 zeros, no 3 collinear). `double_line` means polar rank 0.
- tau-mirror is only defined when gcd(6, q-1) = 1; q=16 and q=64 are
  excluded and this is disclosed in the outputs (no mirror_d fields there).
