# round37 outer PGSp twist on the six round36 PSp orbits (task-175)

Scratch-only: no commits and no tracked edits. Retained size ~9 MB; all six
temporary complete raw orbit binaries were hashed, independently scanned and
deleted.

## Headline

The tracked outer similitude `M4 = [[4,0,6,1],[4,4,0,0],[4,4,6,1],[5,1,6,0]]`
from K3290 (det 2, `M4^T J M4 = 3J`, nonsquare multiplier 3) induces a line
permutation `g` that interchanges the six complete PSp(4,7) orbits of task-173
in three transpositions:

```
O1 <-> O2,   O3 <-> O5,   O4 <-> O6
```

No new PSp orbit appears: the PGSp(4,7) closure of O1..O6 is exactly their
union, and splits into three PGSp orbits:

| PGSp orbit | PSp orbits | size | PGSp stabilizer order |
|---|---|---:|---:|
| P1 | O1 + O2 | 17,287,200 | 16 |
| P2 | O3 + O5 | 17,287,200 | 16 |
| P3 | O4 + O6 | 69,148,800 | 4 |
| total | six | **103,723,200** | |

P1 is the tracked GSp(4,7) orbit of Y0 (`276,595,200 / 16 = 17,287,200`).

## Exact evidence per outer image

For each seed `s_i` of round36, `g(s_i)` was materialized and a complete BFS
closure under the five tracked symplectic transvection line permutations was
run with the tracked `bfs_orbit.cpp` compiled in scratch. Each raw closure was
scanned by an independent NumPy program against the actual tracked Y0. The
closure is identified with a known orbit only when (a) its size equals the
tracked orbit size, (b) its actual-Y0 overlap histogram equals the tracked
histogram entry-for-entry, and (c) its target membership flags are row-identical
to the tracked per-orbit membership TSV. Any target row shared with a known PSp
orbit proves set equality, since PSp orbits partition the closure.

| seed | g(seed) identified orbit | closure size | actual-Y0 min/max | overlap0 / overlap1 | target flags row-equal | tracked targets found |
|---|---|---:|---:|---:|---|---:|
| O1 Y0 | O2 | 8,643,600 | 4 / 68 | 0 / 0 | yes | 7,424 |
| O2 lit[1] | O1 | 8,643,600 | 2 / 100 | 0 / 0 | yes | 7,298 |
| O3 lit[7] | O5 | 8,643,600 | 2 / 58 | 0 / 0 | yes | 7,345 |
| O4 K3550[0] | O6 | 34,574,400 | 3 / 66 | 0 / 0 | yes | 9,915 |
| O5 lit[34] | O3 | 8,643,600 | 2 / 57 | 0 / 0 | yes | 7,332 |
| O6 lit[12] | O4 | 34,574,400 | 4 / 72 | 0 / 0 | yes | 9,877 |

All six outer-image orbit scans have zero overlap-0 (E0) and zero overlap-1
covers. No new PSp orbit exists among the six images, so no new-orbit scan was
needed; the scans are recorded nonetheless as exhaustive actual-Y0 checks.

## Stabilizers

* Orders: complete BFS sizes give `|PSp(4,7)| / size = 16` for O1,O2,O3,O5 and
  `4` for O4,O6. This confirms the round36 orders.
* **O4 and O6: `Stab_PSp = V4 = C2 x C2`.** Exact meet-in-the-middle word search
  at radius 9 per side found two distinct nontrivial stabilizer elements for
  each seed, each of order 2 as a permutation of the 400 lines, fixing the seed
  mask exactly. Their product is nonidentity of order 2 and distinct from both,
  so the subgroup they generate is V4 of order 4, equal to the full stabilizer.
  Explicit words and per-element SHA-256 values are in
  [out/stabilizer_verify.txt](out/stabilizer_verify.txt) and the certificate
  JSON/NPY files listed below.
* **O1,O2,O3,O5: order 16 only; abstract type not determined** in this task.

Word convention: `[g1,...,gk]` applies generator `g1`, then `g2`, ..., to the
seed. Generators 0..4 are the transvection vectors `e1,e2,e3,e4,(1,1,0,0)`.

