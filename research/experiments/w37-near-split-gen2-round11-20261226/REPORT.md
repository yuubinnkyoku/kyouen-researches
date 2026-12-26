# Round11 near-split defect across gen2 covers (task-45) — preliminary SA upper bounds

**Bottom line.** No new 2-cover was found; no repair was attempted on the new D=32
candidates (CP-SAT/local-search repair not run: the timebox went to writing a fast
C SA and fixing/independently checking its exporter). The verified result is a
strictly heuristic **upper-bound** scan: the split defect minimum over the
fixed-100 swap space reached **D = 32 (E = 16)** on 10 of 1670 round9 masks and on
146 of 11524 gen2 masks, with **no evaluated coloring below D = 32**. These are
witnessed colorings, not proofs of optimality; D < 32 is not excluded.

## Method

For a 200-line m4 cover C, choose H subset C with |H|=100. Let load_p be the number
of selected lines through point p. Since sum_p(load_p-2)=8*100-2*400=0,
D(H)=sum_p|load_p-2| = 2E with E=sum_p max(load_p-2,0). A 2-cover split is exactly
D=0. `sa_defect.c` runs SA on swaps a in H, b in C\H, with exact O(8) incremental
delta: removing a contributes -1 for each point of a\b currently at load>=3;
adding b contributes +1 for each point of b\a currently at load>=2. Schedule:
2 restarts x 500 000 steps per mask, T0=2.5 -> T1=0.08 geometric, xorshift64 RNG
seeded from mask index and restart, 16 OpenMP threads. Every final best H was
recomputed from scratch in C, and independently recomputed in Python from
`geom.txt` for every one of the 13194 records: **geometry_mismatch=0** (nsel=100,
loads in 0..4, stored histogram/E/D agree with the saved H).

## Verified results

| set | masks | min E | min D | E=16 covers | load histogram at E=16 |
|---|---:|---:|---:|---:|---|
| round9 new all1670 | 1670 | 16 | 32 | 10 | {1:16, 2:368, 3:16} |
| gen2 new all11524 | 11524 | 16 | 32 | 146 | {1:16, 2:368, 3:16} |

Verified E histograms (D=2E):
- round9: `{16:10, 26:1, 30:19, 32:96, 33:24, 34:123, 35:109, 36:232, 37:278, 38:280, 39:233, 40:152, 41:79, 42:28, 43:5, 44:1}`
- gen2: `{16:146, 24:6, 26:17, 29:1, 30:178, 32:622, 33:136, 34:753, 35:709, 36:1579, 37:1813, 38:1913, 39:1672, 40:1176, 41:541, 42:197, 43:59, 44:6}`

The round9 result is consistent with round10 (canonical idx35,128,190,229 among
the canonical835 scan, D=32); our all1670 scan includes both pair members and
finds 10 masks, all loads {1:16,2:368,3:16}. The ten verified round9 hex masks
are in `results_summary.json` (`candidates_E16.r9_hex`).

### Breakthrough-side gen2 breakdown (E=16, 146 masks)

- `NEW_ONLY_vs_known383_and_round9_76`: **77** masks (40 canonical + 37 complements)
  in 4 new-only profile classes: class60 50, class111 11, class116 10, class134 6.
- `round9_profile_match`: 69 masks, class37.
- `known_profile_match`: 0 at E=16 (minimum E=24 there, 4 masks, class138).

E=24 occurs 6 times and E=26 occurs 17 times; exact by-class counts for E<=26 are
in `results_summary.json`, and `gen2_quick_low.json` has all 348 records with E<=30
including the selected H. These lower-E hits were not intensively pushed; a stronger
SA might lower D below32.

## What was NOT done / limits

- All values are heuristic UPPER bounds; no exact minimum or dual lower bound was
  obtained. No free-size scan was run (code exists but unused). No exhaustive claim.
- No CP-SAT mins-Hamming repair and no all-400 local-search repair was run on the
  D=32 colorings, so there is no new2cover, no membership test, no overlap-Y0 test
  beyond the tracked masks (E=16 gen2 masks inherit tracked overlap_Y0/class ids).
- No tracked file edited, no commit; scratch dir 7.67 MB, only new files.

## Suggested next step

Run CP-SAT exact-load repair (round10 `repair_cpsat.py` adapted to these H0) on
the verified E=16 new-only candidates (e.g. classes60/111/116/134), and/or much
longer SA/tabu on the same covers to seek E<16.
