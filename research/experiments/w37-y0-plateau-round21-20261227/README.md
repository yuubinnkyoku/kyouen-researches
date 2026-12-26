# scratch/y0-plateau-round21 — task-95 exact CP-SAT local neighborhoods (fixed-Y0)

New gitignored scratch only. No tracked edits, no commits. Reporter: teammate
`y0-plateau`; task-95. Full evidence: `REPORT.md`; aggregates:
`results_summary.json`; independently revalidated per-row results:
`results.json` / `analyze_out.txt`.

## Result in one line

**No E=0 witness, no E<16 state was found (global problem still open).** Exact
OR-Tools CP-SAT proves the four round18 E16 masks are exact local minima at
**E=16** in their defect-touch neighborhood (k=28 free lines) and for E16:0 up
to k=68 with only 32 lines fixed; 17 representative E24 seeds are exact local
minima at **E=24** in touch neighborhoods k=29–43. The exact reoptimization
returned **3 new E24 plateau masks** beyond the 2,937-mask round19 census
(2,940 observed E24 masks), all E=24, none below 16.

## Exact counts (46 valid solve rows; 2 harness-error rows excluded and rerun)

| category | rows | outcome |
|---|---:|---|
| E16 fixedF touch k28, all 4 distinct seeds, optimize | 4 | 4 OPTIMAL, objective=bound=16, returned seed |
| E16 fixedF touch k28, E=0 decision | 4 | 4 INFEASIBLE (<0.5 s each) |
| E16 fixedF touch k28, E<=14 decision | 1 | INFEASIBLE (E16:0, 1.87 s) |
| E16:0 fixedF touch+extras n=2,4,8,16,24,32,40 (k=30..68) | 7 | 7 OPTIMAL, objective=bound=16, returned seed |
| E16:0 fixedF extras n=48,56,64,72 (k=76..100) | 4 | FEASIBLE incumbent 16, dual bound 10,0,0,0 (not proven; k=100 is full problem) |
| E16:0 full exchange ball k=3,6,10 | 3 | 3 OPTIMAL, objective=bound=16, returned seed |
| E16:0 full exchange k=8 | 1 | FEASIBLE incumbent 16, bound 4 (inconclusive) |
| E24 fixedF touch (17 seeds: round19 example + 8 round18 + 8 GLS outside-D) | 17 | 17 OPTIMAL, objective=bound=24; k=29–43; 14 alternate E24 masks returned, 3 new beyond round19 |
| E24 fixedF touch k31 report example, E<=22 decision | 1 | UNKNOWN (superseded by OPTIMAL 24 optimization above) |
| E24 report example exchange k=3,4,5,6 E<=22 decision | 4 | 4 UNKNOWN at 70 s (inconclusive) |

Status totals: 31 OPTIMAL, 5 FEASIBLE, 5 INFEASIBLE, 5 UNKNOWN. Sum of solver
wall times 1210 s on 16 cores; every returned hex was independently decoded and
recomputed (E/hist match; global min returned E=16; 0 hits E=0; 3 E24 new).

### Three new E24 plateau masks (full hexes, seeds, removed/added line ids in `results_summary.json`)

1. `074088844126480a180d004608c2430060218a0886041645023805108220330911040602452128208a089014c60432008a40`
   (from round18 E24 seed, removed local 205/orig271, added local163/orig214)
2. `0d248886013009129015049404c260824040b2019402908608248c2012822181292024034223014108a0900e430131040a04`
   (from round18 E24 seed, removed local48/orig57, added local294/orig392)
3. `0c248886013009129015009404d260824040b2019402908608248c201282218129202403422b014108a0900e430131040a04`
   (from GLS outside-D E24 seed, removed local0/orig1 &147/orig192, added local79/orig99 &221/orig292)

All three: E=24, load histogram {1:12,2:376,3:12}; absent from rebuilt round19
2,937 E24 census and from tracked round18/19 files. "New observed" only.

## Honest limits

Exact statements apply only to the stated restricted neighborhoods, deterministic
extra-line samples and 17 E24 seeds. E=0 is not excluded globally; k=76–100 E16
runs and E24 exchange k3–6 were inconclusive. Side `rank_probe.py`: full/free
incidence rank is 225 over GF(2) and mod six primes (kernel dims 175/75), so no
simple linear uniqueness argument rules out E=0. No SAT/DRAT proof; no E0 list.

## Reproduce / key files

See `REPORT.md` §7. Model: `cpsat_local.py`; geometry: `geom.py`; batch driver:
`run_batch.py`; raw outputs: `smoke.jsonl`, `stage1*.jsonl`, `stage2.jsonl`,
`stage3.jsonl`, `e24_batch1.jsonl`, `e24_batch2.jsonl`, `largek.jsonl`;
independent audit: `analyze_results.py` → `analyze_out.txt`, `results.json`,
`results_summary.json`.
