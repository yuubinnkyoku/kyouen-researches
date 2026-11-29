# AG(2,2^e) size-q cap direction dichotomy (K1418 open problem (a))

Experiment dir: `research/experiments/ag2q-evenchar-sizeq-cap-direction-dichotomy-20261129/`
Date: 2026-11-29. Lane: 高速レーン. Declaration log: `research/log/2026-11-29-ag2q-sizeq-cap-direction-dichotomy-declaration.md`.

## Result in one line

For every even q ≥ 4 and every cap S of AG(2,q) of size exactly q: the number u(S) of undetermined directions is 0 or 2 (never 1, never ≥ 3) [PROVEN]; u(S) = 2 iff S ∪ {two infinity points} is a hyperoval (secant-section correspondence) [PROVEN]; u(S) = 2 ⟹ S complete with D = q−1 [PROVEN]. Among all size-q caps of AG(2,4) and AG(2,8) (exhaustive): complete ⟺ u = 2 [EXHAUSTIVE]. Whether a u = 0 size-q cap can be complete stays open for q ≥ 16 (reduced to: no complete q-arc in PG(2,q), q even).

## Files

- `PROOF.md` — full proofs (L1, Theorems A/B/C, Corollaries D/E, Proposition F), claim types, open problems.
- `scripts/capdich.js` — primary implementation. Modes: `enum e` (all caps of AG(2,2^e), with per-k cap/complete counts, size-q u-histogram and joint (u,complete) table, witnesses); `sample e R seed` (R uniform random size-q caps, u-histogram, u0/u2 witnesses); `sa`/`samax`/`samaxw` (simulated annealing minimizing / maximizing u, optional witness init). Conventions identical to K1418 (point id = y·q + x; direction 0 = vertical; moduli 0x7, 0xB, 0x13, 0x25, 0x43, 0x89).
- `scripts/verify_dich.py` — independent verifier (digit-wise GF(2)[t] arithmetic, no code shared with capdich.js): full 2^16 subset census of AG(2,4), joint histogram cross-check, witness checks (cap / u / completeness / S̄ (q+2)-arc via projective determinants / S̄ line census 0-2 only) for q = 4, 8, 16, 32, SA terminal-state checks.
- `scripts/fresh_run.sh` — regenerates every file in `out/` deterministically; run from the experiment root: `bash scripts/fresh_run.sh` prints FRESH-RUN-OK and all outputs must be byte-identical to the published ones (sha256 in MANIFEST-sha256.txt).
- `out/` — all published outputs (json + verify log).
- `DECLARATION.md` — publish-then-execute declaration (copy of the declaration log content).
- `MANIFEST-sha256.txt` — sha256 of every published file.

## Key numbers

- q=4 enum: 1,792 caps; size-4 caps 840: u-hist `[720, 0, 120, 0, 0, 0]`; joint (u,complete): u=0 → 720 incomplete/0 complete; u=2 → 0/120 complete.
- q=8 enum: 9,136,800 caps; size-8 caps 584,640: u-hist `[564480, 0, 20160, 0, ...]`; u=0 → 564,480 incomplete/0 complete; u=2 → 0/20,160 complete.
- q=16 sample (seeds 2+7, 6,000 caps): u-hist `[4593, 0, 1407, 0, ...]`; u=2 → 1,407 complete, 0 incomplete.
- q=32 sample (seed 3, 100 caps, 533,162 rejections disclosed): u-hist `[76, 0, 24, 0, ...]`; u=2 → 24 complete, 0 incomplete.
- samax q=16: from u=0 init best u = 0 (400k iters); from u=2 init accepted = 0 (2M iters, swap-frozen).
- verify_dich.log: 43/43 PASS.

## Calibration and non-duplication

- q=4 and q=8 per-k cap/complete counts are byte-consistent with the published K1418/K1408 censuses (complete {4:120, 6:48}; {6:959616, 8:20160, 10:12544}).
- K1419 (hyperoval-section theorem, declaration 6cc949b0) resolves K1418 open problem (d) with exterior-line sections of size q+2; this experiment is the secant-line companion (size q, u = 2, D = q−1) and resolves the structural half of open problem (a). No other in-flight declaration on main touches this topic (checked at declaration time against HEAD 4373d013).

## Reproduce

```sh
bash scripts/fresh_run.sh          # regenerates out/ byte-identically; prints FRESH-RUN-OK
python3 scripts/verify_dich.py      # prints 43 PASS lines + ALL: PASS
```

Standing disclaimer: 標準11×11空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費 (有限幾何bookkeepingのみ)。
