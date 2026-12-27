# round36 full known-cover PSp(4,7) orbit census (task-173)

Scratch-only, no commits, no tracked edits. Final retained size ~13 MB. Raw
complete binaries were temporary (hashed, independently scanned, deleted);
SHA-256, logs, per-orbit membership TSVs, source and compact summaries remain.

## Headline

Six pairwise-disjoint exact PSp(4,7) orbits cover **all 49,191 target rows**:
four orbits of size **8,643,600** (stabilizer order 16) and two of size
**34,574,400** (stabilizer order 4), for **103,723,200 distinct 2-covers**.
The literal B-fixed census 10080 alone spans all six orbits. Every one of the
six orbits was exhaustively scanned against the actual tracked Y0:
minima are `2,4,2,4,2,3`; **no Y0-disjoint (E0) cover exists in their union**.

## Files

* [results.json](results.json) — complete machine-readable census: per-orbit
  sizes, hashes, membership counts, actual-Y0 histograms, K3290 cross-check,
  union counts, controls and limits.
* [REPORT.md](REPORT.md) — methods, exact evidence, resource measurements,
  correction of the single-known-orbit assumption, and limits.
* `orbit_raw_sha256.txt` — six raw binary SHA-256 values and sizes.
* `out/union_membership_49191.tsv` — row-level target membership flags for all
  six orbits (every row is found in exactly one).
* `out/inputs_manifest.json`, `out/generators_5x400.u16`, `out/targets_56.bin`,
  `out/seed_*.u64` — validated generators, targets and seeds.
* `out/bfs_run_*.log`, plus per-orbit `targets_membership.tsv`,
  `orbit_masks_56.sha256`, and `actual_y0_overlap_scan.json` under `out/`,
  `out_missing/`, `out_p3/`, `out_p4/`, `out_p6/`, `out_p8/`.
* `out_p8/independent_numpy_scan.json` — full independent NumPy/raw-byte audit
  of O6 (popcount, overlap histogram, membership flags).
* `out/O6_actual_y0_overlap_scan.json` — root's actual-Y0 histogram of O6,
  copied read-only from the tracked round36 results directory.
* `src/prep_inputs.py`, `src/bfs_orbit.cpp`, `src/summarize.py`,
  `src/independent_scan.py`, `src/scan_actual_y0_overlap.py` — reproducible
  clean-room prep, exact C++ BFS, curator and independent scanners.

## Quick reproduce

From repository root, with a NumPy-enabled Python (here `C:\Python311\python.exe`):

```powershell
C:\Python311\python.exe scratch/full-known-orbit-round36/src/prep_inputs.py
g++ -O3 -march=native -std=c++20 -pthread `
  -DHASH_BITS=24 -DMAX_POOL=9000000 `
  scratch/full-known-orbit-round36/src/bfs_orbit.cpp `
  -o scratch/full-known-orbit-round36/out/bfs_orbit.exe
# large-orbit variant: -DHASH_BITS=26 -DMAX_POOL=35000000 -> bfs_orbit_big35.exe
# run from repository root:
.\scratch\full-known-orbit-round36\out\bfs_orbit.exe `
  scratch/full-known-orbit-round36 4 262144 out/start_y0.u64 out
C:\Python311\python.exe scratch/full-known-orbit-round36/src/summarize.py
```

Orbit output directories for the six final orbits: O1 `out`, O2
`out_missing` (seed `out/seed_known_missing.u64`), O3 `out_p3`, O4 `out_p4`
(seed `out/seed_k3550_row0.u64`, big35 executable), O5 `out_p6`, O6 `out_p8`
(big35 executable). Raw output is `orbit_masks_56.bin`, 56 bytes per mask.
