# Round 36 exact full PSp(4,7) orbit census — task-173

Date: 2026-12-28 (JST). All writes are under the new gitignored
`scratch/full-known-orbit-round36/`. No commits and no tracked edits.

## 1. Main result

The round30/K3554 five explicit symplectic transvections
`v=e1,e2,e3,e4,(1,1,0,0)` were used for exact breadth-first closure on
400-line 2-cover masks. Six complete, pairwise-disjoint PSp(4,7) orbits
were enumerated. Their union covers **49,191 / 49,191 target rows** (every
row in exactly one orbit):

| orbit | seed | exact size | PSp stabilizer | literal 10080 | orbit39000 distinct | orbit39000 occurrences | K3550 | K3558 | K3561 | Y0 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| O1 | tracked Y0 | 8,643,600 | 16 | 1,512 | 5,781 | 5,781 | 0 | 4 | 0 | 1 |
| O2 | literal known10080 row 1 | 8,643,600 | 16 | 1,512 | 5,906 | 5,908 | 0 | 6 | 0 | 0 |
| O3 | literal known10080 row 7 | 8,643,600 | 16 | 1,512 | 5,820 | 5,821 | 0 | 0 | 0 | 0 |
| O4 | K3550 candidate [0] (target row 49076) | 34,574,400 | 4 | 2,016 | 7,810 | 7,810 | 2 | 10 | 39 | 0 |
| O5 | literal known10080 row 34 | 8,643,600 | 16 | 1,512 | 5,833 | 5,834 | 0 | 0 | 0 | 0 |
| O6 | literal known10080 row 12 | 34,574,400 | 4 | 2,016 | 7,846 | 7,846 | 1 | 10 | 42 | 0 |
| **union** | | **103,723,200** | | **10,080** | **38,996** | **39,000** | **3** | **30** | **81** | **1** |

The seed labels for literals refer to the `mask_hex` order of tracked
`w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json`.
O4's seed is the first of the three K3550 non-B-fixed known-orbit transports.
The six raw membership-flag vectors have pairwise intersection zero and all
49,191 rows have multiplicity exactly one (`rows_found_in_k_orbits =
{"1": 49191}`).

Orbit-stabilizer using tracked K3554 order `|PSp(4,7)| = 138,297,600`:

* `138,297,600 / 8,643,600 = 16` (O1,O2,O3,O5);
* `138,297,600 / 34,574,400 = 4` (O4,O6).

The six orbits account for `4 * 8,643,600 + 2 * 34,574,400 = 103,723,200`
distinct valid 2-covers, exactly `3/4` of the PSp order. This is an exact
baseline for these six orbits, **not** a census of all PSp orbits on all
2-covers.

## 2. Correction to the single-known-orbit assumption

The literal B-fixed known10080 is not contained in one full PSp orbit; the
round27 orbit39000 sample is also not one full orbit.

* O1 and O2 contain 1,512 literal covers each, all profile `Y0_type`; together
  3,024 = the entire `Y0_type` part of known10080.
* O3 and O5 contain 1,512 each, all profile `H_B`; together 3,024 = the entire
  `H_B` part.
* O4 and O6 contain 2,016 each, all profile `H_A`; together 4,032 = the entire
  `H_A` part.
* Thus all three profile classes split exactly across the six orbits:
  `Y0_type = 1,512+1,512`, `H_B = 1,512+1,512`,
  `H_A = 2,016+2,016`.
* K3550's three H_A covers meet O4 (2) and O6 (1).
* K3558's 30 covers split by profile: all 10 `Y0_type` are in O1 (4) and O2
  (6); all 20 `H_A` are in O4 (10) and O6 (10).
* K3561's 81 H_A covers split O4 (39) + O6 (42).

Therefore transports from different literal known seeds can land in
different full PSp orbits of different stabilizer sizes. In particular, the
previous phrase "known Sp orbit" is not one group orbit on covers; it is a
union of per-seed orbits. The earlier direct PSp comments using K3554 apply
per orbit, not to the whole sampled known collection.

## 3. Actual-Y0 overlap: no E0 in any of the six orbits

The C++ `Y0_OVERLAP_HIST` printed during a BFS is overlap with that run's
seed. For O1 that is actual Y0. After the initial census, all six raw
orbits were exhaustively scanned against the actual tracked Y0 mask
`308a1051884806446242422070280c1419820486216120282442508c0d408424825111301094848454050480104204010181`.

