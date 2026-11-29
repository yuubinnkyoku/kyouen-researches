# Declaration: AG(2,2^e) size-q cap direction dichotomy — K1418 open problem (a), structural half

- Date: 2026-11-29. Lane: 高速レーン (finite-geometry bookkeeping only). Single-owner for this experiment: this session.
- HEAD pin at declaration: `4373d013` (main HEAD at declaration time).
- Experiment dir (to be published): `research/experiments/ag2q-evenchar-sizeq-cap-direction-dichotomy-20261129/`.
- Overlap check: hyperoval-section lane (declaration 6cc949b0, kit 7a211c5d/94a5fecb, K1419) owns K1418 open problem (d) — exterior-line q+2 all-direction sections; this experiment is the secant-line companion on open problem (a) (size-q caps). K1420 lane (k_all q256 bounds, e18c7ee3) owns k_all search. n11 lane owns 11x11 bookkeeping. q17/q19 lane owns prime-q k8 exhaustion. No other in-flight declaration on main touches the size-q direction dichotomy. K1421 number is provisional per AGENTS.md.

## Claim to be published (claim-type labels per repo convention)

Setup: q = 2^h, h ≥ 2; AG(2,q) ⊂ PG(2,q) with line at infinity ℓ_∞; conventions identical to K1418 (point id = y·q+x, direction 0 = vertical, 1+slope; moduli 0x7, 0xB, 0x13, 0x25, 0x43, 0x89). u(S) = number of undetermined directions of a cap S (direction d undetermined ⟺ every line of direction d meets S in ≤ 1 point).

1. **Lemma L1 [PROVEN, elementary]**: any (q+2)-arc of PG(2,q), q even, has no tangents (every line meets it in 0 or 2 points).
2. **Theorem A [PROVEN, universal]**: every size-q cap S of AG(2,q), q ≥ 4, has u(S) ≤ 2. (Proof: u ≥ 3 would make S ∪ {∞₁, ∞₂} a (q+2)-arc; L1's 0-or-2 property forces every line of a third undetermined direction to miss S entirely — impossible since S is nonempty on those lines.)
3. **Theorem B [PROVEN, universal]**: u(S) = 2 ⟹ S complete, with D(S) = q−1. (Every external AG point lies on (q+2)/2 secants of S̄, of which ≥ q/2−1 ≥ 1 carry two affine points of S.)
4. **Theorem C [PROVEN, classical-cited]**: u(S) = 1 is impossible. (S ∪ {∞₁} is an oval whose tangent at ∞₁ is ℓ_∞; by the classical Segre nucleus theorem for even q the tangents are concurrent at n ∈ ℓ_∞, n = ∞₂ for a second direction; every line through n is a tangent, so every line of direction d₂ meets S in exactly one point: d₂ undetermined, contradiction. The nucleus theorem is cited, not re-proved; the elementary sub-fact that each oval point has exactly one tangent is proved in the kit.)
5. **Corollary D [PROVEN]** (dichotomy): u(S) ∈ {0, 2} for every size-q cap; u = 2 ⟹ complete, D = q−1.
6. **Corollary E [PROVEN]** (hyperoval secant-section correspondence): u(S) = 2 ⟺ S̄ = S ∪ {∞₁,∞₂} is a hyperoval of PG(2,q) and ℓ_∞ is a secant of S̄ meeting it exactly in {∞₁, ∞₂}; conversely any hyperoval H and any secant ℓ give an AG = PG∖ℓ size-q cap S = H∖ℓ with u = 2 (undetermined directions exactly those of ℓ∩H), complete, D = q−1. This is the secant-line companion of K1419's exterior-line theorem (same object class, opposite section type).
7. **Proposition F [PROVEN]** (reduction of the open half): a complete size-q cap with u = 0 would be a complete q-arc of PG(2,q); hence K1418 (a) in full is equivalent to "PG(2,q), q even, admits no complete q-arc" (for q odd the analogue is false-and-known: Segre's theorem puts every q-arc in a conic, so none is complete).
8. **[EXHAUSTIVE]** q=4: all 1,792 caps enumerated; among 840 size-4 caps u-hist `[720, 0, 120, 0, 0, 0]`, joint (u, complete): u=0 → 720/0, u=2 → 0/120; **complete ⟺ u=2 among size-4 caps**; u=1 and u≥3 exactly zero. q=8: all 9,136,800 caps enumerated; among 584,640 size-8 caps u-hist `[564480, 0, 20160, 0, ...]`, joint: u=0 → 564,480/0, u=2 → 0/20,160; **complete ⟺ u=2 among size-8 caps**; u=1 and u≥3 exactly zero. Calibration: per-k cap/complete counts identical to published K1418/K1408 censuses (complete {4:120, 6:48}; {6:959616, 8:20160, 10:12544}).
9. **[HEURISTIC, sampling]** q=16: 6,000 uniform random size-16 caps (seeds 2, 7): u-hist `[4593, 0, 1407, 0, ...]`; all 1,407 u=2 caps complete, 0 u=2 incomplete. q=32: 100 random size-32 caps (seed 3, 533,162 rejections): u-hist `[76, 0, 24, 0, ...]`; all 24 u=2 complete, 0 incomplete. These are samples, not censuses.
10. **[HEURISTIC, SA landscape]** u-maximizing annealing on size-16 caps: from a u=0 init, best u over 400k iters is 0; from a u=2 complete init, 2M iters with 0 accepted swaps (swap-frozen local maximum). Observation only.

NOT claimed: u=0 ⟹ incomplete (open for q ≥ 16; reduced by Proposition F to complete q-arc nonexistence in PG(2,q) even). Sampling and SA results are not universal statements.

## Scratch disclosure (already executed locally, before this declaration)

- `capdich.js` (Node, bitwise GF, conventions calibrated byte-level against K1418 per-k counts) produced: q4/q8 full enums (joint tables above), q16 samples seeds 2/7, q32 sample seed 3, samax runs seeds 5. All deterministic given seeds; a fresh run after publication must reproduce every output byte-identically (FRESH-RUN-OK verified locally once; will be re-run after publication).
- `verify_dich.py` (Python, digit-wise GF(2)[t] arithmetic, no shared code): independent 2^16 full-subset census of AG(2,4) reproducing the joint (u, complete) histogram `[720,0]/[0,120]` (double-computed), witness checks for q=4/8/16/32 (cap, u, completeness, S̄ (q+2)-arc via projective 3×3 determinants, S̄ full line census 0/2-only), both SA terminal states: 43/43 PASS, `ALL: PASS`. One bug was found and fixed during local verification (det3 expansion dropped the fh/di/eg terms); the fix is in the published script and the log above is post-fix. Disclosed per repo norm.

## Fresh run plan (after publication)

`bash scripts/fresh_run.sh` regenerates all outputs deterministically; MANIFEST-sha256.txt (published with the kit) is compared against; any mismatch aborts with FRESH-RUN-FAIL. Completed fresh run is recorded in the completion log with fetch-back sha256 verification.

## Standing disclaimer

標準11×11空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果は有限幾何bookkeepingのみ)。
