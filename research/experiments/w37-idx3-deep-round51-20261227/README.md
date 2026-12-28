# Round51 partial idx3 structural exploration (interrupted by QUOTA — no closure)

This directory preserves the partial analysis produced by the Round51 `idx3-deep51`
worker before it was stopped by a platform QUOTA failure (~18:35 JST, 18 files incl.
a 13.9 MB candidate matrix excluded from tracking). It is a partial exploratory
record, not a proof or an established theorem.

## What is preserved / observed

- `mm_struct.py` / `mm_struct.out` / `mm_footprints.json` enumerate the 36 MM
  neutral lines, the 144 degree-7 MM points, the MM 6×6 grid rows/columns, and the
  Eo/S/Z neighbour triples on MM points. Observed:
  - every one of the 36 MM identities has neighbour triple (8 Eo + 8 S + 8 Z, each
    weight 1) and points equal to the MM points on h2[j];
  - MM rows: (0,3),(0,5),(1,2),(1,4),(2,4),(3,5);
  - MM columns: (6,8),(6,11),(7,9),(7,10),(8,11),(9,10);
  - footprint statistics and row/column-equation weight histograms are in
    `mm_struct.out` and `mm_footprints.json` (e.g. each row equation has 84 lines
    with weight histogram Eo2:24, S1:24, S2:12, Z2:24, max weight 2, sum 144).
- `explore.py` / `explore.out`: geometry dictionary and census P distribution
  (all 37,296 masks; row sums 96; residual point equations hold on census).
- `foot_class.py` / `foot_class.out`: incomplete class-footprint experiment; the
  script raised `ValueError: too many values to unpack` and produced no conclusion.
- `linecuts_validation.json`, `newcuts_validation.json`, `refined_cuts_validation.json`
  and the model snapshots are copies of the Round49/50 validated inputs.

No contradiction, new cut, UNSAT proof, or feasible model was established by this
partial analysis. The most useful deliverable from Round51's math lane remains the
1,140 line-local identities (tracked in K3625/`w37-idx15-mm7-math-round50-20261227`)
which were actually integrated and validated in Round52
(`w37-mm-1140-round52-20261227`).
