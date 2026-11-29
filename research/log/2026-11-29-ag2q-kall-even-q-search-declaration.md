# Declaration: AG(2,2^e) all-direction complete-cap (k_all) search — q=256 first bounds + q=64/128 search statements (provisional K1420)

- Date: 2026-11-29. Lane: high-speed lane. Single-owner, publish-then-execute.
- HEAD pin at declaration: `528a851e` (main). Provisional K number **K1420** (K1415/K1419-free;
  K1419 likely claimed by the in-flight hyperoval-section lane; per AGENTS.md provisional numbers
  may collide and are renumbered at integration).

## Topic and non-overlap

Narrow the published upper bounds on k_all(q) = min size of a complete cap in AG(2,q)
covering all q+1 directions (K1418: q=64 [13,24], q=128 [18,38]; hyperoval-section lane
corollary gives the universal k_all(q) <= q+2). Scope of this run:

1. **q=256: first ever bounds** — k_all(256) and min-complete-cap(AG(2,256)) were previously
   unbounded from above (no published witness); K1416 covered q<=169 only.
2. **q=16 calibration** — the new search engine must reproduce the known exact k_all(16)=9.
3. **q=64, q=128 search statements** — independent confirmation witnesses at 24 / 39-40 and
   disclosed NOTFOUND search statements below the published minima (not nonexistence claims).

Non-overlap: the in-flight hyperoval-section lane (declaration `6cc949b0`, kit part A
`7a211c5d`) owns the q+2 all-direction theorem and the **AG(2,32) SA/greedy appendix**
(K1418 resume item (a)) — this run does NOT touch q=32. The q17/q19 lane (`6d8497ab`/
`a0f395ca`) is prime q, disjoint. n11 verdict-cache lanes are disjoint (finite-geometry
bookkeeping only, 11x11 UNKNOWN).

## Engine (deterministic, seed-pinned)

`scripts/ksearch.js` (Node, typed arrays). GF(2^e) with the **published moduli and point
labeling** of K1418 `verify_independent.py`: POLYS = {4:0x13, 6:0x43, 7:0x89};
point id = y*q+x; direction d = 0 if dx==0 else 1+dy/dx. q=256 uses modulus **0x11d**
(new, disclosed; no published q=256 labeling exists). Incremental secant bookkeeping
(per-point secant count, per-direction secant count, unattacked pool), with
**from-scratch re-verification (`verifyFull`) of every accepted terminal and every
final witness** (independent recomputation of all secant incidences).

Pipeline: direction-aware greedy terminals (two modes) -> single-removal shrink descent ->
drop-2 regrow -> fixed-k targeted swap-SA. SA energy = N*(q+1-coveredDirs)+U
(one uncovered direction outweighs all unattacked points), temperatures scaled by N,
moves biased toward points covering currently-uncovered directions. All runs pinned by
mulberry32(seed), full parameters in each output JSON.

## Pre-registered runs (params fixed now; outcomes appended honestly regardless)

| tag | e | poly | seed | greedy restarts | SA iters/run | SA runs/k | regrow tries | time budget |
|-----|---|------|------|-----------------|-------------|-----------|--------------|-------------|
| q16_s7  | 4 | 0x13 | 7 | 20000 | 150000 | 20 | 60 | 248s |
| q64_s1  | 6 | 0x43 | 1 | 700  | 400000 | 24 | 60 | 248s |
| q64_s2  | 6 | 0x43 | 2 | 200  | 500000 | 30 | 60 | 248s |
| q64_s3  | 6 | 0x43 | 3 | 120  | 400000 | 40 | 80 | 248s |
| q128_s1 | 7 | 0x89 | 1 | 120  | 200000 | 12 | 40 | 248s |
| q128_s2 | 7 | 0x89 | 2 | 40   | 250000 | 20 | 40 | 248s |
| q256_s1 | 8 | 0x11d| 1 | 30   | 200000 | 10 | 30 | 248s |

## Verification gates (all must PASS before the completion log)

- **G1 (calibration)**: `verify_witness.py` passes the three published K1418 witnesses
  (q16 k=9, q64 k=24, q128 k=38) using the verbatim published `verify_independent.py`.
- **G2 (witnesses)**: every reported witness passes BOTH (a) the published verifier
  (`verify_witness.py`; for e=8 a disclosed digit-wise GF(2^8) checker, same conventions)
  and (b) the engine-internal `verifyFull` re-verification recorded in its run JSON.
- **G3 (lower bound)**: `lb_early.py` (published K1410 Lemma A/B2/C logic verbatim,
  early-stopping) reproduces the published first-admissible-k 12/13/15/18/18/18/20 for
  q=49/64/81/121/125/128/169; the q=256 value it prints is the new lower bound.
- **G4 (determinism)**: fresh rerun of the published pipeline (`fresh_run.sh`) reproduces
  all committed output JSONs byte-exactly.

## Claim policy

- A verified witness of size k at field q gives the rigorous claim **k_all(q) <= k**
  (and min-complete-cap(AG(2,q)) <= k). Witness existence only; no minimality.
- Lower bounds come only from the published lemmas (G3); no new lower bound is claimed.
- SA/greedy NOTFOUND at a given k is a **search statement** (seed/params disclosed),
  never a nonexistence claim.
- 11x11 and all game-theoretic questions remain UNKNOWN and untouched.
