# AG(2,2^e) hyperoval section: complete q+2 caps covering all directions (universal construction)

Experiment: `research/experiments/ag2q-evenchar-hyperoval-section-20261129/`
Date: 2026-11-29. Lane: 高速レーン (finite-geometry bookkeeping only). Declaration: `research/log/2026-11-29-ag2q-evenchar-hyperoval-section-declaration.md` (commit `6cc949b0`, HEAD pin `2c57dcdf`). Claim types are labeled throughout: **[PROVEN]** (self-contained proof in PROOF.md), **[VERIFIED-WITNESS]** (verified object), **[HEURISTIC]** (search statements, seeds/params stated), **[NOT-RUN]**, **[OPEN]**.

## Motivation

Open problem 4 of the K1418 direction-coverage study asked whether every even q admits complete caps of size q+2 covering all directions (observed at q=8 and q=16 in greedy terminals). The parallel-lane non-overlap check and the K1418 resume items motivated a construction with a universal proof.

## Headline results

1. **[PROVEN] Hyperoval-section theorem** (full proof in PROOF.md). For every q = 2^h, h >= 2: let H = {(t:t^2:1)} ∪ {(0:1:0),(1:0:0)} (the conic X^2 = YZ plus its nucleus) in PG(2,q), and let L_inf be any external line (there are exactly q(q−1)/2; an explicit one is (1:1:b) with Tr(b)=1). Then in AG = PG \ L_inf the section S = H is:
   - a **complete cap of size q+2**;
   - **all-directions**: D(S) = q+1;
   - **secant-uniform**: exactly (q+2)/2 secants in every direction;
   - and every PG point off H lies on exactly (q+2)/2 secants of H.
2. **[PROVEN] Corollary**: k_all(q) ≤ q+2 and min-complete-cap(q) ≤ q+2 for all even q ≥ 4. This resolves K1418 PROOF.md §6 open problem 4 **affirmatively as a universal theorem** (no finiteness restriction).
3. **[VERIFIED-WITNESS] Explicit witnesses for e = 2..7** (q = 4..128) in standard AG coordinates, published in `out/hyperoval_section_witnesses.json` (ids in the gfcap convention i = y*Q + x), produced by the explicit collineation with matrix rows (1,0,0),(0,1,0),(1,1,b).
4. Consistency with published censuses (no new claims): K1418's exhaustive AG(2,4)/AG(2,8) censuses show all complete caps of size q+2 there are all-direction, as predicted.

## Verification

- `scripts/verify_hyperoval.py` (independent log/exp GF, PG-level checks H0–H3, e = 2..7): ALL PASS. Values: q=4: 15 secants/6 external/3 per direction; q=8: 45/28/5; q=16: 153/120/9; q=32: 561/496/17; q=64: 2145/2016/33; q=128: 8385/8128/65; D = q+1 throughout.
- `scripts/verify_ag_independent.py` (second implementation, digit-wise polynomial arithmetic, no log/exp tables; brute cap check, full line-marking completeness, direction census, e = 2..7): ALL PASS.
- Third implementation: the published, calibrated K1414 `gfcap census` (C; source verbatim in `third_party/`, with a two-line cast adaptation for C++ compilation) confirms cap=yes complete=yes all_dirs=yes for e = 2..6. **Disclosed limitation: gfcap census buffers k ≤ 96, so e=7 (k=130) cannot be run through it**; q=128 is covered by the two independent Python implementations.
- `scripts/fresh_run.sh` regenerates every output deterministically and byte-compares against `MANIFEST-sha256.txt` (FRESH-RUN-OK).

## Search appendix on k_all(32) / min-complete-cap(32) in [10,14] — [HEURISTIC], truncated (disclosed)

Pre-registered in the declaration (SA k=13 seeds 2,3,5 and k=12 seeds 2,3 at 1000×800k; greedy exact 250k restarts seeds 2,3). Executed outcomes:

- **SA k=13 (AG(2,32), 800k iterations, t0=8, initmode=1): seeds 2, 3, 5 each 1000 restarts → NOTFOUND** (all three completed post-declaration; logs observed; a 600-restart re-execution of all three seeds after a later environment reset also returned NOTFOUND, consistent). A complete 13-cap in AG(2,32) was not found; **NOTFOUND is a search statement, not nonexistence**.
- **SA k=12 seed 2: attempts killed by execution-environment resets before completion (one 1000-restart run killed at 280s, one 600-restart parallel pair killed at 280s) → [NOT-RUN-TO-COMPLETION]**, no claim.
- **Greedy exact sweeps: [NOT-RUN]** (planned 250k restarts seeds 2,3; not executed).
- Reason for truncation (disclosed): five execution-environment resets in this session each destroyed the working tree and running processes; the remaining sweeps did not fit the per-command time budget. The theorem above is unaffected (published and re-verified from scratch after the final reset).

## Relation to published items

- **K1418**: open problem 4 (PROOF.md §6.4) resolved affirmatively [PROVEN]; the present caps are the universal D2-usable AG witness family of size q+2 (its §6.3 exact k_all for q=32/64/128 remains open and is not touched here).
- **K1410/K1414**: min-complete-cap upper bounds get the universal bound q+2 (weaker than their witnesses for large q; no status change).
- **K1409**: odd complete caps at q=16,32: independent topic; the hyperoval-section caps (18 at q=16, 34 at q=32) add new even sizes above the known spectra there.

## Resume notes (next candidates)

- k_all(32) ∈ [10,14] and min-complete-cap(32) ∈ [10,14] remain open; the truncated SA/greedy sweeps can be resumed with per-command-bounded chunks (≤600 restarts per process, single process per command recommended on this host).
- Open: complete caps of size q+1 covering all directions for even q (between the parabola at q with D=q−1 and the hyperoval section at q+2 with D=q+1); the D-determined-by-k question at k=q+2 for other constructions.

標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果は有限幾何bookkeepingのみ)。