| orbit | scanned masks | min overlap with Y0 | max | count(overlap=0) | count(overlap<=1) | source |
|---|---:|---:|---:|---:|---:|---|
| O1 | 8,643,600 | 2 | 100 | 0 | 0 | C++ with seed=Y0 + independent NumPy |
| O2 | 8,643,600 | 4 | 68 | 0 | 0 | `out_missing/actual_y0_overlap_scan.json` |
| O3 | 8,643,600 | 2 | 57 | 0 | 0 | `out_p3/actual_y0_overlap_scan.json` |
| O4 | 34,574,400 | 4 | 72 | 0 | 0 | `out_p4/actual_y0_overlap_scan.json` |
| O5 | 8,643,600 | 2 | 58 | 0 | 0 | `out_p6/actual_y0_overlap_scan.json` |
| O6 | 34,574,400 | 3 | 66 | 0 | 0 | `out/O6_actual_y0_overlap_scan.json` (root NumPy scan) |
| **total** | **103,723,200** | **2** | | **0** | **0** | full histograms in `results.json` |

No overlap-0 (Y0-disjoint / E0) or overlap-1 cover exists in this union. All
six are still distinct PSp orbits; none supplies an E0 cover.

Additional exact identification: O1's actual-Y0 histogram equals tracked
K3290 `histogram_PSp / 16`, and O2's equals tracked K3290
`histogram_outer_GSp / 16` (both verified entry-by-entry). Tracked K3290
counts lifted maps; division by stabilizer 16 gives distinct images. Thus
O1 is the PSp orbit of Y0 and O2 is the other (outer PGSp coset) PSp orbit
of Y0. O4/O6 are outside that PGSp pair and were the only plausible places
for a new E0 among the six; both scans give zero.

This does **not** exclude E0 outside these six PSp orbits.

## 4. Exact algorithm and representation

`src/bfs_orbit.cpp`:

* A cover is seven little-endian `uint64_t` words = 448 bits, bits 0..399
  used. The pool is 56 bytes/mask; line `l` is bit `l`, identical to
  `int(mask_hex,16)` and tracked `wplane` line ordering.
* `out/generators_5x400.u16` holds the five 400-entry line permutations.
  `src/prep_inputs.py` rebuilt clean-room geometry, checked every raw
  transvection preserves B on all 80,000 unordered point pairs, induced
  permutations are bijections, and each generated row occurs in the tracked
  2400×400 transvection table (rows 342,48,6,0,636; tracked SHA256
  `864964c94b0e574b616f2f30a38a2efd46e6e2f4c83568874ebf8989300417b1`).
  Tracked K3554 establishes these five generate full PSp order 138,297,600.
* Queue is the pool itself; each discovered index is expanded exactly once
  by all five generators. Each image is transformed by iterating the 100
  set bits of the parent and setting the permuted line bit.
* An open-addressed hash set stores `uint32_t` pool indices + 1. Equality
  always compares all seven words; hash-only equality is never used.
  Small orbits use 2^24 slots (67 MB) and cap 9,000,000; larger orbits use
  the separately compiled big35 variant with 2^26 slots (268 MB) and cap
  35,000,000.
* Image generation is parallel by std::thread chunks of 262,144 frontier
  masks; merging into the exact set is single-threaded and deterministic.
* Every completed BFS dequeued until the frontier was empty. For each
  generator `transitions = orbit size`; newly created counts sum to `N-1`.
  Hence the stored set is closed under all five generators by construction.
* Every stored mask was checked: popcount exactly 100, bits above 399 zero,
  hash lookup returns its own pool index. `bad_pop=bad_hi=bad_hash=0`,
  occupied slots = N for all six logs.

Seeds and 49,191 target rows were materialized and checked for 100 distinct
lines and point loads exactly 2 on all 400 points via clean-room geom30
before BFS. Since each transvection induces an incidence-preserving line
permutation, every image of a valid 2-cover is again a valid 2-cover.

## 5. Independent verification and determinism

1. **Generators/geometry:** `prep_inputs.py` rebuilt all 400 points/lines,
   checked B preservation for every pair and cross-checked permutations
   against the tracked 2400-row table. Target SHA256 and source hashes are
   recorded in `out/inputs_manifest.json`.
2. **O1 independent full scan:** before raw deletion, a separate NumPy
   memmap scan read all 8,643,600 masks as raw bytes. All popcounts were 100;
   the Y0-overlap histogram matched the C++ log and tracked K3290 `PSp/16`
   entry-for-entry; a raw-byte dictionary scan of targets reproduced every
   one of the 49,191 C++ membership flags row-by-row.
