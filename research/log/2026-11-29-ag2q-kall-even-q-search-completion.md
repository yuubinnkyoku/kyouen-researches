# Completion: AG(2,2^e) k_all search — q=256 first bounds [25,62], q=16 calibration, q=64/128 search statements (K1420)

- Date: 2026-11-29. Lane: high-speed. Declaration: `d5910716`
  (`research/log/2026-11-29-ag2q-kall-even-q-search-declaration.md`, HEAD pin
  `528a851e`). Kit: `cb1ad15e` + byte-exact republish fix `4c671b5e`
  (`research/experiments/ag2q-kall-even-q-search-20261129/`, 16 files,
  MANIFEST-sha256.txt). 11x11 and all game-theoretic questions UNKNOWN.

## Pre-registered runs executed (all 7, params as declared)

| tag | best k | outcome |
|---|---|---|
| q16_s7  | 9  | exact k_all(16)=9 reproduced (greedy 12/20000 terminals at 9); SA at 8 NOTFOUND, bestE 6 |
| q64_s1  | 24 | witness (independently verified); SA at 23 NOTFOUND 8 runs, bestE 2 |
| q64_s2  | 24 | witness; SA at 23 NOTFOUND 7 runs, bestE 2 |
| q64_s3  | 25 | witness; SA at 24 NOTFOUND 8 runs, **bestE 1** (all 65 dirs covered + 1 unattacked point; metastable near-miss) |
| q128_s1 | 39 | witness; SA at 38 NOTFOUND 5 runs, bestE 1 |
| q128_s2 | 39 | witness; SA at 38 NOTFOUND 4 runs, bestE 1 |
| q256_s1 | 62 | **first witness ever for q=256**; SA at 61 NOTFOUND 2 runs, bestE 1 |

## Gates

- **G1 PASS**: verify_witness.py passes the three published K1418 witnesses
  (q16 k=9, q64 k=24, q128 k=38).
- **G2 PASS**: all 7 fresh witnesses PASS verify_witness.py
  (arc/complete/D=q+1/all_dirs) and the engine-internal verifyFull recorded in
  each run JSON (q256: complete=true D=257).
- **G3 PASS**: lb_early.py reproduces first-admissible-k 12/13/15/18/18/18/20
  for q=49/64/81/121/125/128/169 and gives **25 for q=256**.
- **G4 PASS with disclosed deviation**: fresh_run.sh q16_s7 reproduces
  out/run_q16_s7.json byte-exactly after deleting exactly the two fields
  `wall_ms` (wall clock) and `tag` (construction). Deviation from the
  declaration's literal wording ("all committed output JSONs"): the six other
  runs hit their wall-clock budgets, so their recorded SA-run counts are
  machine-timing dependent and byte-exact reruns are not asserted for them;
  their correctness rests on G2 independent verification. Disclosed in the
  kit README too.

## Claims (per the declared claim policy)

- **k_all(256) ∈ [25, 62]** and min-complete-cap(AG(2,256)) ≤ 62. NEW: q=256
  previously had no published upper bound (K1416 covered q ≤ 169).
- q16: engine calibration only (exact value already known).
- q64: witness 24 confirms the published upper bound; unchanged [13,24].
  NOTFOUND at 23 is a search statement (2 seeds x ~350k-500k iters), not
  nonexistence.
- q128: witnesses at 39 do not improve the published 38; unchanged [18,38].
  NOTFOUND at 38 is a search statement.
- The repeated SA energy-1 plateaus (q64 k=24 s3, q128 k=38, q256 k=61) —
  all directions covered with exactly one unattacked point — are recorded as
  a reproducible structural observation of near-misses, not optimality
  evidence.

## Publication note

kit commit `cb1ad15e` uploaded scripts/lb_early.py and
scripts/verify_witness.py with three/four blank lines missing (transport
transcription loss, no semantic change); `4c671b5e` republished both
byte-exact per MANIFEST. Fetch-back verified all 15 files (13 via raw CDN
sha256 + the 2 republished files via commit blob sha
3cad9ba2.../b9a07489..., both equal to the MANIFEST values).

## Next candidates (high-speed lane)

- q64: does a 23-cap exist? (SA bestE 2 suggests gap; structured init or
  longer SA could settle the witness side either way.)
- q128: ≤38 confirmation by an independent engine, or a 37 search.
- q256: improve 62 (SA at 61 reached E=1 quickly; a targeted "fix the last
  unattacked point" move operator may break the plateau).
- Structure: the E=1 plateau shape (all dirs covered, 1 unattacked point) is
  candidate for a lemma: near-miss witnesses concentrate there.
