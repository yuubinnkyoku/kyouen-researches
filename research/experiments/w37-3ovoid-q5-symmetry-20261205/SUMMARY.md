# The only known odd-`m` m-ovoid is the hemisystem case

`W(3,5)` has a 3-ovoid. That is the sole known example of an odd `m` outside
the even families, and the point of this directory is that it is **not** an
instance of an "odd `m`" phenomenon: at `q = 5`, `m = 3 = (q+1)/2`, so the
object is exactly the **hemisystem** case. It is odd only because
`5 ≡ 1 (mod 4)`. At `q = 7` the hemisystem value is `(q+1)/2 = 4`, which is
even, so `m = 3` is not the hemisystem case and Q9.1 gets no support from the
`q = 5` witness.

## Reconstruction (the positive control)

The stored witness ships as 78 point *indices* with no coordinates.
`recon.py` rebuilds `W(3,5)` locally and tries three orderings; the ordering is
accepted only if **all 156 lines meet the set in exactly 3 points**. Two of the
three orderings pass (`sorted` and `first_seen`, which coincide), one does not,
and the accepted one has histogram exactly `{3: 156}` — not something a wrong
ordering produces.

## Measured facts (`output/profile.json`)

| quantity | value |
| --- | --- |
| isotropic lines | 156, histogram `{3: 156}` |
| non-isotropic lines | 650 (= `q²(q²+1)`, as predicted) |
| non-isotropic histogram | `{0:13, 1:82, 2:140, 3:180, 4:140, 5:82, 6:13}` |
| `(a,b,c,d)` | `(13, 82, 140, 180)` |
| `Σn` | 1950 = `78·25` ✓ |
| `ΣC(n,2)` | 2535 = `C(78,2) − 156·3` ✓ |

The histogram is symmetric under `n ↔ 6−n`, as the polar-pair identity
requires. The profile matches the calibration value recorded independently in
`w37-3ovoid-quadrangle-20261204/output/window.json`.

## Involutions

For `q` odd, every involution of `Sp(4,q)` is `−I` on an isotropic line and the
identity on its perp — because `dim V₋` can be neither 1 nor 3 — plus the
central `−I`. So "is the object fixed by an involution?" is a finite check over
`q³+q²+q+1` elements instead of a search.

`output/involutions.json`: **none** of the 156 line involutions fixes the
witness, and the central `−I` does not either. So the stabiliser has **odd**
order, hence divides `3²·5⁴·13 = 73,125`.

## What was attempted and dropped

An orbit BFS of the witness under `Sp(4,5)`, and a recursive setwise-stabiliser
computation, were both written and did not terminate within budget — the orbit
is large enough that enumerating it is not a realistic route. Those scripts were
deleted rather than kept as non-functional code. **The exact stabiliser order is
therefore not determined here**; only its parity.

## Files

- `recon.py` — local `W(3,5)` and the order-validated witness reconstruction
- `profile.py` — line-intersection histograms and the two moment identities
- `involutions.py` — all `q³+q²+q+1` line involutions plus `−I`, tested for
  invariance
