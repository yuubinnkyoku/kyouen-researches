# K1477 kit: M_d collinear-triple map (d=2..12, h=3..8)

- id: `ag2q-md-arc-map-20261130`
- item: K1477
- date: 2026-11-30
- language: pure Python 3 (no third-party packages)

## Files

- `md_arc_map.py` : complete enumeration of collinear triples of the
  affine part of M_d for d = 2..12, h = 3..8, with both primitive moduli
  per degree (agreement asserted) and K1476 anchor assertions for d=6
  (0/35/0/1281/0) and d=2 (always zero). Status: MD_ARC_MAP_OK (~4 s).

## Reproduce

```
python3 md_arc_map.py
```
