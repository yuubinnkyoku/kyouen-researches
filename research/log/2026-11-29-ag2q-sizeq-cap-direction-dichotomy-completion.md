# Completion: AG(2,2^e) size-q cap direction dichotomy (K1418 open problem (a), structural half)

- Date: 2026-11-29. Lane: 高速レーン. Declaration: `research/log/2026-11-29-ag2q-sizeq-cap-direction-dichotomy-declaration.md` (commit 1833c211, HEAD pin 4373d013).
- Kit published: `research/experiments/ag2q-evenchar-sizeq-cap-direction-dichotomy-20261129/` (commit 255da0fa, 15 files).
- Knowledge item: `research/knowledge/items/K1421-ag2q-sizeq-cap-direction-dichotomy.md`.

## What was executed after the declaration (publish-then-execute)

1. **Fetch-back verification**: all 14 MANIFEST files fetched back from main and sha256-compared against `MANIFEST-sha256.txt`: **14/14 byte-exact, 0 mismatch**.
2. **Fresh run from the published kit**: fetched-back `scripts/` copied to a scratch dir, `out/` deleted, `bash scripts/fresh_run.sh` → **FRESH-RUN-OK**, all 8 output files regenerated **byte-identical** to the published `out/` (enum q4/q8, samples q16 s2/s7, q32 s3, samax s5, samaxw-from-u2 s5, verify_dich.log). `verify_dich.log`: 43/43 PASS, `ALL: PASS`.
3. No deviation from the declared claims. No new search was added to the kit beyond the declared sampling/SA runs (the q=32 sample R=100 seed 3 was declared; its 533,162 rejections are disclosed in the output).

## Result summary (unchanged from declaration; see kit PROOF.md for full proofs)

- [PROVEN, universal, elementary] Theorem A: size-q cap ⟹ u ≤ 2. Theorem B: u = 2 ⟹ complete, D = q−1. Lemma L1: (q+2)-arcs in PG(2,q) even have no tangents. Corollary D: u ∈ {0,2}. Corollary E: u = 2 ⟺ hyperoval secant-section (secant-line companion of K1419's exterior-line theorem).
- [PROVEN, classical-cited] Theorem C: u = 1 impossible (Segre nucleus theorem cited; elementary sub-facts proved in kit).
- [PROVEN] Proposition F: complete size-q cap with u = 0 would be a complete q-arc of PG(2,q); K1418 (a) in full ⟺ "PG(2,q), q even, has no complete q-arc" (odd q: settled classically by Segre's q-arc-in-conic theorem; even q: open here).
- [EXHAUSTIVE] q=4: 1,792 caps; size-4: u-hist [720,0,120,0,0,0], complete ⟺ u=2 (720 u0 all incomplete; 120 u2 all complete). q=8: 9,136,800 caps; size-8: u-hist [564480,0,20160,0,...], complete ⟺ u=2. u=1 and u≥3 exactly zero in both censuses. Per-k calibration identical to K1418/K1408.
- [HEURISTIC] q=16 sampling 6,000 caps (seeds 2/7): 1,407 u2 all complete, 0 u2 incomplete; q=32 sampling 100 caps (seed 3): 24 u2 all complete. SA landscape: u=0 basin frozen under u-maximizing single swaps from u=0 init (400k iters); u=2 complete caps swap-frozen (2M iters, 0 accepted).
- Open (this experiment): u=0 ⟹ incomplete for q ≥ 16 (Proposition F reduction); structure of u=0 caps; odd-q analogue.

## Standing disclaimer

標準11×11空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費 (有限幾何bookkeepingのみ)。
