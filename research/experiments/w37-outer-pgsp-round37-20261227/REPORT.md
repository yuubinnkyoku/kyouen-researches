# Round37 report — outer similitude twist on six PSp(4,7) orbits (task-175)

Date: 2026-12-28 (JST). Scratch only: `scratch/outer-pgsp-round37` (~9 MB
retained), no commits, no tracked edits. All six complete raw orbit binaries
were deleted after SHA-256, independent NumPy scan and audit.

## 1. Explicit tracked outer g

From tracked K3290 (outer minimum-overlap-4 witness), with the tracked
symplectic form `J=[[0,0,1,0],[0,0,0,1],[6,0,0,0],[0,6,0,0]]` and column
action `x -> M x`:

```
M4 = [[4,0,6,1],
      [4,4,0,0],
      [4,4,6,1],
      [5,1,6,0]]
```

Verified in `src/outer_apply.py` on all 400 points and all 400 isotropic lines
(clean-room geometry): `det(M4)=2`, `M4^T J M4 = 3J` with 3 nonsquare mod 7
(so outer GSp/PSp coset); projective order 14; `M4^2` has multiplier 2
(square), so `g^2 in PSp` and projectively has order 7. The induced line
permutation is a bijection of all 400 lines of order 14, SHA-256
`b63e5b3f66062877aa239d2dbf9b58d87257ed677b78e99fcb21d587f206a40a`.

The six round36 seeds were materialized read-only from the same tracked
sources as `prep_inputs.py`: Y0 (`dual_q7_m2.json`), literal known10080 indices
1,7,34,12 (`orbit_closure.json` `mask_hex`) and K3550 `candidates[0]`
(`candidates_new_explicit.json`). The reconstructed Y0 equals round36
`out/start_y0.u64` word-for-word. The six outer image masks are in
`out/gO*.hex` and `run/out/start_gO*.u64`; each is a valid distinct 100-line
2-cover (all 400 point loads exactly 2). Overlaps `|g(Y0) cap Y0| = 4` and
`|g^2(Y0) cap g(Y0)| = 4`.

## 2. Complete closures and exact identification

Tracked `research/experiments/w37-full-known-orbit-round36-20261227/src/bfs_orbit.cpp`
was compiled unchanged into scratch: small (`HASH_BITS=24, MAX_POOL=9000000`)
and big (`HASH_BITS=26, MAX_POOL=35000000`); all runs used `T=4`, chunk
262144, the tracked 5x400 generator table and exact mask equality. Each run
completed (`aborted=0`, `bad_pop=bad_hi=bad_hash=0`, occupied slots = N).

Independent scanner `src/scan_actual_y0.py` uses NumPy byte popcount tables on
the raw 56-byte masks against actual tracked Y0, with no C++ histogram reuse.

| g(seed) | size | actual-Y0 hist = tracked | target flags row-equal tracked | actual-Y0 min/max | overlap 0 / 1 | raw SHA-256 (deleted) |
|---|---:|---|---|---:|---:|---|
| g(O1)=g(Y0) | 8,643,600 | O2 exact | O2 row-identical | 4 / 68 | 0 / 0 | `7fd4f0d110bdd10a...` (full in results.json) |
| g(O2) | 8,643,600 | O1 exact | O1 row-identical | 2 / 100 | 0 / 0 | `c04930e15170a478...` |
| g(O3) | 8,643,600 | O5 exact | O5 row-identical | 2 / 58 | 0 / 0 | `32bdf0373bb322f0...` |
| g(O4) | 34,574,400 | O6 exact | O6 row-identical | 3 / 66 | 0 / 0 | `5b344a1ba9591278...` |
| g(O5) | 8,643,600 | O3 exact | O3 row-identical | 2 / 57 | 0 / 0 | `1e410f02fa3a0f07...` |
| g(O6) | 34,574,400 | O4 exact | O4 row-identical | 4 / 72 | 0 / 0 | `02c787a804c0c339...` |

Full 64-hex hashes are in `out/scan_gO*.json` and `out/results.json`.
Actual-Y0 histograms were compared entry-by-entry to the tracked per-orbit
`results.json`; target flags (columns row, found) were compared with
`np.array_equal` to the tracked per-orbit membership TSVs. Both matched for
exactly one orbit per image, as listed. Because the BFS gives a complete PSp
orbit and it contains target rows of the named tracked orbit, the two PSp
orbits intersect and hence are equal. This proves:

```
g(O1)=O2, g(O2)=O1,
g(O3)=O5, g(O5)=O3,
g(O4)=O6, g(O6)=O4.
```

No outer image produced a new PSp orbit outside O1..O6, so the immediate-new-
orbit contingency did not arise. All six image orbits were nevertheless
scanned exhaustively against actual Y0: zero overlap-0 and zero overlap-1 in
each. Per-group target found signatures also equal the tracked ones exactly
(e.g. g(O1) 7424 = O2: literal 1512, orbit39000 5906, K3558 6; g(O4) 9915 = O6;
g(O6) 9877 = O4; g(O3) 7345 = O5; g(O5) 7332 = O3; g(O2) 7298 = O1).

## 3. PGSp(4,7) classification and closure

