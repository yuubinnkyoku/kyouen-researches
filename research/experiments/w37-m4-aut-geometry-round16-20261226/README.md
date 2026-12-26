# m4-aut-geometry-round16 — high-order graph Aut = geometric A5/S4 symmetries

Scratch-only (gitignored), no commits, no tracked edits. Lead may curate/commit.
Task-72. Fields: F7, W(3,7) as built by tracked `w37-3ovoid-plane-20261205/wplane.py`,
alternating form `J` below. All geometry/cover verifications are re-done here.

## Headline (exact)

All **22** tracked explicit m4 covers with graph `|Aut| >= 12` (the 20 high-order masks of
`r10only82`: ten order60 + ten order24; plus the two order24 brand-new masks of `r11new236`)
have their **entire abstract line/incidence graph automorphism group H realised by projective
matrices M in PGSp(4,7)**. In fact every element is in PSp(4,7) up to scalar (`M^T J M = lambda J`,
lambda a square in {1,2,4}). **No exotic/non-geometric high-order automorphism was found.**

| degree | masks | pairs | abstract H | element orders | all elements geometric |
|---:|---:|---:|---|---|---|
| 60 | 10 | 5 | **A5** | `{1:1, 2:15, 3:20, 5:24}` | 60/60 each mask |
| 24 | 12 | 6 | **S4** | `{1:1, 2:9, 3:8, 4:6}` | 24/24 each mask |
| total | 22 | 11 | | | **888/888 elements** |

Order60 masks: `r10only82` idx `7,12,15,19,22,59,62,66,69,74` (6 `closure_extra12` + 4 `base162`).
Order24 masks: `r10only82` idx `21,26,29,32,38,43,49,52,55,60` (8 `base162` + 2 `closure_extra12`)
and `r11new236` idx `42,193` (one brand-new complement pair, classes 34/35).
Every element has a unique reconstructed projective matrix (normalised first nonzero entry = 1)
with `M^T J M = lambda J`, lambda nonzero; the group action on the 400 projective points agrees
with the graph-Aut point permutation on all 400 points. Hence
`Stab_PGSp(4,7)(C) = H = Aut_graph(C)` exactly for these covers.

These high-order masks are outside the tracked earlier explicit sets (r10only82 derivation:
outside `known27480 U round9new1670 U gen2_11524 U r11new236`; r11new236 pair is brand-new), so
they are explicit symmetric m4 covers with A5/S4 stabilisers, not previously counted in the
invariant-profile catalogs. (Curation/interpretation of novelty vs other tracked catalogs is left
to lead; this directory only certifies geometry and orbits.)

## H-invariant 2-cover test: exact negative

- A5 covers: H has **14 orbits** on all 400 isotropic lines, size multiset `{5^2,20^6,30^3,60^3}`;
  C is a union of 7 orbits.
- S4 covers: H has **25 orbits**, size multiset `{2^1,6^1,8^7,12^4,24^{12}}`; C is a union of
  12 or 13 orbits.
- CP-SAT on orbit indicators (`sum_o cnt[o,p] y_o = 2` for all p) is **INFEASIBLE/exhausted**:
  **0 H-invariant 2-covers for all 22 covers**. No positive to notify.
- Exact minimum defect `sum_p |load_p - 2|` over H-invariant line subsets is **80** for every one
  of the 22 covers (CP-SAT OPTIMAL). Independently brute-forced all `2^14` orbit subsets for all
  10 A5 covers: min defect 80, zero exact 2covers. The 22 reported defect-80 subsets were directly
  recomputed from their lines. (S4 rows: CP-SAT proof only; 25 orbit variables.)

This is a negative only for **full-H-orbit invariant** 2covers; smaller-subgroup invariant and
arbitrary 2covers are outside this test. No claim here about splitting C by arbitrary halves.

## Files / reproduce

Scripts: `common.py` (verbatim tracked round12 helper), `analyze_high.py`,
`analyze_new236_high.py`, `orbit_2cover.py`, `summarize_results.py`.

Results: `results/summary.json`, `results/high_order_summary.tsv`,
`results/generators_and_groups.json` (explicit normalised generator matrices for every mask).
Full evidence: `work/high_order_geometry.json` (20 r10only82 masks, all elements, all matrices),
`work/high_order_geometry_new236.json`, `work/orbit_2cover_results.json`, `work/analyze.log`,
`work/orbit.log`.

```
python scratch/m4-aut-geometry-round16/analyze_high.py
python scratch/m4-aut-geometry-round16/analyze_new236_high.py
python scratch/m4-aut-geometry-round16/orbit_2cover.py
python scratch/m4-aut-geometry-round16/summarize_results.py
```
Total directory ~3 MB. See `REPORT.md` for matrix examples, method, validation and limits.
