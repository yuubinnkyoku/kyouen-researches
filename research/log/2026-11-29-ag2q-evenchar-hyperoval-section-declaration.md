# Declaration: AG(2,2^e) hyperoval-section theorem (K1418 open problem 4) — q+2 all-direction complete caps for every even q

- Date: 2026-11-29. Lane: 高速レーン (finite-geometry bookkeeping only). Single-owner for this experiment: this session.
- HEAD pin at declaration: `2c57dcdf` (main HEAD at declaration time).
- Experiment dir (to be published): `research/experiments/ag2q-evenchar-hyperoval-section-20261129/`.
- Overlap check: the parallel high-speed lane owns the q17/q19 k8-exhaustion / leaf-count / triangle-census / q>=23 topics (declaration 6d8497ab, takeover kit 6be12838, completion a0f395ca). No overlap. The n11 lane owns 11x11 bookkeeping. No other in-flight declaration on main touches AG(2,2^e) direction coverage.

## Claim to be published (claim-type labels per repo convention)

**Theorem [PROVEN] (hyperoval section).** Let q = 2^h, h >= 2, PG = PG(2,q), and let
H = {(t : t^2 : 1) : t in GF(q)} u {(0:1:0), (1:0:0)} — the conic X^2 = YZ together with its nucleus (1:0:0). Then:

1. (H0) |H| = q+2; H has no three collinear points (hyperoval): all C(q+2,2) secant lines are distinct and each meets H in exactly its two defining points; consequently every line through a point of H is a secant (H has no tangents), and every line of PG meets H in 0 or 2 points.
2. (H1) the number of external lines (meeting H in 0 points) is q(q-1)/2; an explicit external line is L_inf = (1:1:b), b = the least field element of absolute trace 1.
3. (H2) every point of PG off H lies on exactly (q+2)/2 secants of H.
4. (H3) for any external line L_inf, in the affine plane AG = PG \ L_inf the section S = H (all q+2 points, since L_inf is external) is a complete cap of size q+2 that determines all q+1 directions, with exactly (q+2)/2 secants in every direction.

**Corollary [PROVEN].** For every even q >= 4: AG(2,q) admits a complete cap of size q+2 covering all directions; hence k_all(q) <= q+2 and min-complete-cap(q) <= q+2. This resolves open problem 4 of the K1418 experiment PROOF.md (§6.4: "Does every even-q AG(2,q) admit complete caps of size q+2 covering all directions?") affirmatively, as a universal theorem.

Consistency with published censuses [not new claims]: K1418's exhaustive AG(2,4)/AG(2,8) censuses show all complete caps of size q+2 there are all-direction (q=4: k=6, D=5; q=8: k=10, D=9), matching the theorem.

Proof strategy (full text in PROOF.md of the kit): the conic-plus-nucleus hyperoval; secant counts via the 2-uniform line intersection; completeness because every PG point off H has (q+2)/2 >= 3 secants, none of which is the external line; direction coverage by pigeonhole over the q lines of a direction (q+2 > q), sharpened to exactly (q+2)/2 secants per direction by 2-uniformity.

## Scratch disclosure (already executed locally, before this declaration)

Deterministic outputs; the fresh run after publication must reproduce them byte-identically.

- `verify_hyperoval.py` (independent log/exp GF(2^e), PG-level checks H0–H3), e=2..7: all six q-lines OK plus `ALL: PASS`. Values: q=4: secants=15, ext=6, sec/dir=3; q=8: 45/28/5; q=16: 153/120/9; q=32: 561/496/17; q=64: 2145/2016/33; q=128: 8385/8128/65. D = q+1 in all cases.
- `gen_witness.py`: explicit collineation (rows (1,0,0),(0,1,0),(1,1,b)) mapping the L_inf chart to standard AG coordinates; witness ids published in `out/hyperoval_section_witnesses.json` (ids in gfcap convention i = y*Q + x). Heads: q=4 [0,1,4,7,13,15]; q=8 [0,1,8,9,21,23]; q=16 [0,1,16,31,60,62]; q=32 [0,1,32,33,117,118]; q=64 [0,1,64,127,245,247]; q=128 [0,1,128,129,1073,1081].
- Third implementation cross-check: the published, calibrated K1414 tool `gfcap census` (C, byte-identical source copied to the kit third_party/) confirms cap=yes complete=yes all_dirs=yes for e=2..6 (q=64: CENSUS k=66 sec=2145 tan=0 ext=2015 lines=4160 maxcnt=2 unatt=0 dirs=65). **Limitation (disclosed): gfcap census buffers k <= 96, so e=7 (k=130) cannot be cross-checked with that tool**; q=128 is instead double-covered by a second fully independent implementation:
- `verify_ag_independent.py` (digit-wise polynomial GF(2)[t]/(mod) arithmetic, no log/exp tables; brute cap check over all point triples, full line-marking completeness, direction census), e=2..7: all six q-lines OK plus `ALL: PASS` (q=128: k=130 cap+complete D=129 secants/dir=65).

## Fresh run plan (after publication)

`sh scripts/fresh_run.sh` must regenerate all outputs deterministically and byte-identically (expected sha256 recorded in the kit MANIFEST at publication; the fresh run compares against them). Any mismatch aborts with FRESH-RUN-FAIL.

## Search appendix (heuristic, pre-registered; runs after the theorem kit)

On the K1418 resume item (a) — narrowing k_all(32) in [10,14] and min-complete-cap(32) in [10,14] — the following searches will be run with the K1414 published `gfcap` binary (same source), results appended honestly regardless of outcome:

- SA (complete caps, AG(2,32)): k=13, seeds 2,3,5; k=12, seeds 2,3; each 1000 restarts x 800,000 iterations, t0=8, initmode=1 (terminal-subset init), maxwit=1. NOTFOUND is a search statement, not nonexistence.
- Greedy exact (AG(2,32)): seeds 2,3; 250,000 restarts each; record terminal-size histogram and minimum terminal (terminals are complete caps by construction; a terminal of size <= 13 would improve the published upper bounds 14).
- Any witness found will be census-verified (cap+complete+dirs) before publication and published with seed/restart.

These searches do not affect the theorem above.

## Standing disclaimer

標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果は有限幾何bookkeepingのみ)。
