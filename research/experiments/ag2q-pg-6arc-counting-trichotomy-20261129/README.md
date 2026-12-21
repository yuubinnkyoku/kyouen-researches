# ag2q-pg-6arc-counting-trichotomy-20261129 (K1430)

PG(2,q) 6-arc counting theorem + trichotomy, q=8 orbit classification,
exhaustive AG/PG 6-arc censuses for q <= 9, and the q=9 refutation of the
odd-q conic dichotomy. High-speed lane, publish-then-execute; declaration:
`research/log/2026-11-29-ag2q-pg-6arc-counting-trichotomy-K1430-declaration.md`.

## Headline results

- Theorem 1 [PROVEN]: #6-arcs(PG(2,q)) = q^2(q^3-1) C(q+1,5) (q^2-9q+21)/6;
  #5-arcs = q^2(q^3-1) C(q+1,5); #conics = q^2(q^3-1). Directly confirmed by
  exhaustive DFS at q = 5, 7, 8, 9 (3,100 / 1,094,856 / 8,928,192 / 52,009,776).
- q=8 classification [PROVEN/EXHAUSTIVE]: conic 2,747,136 (1 orbit, stab 6),
  hyperoval 4,120,704 (1 orbit, stab 4), complete 2,060,352 = 3 orbits x
  686,784 (stab 24 = S4); every 6-subset of a regular hyperoval lies in
  exactly one regular hyperoval. The Node PG(2,8) DFS complete count matches
  the independent orbit-classification count exactly.
- Odd-q conic dichotomy ("incomplete 6-arc <=> on a conic"): proven TRUE at
  q=7 by exhaustive double-implemented census (incomplete 469,224 = conic-type
  exactly), TRUE vacuously at q=5, REFUTED at q=9 (51,302,160 incomplete vs
  12,383,280 conic-type: 38,918,880 non-conic incomplete 6-arcs).
- PG(2,9) complete 6-arcs: 707,616 = |PGL(3,9)|/60, and ALL of them form a
  SINGLE PGL(3,9)-orbit with setwise stabilizer 60 [PROVEN: frame-incidence
  bookkeeping + canon-set conjugacy, pg9_complete_single_orbit.py].
- AG(2,9) exhaustive census [EXHAUSTIVE]: 26,290,656 6-caps, 357,696 complete,
  25,932,960 incomplete; conic-type 6,259,680 (exactly), all incomplete.
- AG dichotomy at q=7 [EXHAUSTIVE]: incomplete 189,336 = conic-type 197,568
  minus 8,232 (k=6 conics whose affine point set is the whole cap, all
  complete); zero non-conic incomplete AG 6-caps at q=7.
- Declarations prose slips and refuted predictions are disclosed in
  PROOF.md sections 10-11.

## Files

- `gfpg.py` - GF(p^h) table arithmetic, PG(2,q), quadratic forms, linear solve.
- `exp_pg6arc.py` - Lemmas A/B/C, Theorem 1 checks, conic census, q=8 orbit
  classification, q=16/32 sampling. Writes `out/exp_pg6arc.json` (~22 s).
- `census_dfs.js` - Node DFS AG(2,q) census q=5,7,8,9 with completeness.
  Writes `out/census_dfs.json` (~7 s).
- `pg_census_dfs.js` - Node DFS PG(2,q) census q=5,7,8,9 with completeness.
  Writes `out/pg_census_dfs.json` (~11 s).
- `verify_independent.py` - independent Python verification: exhaustive
  PG(2,5)/(2,7) re-census, conic k-distributions q=5,7,9, PG(2,9) sampled
  consistency, complete-arc stabilizers. Writes `out/verify_independent.json`
  (~13 s).
- `pg9_complete_single_orbit.py` - proof that the complete 6-arcs of PG(2,9)
  form one PGL(3,9)-orbit with setwise stabilizer 60. Writes
  `out/pg9_single_orbit.json` (~8 s).
- `PROOF.md` - proofs, census tables, refutation, all disclosed deviations
  and dev bugs.
- `fresh_run.sh` - byte-reproducible rerun of everything (~50 s total).

## Reproduce

    ./fresh_run.sh

All randomness in exp_pg6arc.py is seeded (fixed seeds); the censuses are
pure counting. `out/*.json` are the exact outputs of the published run.
The two `failed: 1` entries in census_dfs.json / pg_census_dfs.json are the
q=9 pre-registered (conjecture-based) expectations that the machine refuted;
they are the documented refutation, not errors: calibrations q=5/7/8 (and the
q=9 totals) all pass.

## Status of standard-board lines

11x11 standard empty board, 19 roots, two-stone root, third move, S2, closure
classes: all remain UNKNOWN. No verdict consumed. This kit is q-ary
projective-plane bookkeeping feeding the arc/cap structure lane.