3. **O6 independent full scan:** `out_p8/independent_numpy_scan.json`:
   34,574,400/34,574,400 popcount100; overlap-with-seed histogram exactly
   equal to C++ log; Python raw-byte target membership 9,915/49,191 and
   row-wise identical to C++ flags.
4. **Actual-Y0 scans:** O2,O3,O4,O5 exhaustive NumPy bitwise-count scans
   over raw bytes (scripts in `src/scan_actual_y0_overlap.py`); O6 root
   independent NumPy scan saved in `out/O6_actual_y0_overlap_scan.json`.
   Every scan total equals the orbit size, all popcounts 100, and zero/one
   counts are zero. Histograms are stored in `results.json`.
5. **Deterministic reruns:** O2,O3,O4,O5 raw binaries were regenerated with
   unchanged enum code for the actual-Y0 scans; each SHA256 exactly matched
   its first-run hash. O4's first complete big35 run and its regenerated
   big35 rerun have the same hash. O6 first run hash equals root's scanned raw.
6. **K3290:** `results["tracked_K3290_crosscheck"]` records exact equality
   of O1 with `histogram_PSp/16` and O2 with `histogram_outer_GSp/16`.
7. **Inside-seed control:** an accidental first attempt seeded from literal
   row0 (which is inside O1) reproduced count 8,643,600, identical target
   flags and identical overlap histogram to O1. Its duplicate raw was deleted.

## 6. SHA-256 of complete raw orbit binaries (all raw deleted after audit)

| orbit | masks | raw bytes | SHA-256 |
|---|---:|---:|---|
| O1 | 8,643,600 | 484,041,600 | `5c9233bd266daa16ad274270235cc7f4d09070ccf8c4d1cea0f7c1b4aa7d4719` |
| O2 | 8,643,600 | 484,041,600 | `2bf067ed713f330b006fb18a5ea4377dd4b9372d92bb4d1aa287108874ec406d` |
| O3 | 8,643,600 | 484,041,600 | `6a8f97b6e3acdd90ee61bea31c2b8acb53e88eec170ee751dce2963491b19899` |
| O4 | 34,574,400 | 1,936,166,400 | `5b4a6cc0cb5255b168d57a84689b0385f1157df7bc8fe5987d2b29ed54743598` |
| O5 | 8,643,600 | 484,041,600 | `bd7281acebce18f9b19bd0c577ff4dce594b0e1cb10c378c1d259504865dc3d2` |
| O6 | 34,574,400 | 1,936,166,400 | `a0772cf8dd2f275560eda6771f4b463e33a73ea6541d68dd269f0c4fc6204000` |

Raw files are BFS-discovery order, not lexicographically sorted. SHA covers
the full raw file; per-orbit hash files and `orbit_raw_sha256.txt` carry the
same values. Hash checks of regenerated O2/O3/O4/O5 matched first runs.

## 7. Resources, limits, audit trail

* Four threads per BFS. Original wall times (BFS / total incl. post-check,
  write and membership): O1 35.532/39.762 s; O2 35.423/39.489 s;
  O3 35.672/39.68 s; O4 166.699/184.596 s (21 layers);
  O5 40.887/45.177 s; O6 157.49/175.588 s (22 layers).
* Small-orbit observed working set ~0.55 GB. Large-orbit peak observed
  working set ~2.18–2.25 GB, above the 2 GB aim, because the exact pool plus
  2^26 hash table for 34,574,400 masks needs it. The host had ~39 GB RAM.
* Peak raw on disk 1.936 GB for one large orbit (plus small assets/logs),
  under the 2.5 GB scratch limit. Raw binaries were deleted after hashing
  and auditing; retained scratch is ~13 MB.
* Partial attempts were not used in any count: K3550 seed hit 9M and then
  19M caps, proving orbit size >19M before the 35M run completed at exactly
  34,574,400; literal H_A row9 hit the 9M cap and was discarded after the
  H_A orbits were obtained from O4 and literal row12.
* The exact size equality of both large orbits to `|PSp|/4` and small to
  `|PSp|/16` is consistent with stabilizer orders 4 and 16. No new
  classification/formal proof of all stabilizers or all PSp orbits is
  claimed.
* K3550/K3561 target membership outside literal known10080 was already
  known; here they are placed explicitly in O4/O6 full PSp orbits.
* Not ruled out: Y0-disjoint covers in any PSp orbit outside these six;
  covers in other orbits generally; any new orbit/asymmetric existence
  beyond the statement that these six target-covering orbits are known
  transports. This work supplies an exact baseline and counterexample to
  treating known10080/orbit39000 as one full PSp orbit, not a global
  nonexistence proof.