O4 nonidentity stabilizer words (length 18 and 19), O6 words (length 6 and 19):

```
O4: [2,4,4,3,3,1,4,2,3,3,4,4,1,3,3,3,1,1]
    [0,0,0,0,1,1,4,2,2,3,3,4,4,4,1,1,3,0,2]
O6: [1,3,0,2,1,0]
    [0,0,0,0,1,3,4,4,2,3,4,4,3,3,4,1,3,2,2]
```

## Files

* [out/results.json](out/results.json) — machine-readable summary, per-image
  raw SHA-256, mapping, PGSp census, stabilizer certificates and limits.
* [out/outer_apply.json](out/outer_apply.json) — validated outer matrix
  properties, line permutation hash, six seed/image hex pairs and overlaps.
* [out/outer_M4_line_perm_400.u16](out/outer_M4_line_perm_400.u16) — induced
  line permutation of all 400 isotropic lines (bit `l` maps to `perm[l]`).
* `out/gO*.hex`, `out/scan_gO*.json`, `out/log_gO*.txt` — exact outer image
  masks, independent NumPy actual-Y0 scans with raw SHA-256, and full BFS logs.
* `run/out/start_gO*.u64` — seven-word start masks actually fed to the BFS.
* `run/raw/gO*/targets_membership.tsv` — exact target flag vectors retained for
  audit; all `orbit_masks_56.bin` raw binaries were deleted.
* `src/outer_apply.py`, `src/scan_actual_y0.py`, `src/stab_words.py` — clean
  reproducible scripts (read tracked inputs only; write scratch only).
* `out/stab_words_O4_K3550A1_d9.json`, `out/stab_words_O6_lit12_d9.json`,
  `out/stab_perms_*.npy`, `out/stabilizer_verify.txt` — V4 certificate.

## Reproduce (from repo root, Python with NumPy at `C:\Python311\python.exe`)

```powershell
C:\Python311\python.exe scratch/outer-pgsp-round37/src/outer_apply.py
# compile tracked round36 BFS into scratch:
g++ -O3 -march=native -std=c++20 -pthread -DHASH_BITS=24 -DMAX_POOL=9000000 `
  research/experiments/w37-full-known-orbit-round36-20261227/src/bfs_orbit.cpp `
  -o scratch/outer-pgsp-round37/run/bfs_small.exe
g++ -O3 -march=native -std=c++20 -pthread -DHASH_BITS=26 -DMAX_POOL=35000000 `
  research/experiments/w37-full-known-orbit-round36-20261227/src/bfs_orbit.cpp `
  -o scratch/outer-pgsp-round37/run/bfs_big.exe
# from repo root; small for gO1,gO2,gO3,gO5, big for gO4,gO6:
.\scratch\outer-pgsp-round37\run\bfs_small.exe scratch/outer-pgsp-round37/run 4 262144 `
  out/start_gO1_Y0.u64 raw/gO1 > scratch/outer-pgsp-round37/out/log_gO1.txt
C:\Python311\python.exe scratch/outer-pgsp-round37/src/scan_actual_y0.py `
  scratch/outer-pgsp-round37/run/raw/gO1/orbit_masks_56.bin scratch/outer-pgsp-round37/out/scan_gO1.json
# after hash+scan delete orbit_masks_56.bin; repeat for other five images.
C:\Python311\python.exe scratch/outer-pgsp-round37/src/stab_words.py 9 O4_K3550A1
C:\Python311\python.exe scratch/outer-pgsp-round37/src/stab_words.py 9 O6_lit12
```

## Limits

* Only the six outer images were closed; this is not a census of all PSp
  orbits on all 2-covers. It proves the six-orbit configuration is closed
  under this outer twist (and hence under PGSp generated with PSp).
* PGSp orbit sizes follow from PSp orbit sizes, the fixed-point-free outer
  permutation on the six orbits, and `|PGSp(4,7)| = 276,595,200`.
* O1,O2,O3,O5 stabilizer abstract types remain undetermined; only orders 16.
  O4,O6 V4 claims use the explicit words plus the order-4 orbit-stabilizer
  bound and independent word-to-permutation verification.
