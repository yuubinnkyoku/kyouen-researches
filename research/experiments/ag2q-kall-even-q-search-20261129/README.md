# AG(2,2^e) all-direction complete-cap search: q=256 first bounds, q=64/128 search statements (2026-11-29)

Declared in `research/log/2026-11-29-ag2q-kall-even-q-search-declaration.md`
(commit `d5910716`, HEAD pin `528a851e`, provisional **K1420**). Single-owner,
publish-then-execute: this kit is the execution results of the pre-registered
run table. Lane: high-speed. 11x11 and all game-theoretic questions remain UNKNOWN.

## Results

| field q | run(s) | best k | claim |
|---|---|---|---|
| 16  | q16_s7 (seed 7)  | 9  | reproduces the known exact k_all(16)=9 (engine calibration); SA at k=8 NOTFOUND, best energy 6 |
| 64  | q64_s1/s2/s3     | 24, 24, 25 | witnesses confirm the published upper bound k_all(64) <= 24 (K1418); SA at k=23 NOTFOUND in 15+ runs (bestE 2); seed 3 SA at 24 plateaued at energy 1 (all 65 directions covered + 1 unattacked point) |
| 128 | q128_s1/s2       | 39, 39 | witnesses at 39 (published minimum is 38, not improved); SA at k=38 NOTFOUND in 9 runs, bestE 1 |
| 256 | q256_s1 (seed 1) | 62 | **first ever witness: k_all(256) <= 62 and min-complete-cap(AG(2,256)) <= 62**; SA at k=61 NOTFOUND (bestE 1) |

Combined with the Lemma A/B2/C lower bound (G3, `scripts/lb_early.py`,
published K1410 logic verbatim, early-stopping):

- **k_all(256) ∈ [25, 62]** (first bounds for q=256; previously no upper bound existed).
- k_all(64) ∈ [13, 24] and k_all(128) ∈ [18, 38] are unchanged (no improvement,
  witnesses and NOTFOUND search statements only).

## Claim policy (as declared)

- A verified witness of size k gives rigorously k_all(q) <= k (existence only,
  no minimality). q=256 witnesses are verified by the disclosed digit-wise
  GF(2^8) checker (`scripts/verify_witness.py`, no published q=256 labeling
  exists; the modulus 0x11d is new and disclosed).
- Lower bounds come only from the published lemmas (G3); no new lower bound.
- SA/greedy NOTFOUND at a given k is a **search statement** (seed and params
  disclosed in each output JSON), never a nonexistence claim.
- The energy-1 plateaus at (q64, k=23/24) and (q128, k=38), (q256, k=61) are
  observations of metastable near-misses, not evidence of optimality.

## Contents

- `scripts/ksearch.js` — deterministic search engine (Node; GF(2^e) log/exp with
  the published K1418 moduli and point labeling, point id = y*q+x, direction
  d = 0 if dx==0 else 1+dy/dx; direction-aware greedy -> shrink -> drop-2
  regrow -> fixed-k targeted swap-SA; mulberry32(seed)-pinned; `verifyFull`
  from-scratch re-verification of every terminal and final witness).
- `scripts/verify_witness.py` — independent witness verifier. For e<=7 it
  imports the published K1418 `third_party/verify_independent.py` (verbatim);
  for e=8 it uses a new digit-wise GF(2^8) checker (disclosed as new).
- `scripts/lb_early.py` — Lemma A/B2/C first-admissible-k lower bounds
  (published K1410 logic verbatim, early-stopping; calibrates against
  12/13/15/18/18/18/20 for q=49/64/81/121/125/128/169).
- `scripts/fresh_run.sh` — G4 determinism rerun (see below).
- `out/run_*.json` — the 7 pre-registered run outputs (full search history,
  params, witnesses, engine-internal verifyFull results).
- `out/fresh/run_fresh_q16_s7.json` — G4 rerun output.
- `MANIFEST-sha256.txt` — sha256 of every file in this kit.

## Gates

- **G1 PASS**: `verify_witness.py` passes the three published K1418 witnesses
  (q16 k=9, q64 k=24, q128 k=38; the last is the published minimum witness).
- **G2 PASS**: all 7 fresh witnesses pass `verify_witness.py`
  (arc=True complete=True D=q+1 all_dirs=True) AND the engine-internal
  verifyFull recorded in each run JSON.
- **G3 PASS**: `lb_early.py` reproduces 12/13/15/18/18/18/20 for
  q=49/64/81/121/125/128/169 and prints **25 for q=256** (new lower bound).
- **G4 PASS (with disclosed normalization)**: `fresh_run.sh q16_s7` reruns the
  pipeline with the pinned pre-registered params and reproduces
  `out/run_q16_s7.json` byte-exactly after deleting the two fields
  `wall_ms` (elapsed wall clock, impossible to reproduce) and `tag`
  (differs by construction: `fresh_q16_s7`). q16_s7 is the run that
  completed its entire pre-registered work inside the time budget, so it is
  the fully deterministic one; the other runs hit their wall-clock budgets,
  so their recorded SA-run counts depend on machine timing and a byte-exact
  rerun is not asserted for them (their witnesses are covered by G2
  independent verification instead). This deviation from the declaration's
  literal "all committed output JSONs" is disclosed here and in the
  completion log.

## Reproduce

```
node scripts/ksearch.js --e 8 --poly 0x11d --seed 1 --greedy 30 --saiters 200000 \
  --saruns 10 --regrow 30 --time 244000 --tag q256_s1
python3 scripts/verify_witness.py out/run_q256_s1.json
python3 scripts/lb_early.py
bash scripts/fresh_run.sh q16_s7
```
