# Round26 report: closest-pair component flips of known10080 are an exhaustive negative

Scope: scratch-only (`scratch/closest-flips-round26/`), no commits, no tracked edits. Task-122.

## Result

The proposed B-orbit component-flip attack produces **no candidate covers at all** from the known 10080
B-fixed 2-covers, because every pair's signed difference `d=t-s` has connected support, even under the
finer cross-sign adjacency. Exhaustively:

* `C(10080,2) = 50,798,160` unordered pairs.
* All-support intersection graph: 50,798,160 connected, 0 disconnected, 0 non-B-stable components.
* Cross-sign intersection graph: 50,798,160 connected, 0 disconnected, 0 non-B-stable components.
* Closest pairs: max overlap 76 (symmetric difference size 48, trade volume a=24), 5712 pairs.
  Next nonzero overlaps 72 (12096 pairs), 68 (1512), 67 (2688), 65 (1344), 64 (10080), ...
  Minimum overlap is 1. Full histogram in `histogram.txt`.
* No candidate flips, no spwalk runs, no new cover/orbit. A connected component equals the whole support;
  flipping it from s gives t, from t gives s, both literal known covers. The connected support is
  automatically B-invariant (B preserves d and its signs because s,t are B-fixed), so the "non-B-stable
  component" case never occurs.

## Definitions checked

`s,t` are 100-line 2-cover masks (each point load exactly2). `M_d = N d = 0` with `d=+1` on `t\\s` and
`d=-1` on `s\\t`. Two decomposition graphs on the 2a support lines:

1. **All-support**: lines adjacent if they share a point (`H = N^T N - 8I`).
2. **Cross-sign**: lines adjacent only if they share a point and have opposite signs in d. At every point
   with support lines, plus and minus counts are equal and positive, so incident support lines span a
   complete bipartite subgraph and are all in one component.

In both graphs each point's support lines lie in one component; summing `N d=0` over a component gives
balance (`N d_C=0`), so components are signed trades. These are the natural/sufficient component
decompositions; the literal task's all-support graph is case1. Since both graphs are connected for all
50,798,160 pairs, neither yields a proper component.

## Computation and audit trail

* `build_assets.py`: parse tracked orbit_closure mask_hex, verify it matches tracked `S_known.npy` rows
  (10080/10080), verify sizes100, loads `{2:400}`, B-fixedness (line_perm_B involution, 8 fixed lines),
  rebuild/check H, write binary assets.
* `pairs.cpp` / `pairs.exe`: 7-word uint64 bitset overlap histogram over all pairs; `pairs=50798160`,
  max overlap76 in 0.17 s; `nearest_ov76.tsv` dump of 5712 nearest pairs.
* `analyze.cpp` / `analyze.exe`: slower early implementation, cumulative thresholds >=45 all single stable
  component (cross-check; `ov*_summary.txt`).
* `fastdecomp.cpp` / `fastdecomp.exe`: all pairs in two passes (overlaps45..100 and0..44), bitset BFS on
  all-support adjacency; every pair `nc=1`; totals in `fast_ge45.txt`+`fast_lt45.txt` sum to 50,798,160 with
  50,798,160 connected. No disconnected pairs => no B-permuted components and no nonstable component.
* `fastcross.cpp` / `fastcross.exe`: same full scan with opposite-sign-only adjacency; all connected,
  outputs `cross_ge45.txt`+`cross_lt45.txt`. Candidate-emission code path exists but was never triggered.
* `verify.py`: independent Python integer-bitset connectivity on a separate adjacency list built from H:
  400 uniform random pairs, 60 targeted low-overlap pairs (overlaps1..8), and all 5712 nearest ov76 pairs
  pass connected for both graphs; nearest pairs B-stable and flip==t with loads `{2:400}`.
* `spwalk.exe` compiled with `g++ -O3 -fopenmp` from tracked `w37-bfixed-census-round17-20261226/src/spwalk.c`; tracked transvection table SHA256 verified as
  `864964C94B0E574B616F2F30A38A2EFD46E6E2F4C83568874EBF8989300417B1`. Not invoked because candidate list is empty.

## Limits

Exhaustive only for pairs of the literal known10080 B-fixed masks and the two component graphs. Connected
support does not by itself forbid a conformal balanced sub-trade not aligned with incidence components;
finding such sub-trades is a different optimisation and was not attempted. No claim about non-B-fixed
transports outside this census, other 2-cover families, or m4 covers. No timeout/bounded status: scans
completed with full counts.