Since `g` is outer, `g^2 in PSp`, and `g` maps each of the six PSp orbits to
another one as the fixed-point-free involution
`(O1 O2)(O3 O5)(O4 O6)`, the subgroup `<PSp,g> = PGSp(4,7)` preserves the
union of the six orbits. Thus this six-orbit configuration is PGSp-closed.
The three PGSp orbits are:

* P1 = O1 ∪ O2, size 17,287,200 = the tracked GSp orbit of Y0; stabilizer 16.
* P2 = O3 ∪ O5, size 17,287,200 (H_B profile pair); stabilizer 16.
* P3 = O4 ∪ O6, size 69,148,800 (H_A profile pair); stabilizer 4.

Total 103,723,200 distinct known covers; `|PGSp(4,7)|=276,595,200`. No outer
element fixes any cover in these six orbits, because any outer map is `g*k`
with `k in PSp` and maps e.g. O1 to O2 disjointly. Hence PGSp point
stabilizers equal the PSp stabilizers.

## 4. Stabilizer types

Orders are confirmed by exact BFS sizes and tracked `|PSp(4,7)|=138,297,600`:
O1,O2,O3,O5 order 16; O4,O6 order 4.

For O4 and O6 we additionally determined the abstract type **V4 = C2 x C2**.
Method (`src/stab_words.py`, exact meet-in-the-middle): for each generator
`t_i`, with `x_i=t_i^{-1}(seed)`, enumerate all states in forward ball radius 9
from seed and backward ball radius 9 ending at `x_i`; every intersection state
gives a word `w` with `w(seed)=x_i`, hence `h=t_i*w` fixes seed. Words
represent line-permutation elements of PSp. Each candidate `h` was composed as
a 400-line permutation, checked nonidentity, checked to fix the seed mask, and
its permutation order computed. For both O4 and O6 two distinct elements of
order 2 were found. Their product was independently checked to be nonidentity
of order 2 and different from both; therefore they generate a V4 subgroup of
order 4, which equals the full stabilizer of order 4.

Explicit words (operation sequence left-to-right; generators 0..4 are
transvections along `e1,e2,e3,e4,(1,1,0,0)`), with permutation SHA-256:

```
O4_K3550A1 Stab = V4:
  h0 = [2,4,4,3,3,1,4,2,3,3,4,4,1,3,3,3,1,1]  order2
       sha256(perm u16 LE) = f85210264dea8880c3961af2ce5767eb91ba4c7b471e7df61058452c29068f97
  h1 = [0,0,0,0,1,1,4,2,2,3,3,4,4,4,1,1,3,0,2]  order2
       sha256(perm u16 LE) = 0eb26b236b7bad745456abdc8030b31c3244f9e53b687814446b40a5efad8ed4
  h0*h1: nonidentity order2, distinct from h0,h1
O6_lit12 Stab = V4:
  h0 = [1,3,0,2,1,0]  order2
       sha256(perm u16 LE) = 411a0d2ea7c782d52529e62bd74f31345f0137f8da709dd9f8e21a5b6d745f23
  h1 = [0,0,0,0,1,3,4,4,2,3,4,4,3,3,4,1,3,2,2]  order2
       sha256(perm u16 LE) = c465abfaf7584682b037f910f586084a6ce6fb9feb50e8b754bbff0f0e834524
  h0*h1: nonidentity order2, distinct from h0,h1
```

`out/stabilizer_verify.txt` records the independent recheck: each word
re-composed from generator perms equals the saved permutation, fixes the seed,
has order 2; product order 2; generated subgroup order 4 equals stabilizer
order. Certificates: `out/stab_words_O4_K3550A1_d9.json`,
`out/stab_words_O6_lit12_d9.json`, `out/stab_perms_O4_K3550A1_d9.npy`,
`out/stab_perms_O6_lit12_d9.npy`.

Abstract types for the order-16 stabilizers of O1,O2,O3,O5 were **not**
determined within the timebox; only their orders are confirmed. (The same
method found no nonidentity relation for O4 at radius 8; radius 9 sufficed.
No claim is made about the order-16 group structure.)

## 5. Resource and audit trail

* Compiled unchanged tracked round36 `bfs_orbit.cpp` into scratch. Runs:
  gO1 16.1 s, gO2 38.9 s, gO3 38.8 s, gO4 162.4 s, gO5 36.7 s, gO6 236.3 s
  wall including writes and target membership; all exit 0.
* Peak raw on disk at any time: one large binary 1,936,166,400 bytes (O4 or
  O6) or one small 484,041,600 bytes. After each scan the exact raw path was
  resolved, hashed, recorded and deleted. No `orbit_masks_56.bin` remains.
* Retained scratch after cleanup ~8.7 MB (scripts, logs, scan JSONs, compact
  target membership TSVs, certificates, executables); far below 2 GB.
* No tracked files were written. All outputs live under
  `scratch/outer-pgsp-round37`.

## 6. Limits

* This is an outer twist closure of the six known round36 orbits, not a
  classification of all PSp or PGSp orbits on all 2-covers.
* It does not rule out Y0-disjoint 2-covers in PSp orbits outside these six;
  it shows the outer twist produces no new orbit outside them and that their
  union is PGSp-closed.
* Stabilizer abstract types for the four order-16 orbits are open here;
  O4/O6 are exactly V4 by explicit word certificates plus order-4 bound.
