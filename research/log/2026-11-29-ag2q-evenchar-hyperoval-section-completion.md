# Completion: AG(2,2^e) hyperoval-section theorem — complete q+2 all-direction caps for every even q (K1418 open problem 4 resolved)

Date: 2026-11-29. Lane: 高速レーン (finite-geometry bookkeeping only). Chain: declaration `6cc949b0` (HEAD pin `2c57dcdf`) → kit part A `7a211c5d` (source kit: PROOF.md + 4 scripts + third_party gfcap) → kit part B `94a5fecb` (outputs + MANIFEST-sha256 + README + DECLARATION copy). Experiment dir: `research/experiments/ag2q-evenchar-hyperoval-section-20261129/`. Knowledge item: K1419.

## Results

1. **[PROVEN] Hyperoval-section theorem** (full self-contained proof in the kit PROOF.md). For every q = 2^h, h ≥ 2: in PG(2,q) let H = {(t:t^2:1)} ∪ {(0:1:0),(1:0:0)} (conic X^2 = YZ plus nucleus). Then (Lemma A) every line meets H in 0 or 2 points and all C(q+2,2) secants are distinct; (Lemma B) there are exactly q(q−1)/2 external lines, explicitly L_inf = (1:1:b) with Tr(b)=1; (Lemma C) every point off H lies on exactly (q+2)/2 secants; (Theorem) for any external L_inf, the section S = H in AG = PG \ L_inf is a **complete cap of size q+2 determining all q+1 directions, with exactly (q+2)/2 secants per direction**.
2. **[PROVEN] Corollary**: k_all(q) ≤ q+2 and min-complete-cap(q) ≤ q+2 for all even q ≥ 4. This resolves **K1418 PROOF.md §6 open problem 4** (and K1418 knowledge item open problem (d)) affirmatively as a universal theorem. Observed q=8,16 cases of K1418 are special cases.
3. **[VERIFIED-WITNESS]** Explicit witnesses e=2..7 in standard AG coordinates (`out/hyperoval_section_witnesses.json`, collineation rows (1,0,0),(0,1,0),(1,1,b), ids i=y*Q+x): q=4 [0,1,4,7,13,15] (k=6), q=8 [0,1,8,9,21,23,...] (k=10), q=16 [0,1,16,31,60,62,...] (k=18), q=32 [0,1,32,33,117,118,...] (k=34), q=64 [0,1,64,127,245,247,...] (k=66), q=128 [0,1,128,129,1073,1081,...] (k=130).

## Verification

- `verify_hyperoval.py` (log/exp GF, PG-level H0–H3, full incidence accumulation): e=2..7 ALL PASS (values in declaration, reproduced byte-identically post-publication).
- `verify_ag_independent.py` (digit-wise polynomial GF(2)[t]/(mod), no log/exp; brute cap, line-marking completeness, direction census): e=2..7 ALL PASS.
- Third implementation: published calibrated K1414 `gfcap census` (C): cap=yes complete=yes all_dirs=yes for e=2..6. **Disclosed limitation**: gfcap census buffers k ≤ 96, so e=7 (k=130) is not run through it; q=128 is covered by the two independent Python implementations.
- Post-publication fresh run: `sh scripts/fresh_run.sh` → FRESH-RUN-OK (all 17 listed files byte-identical to MANIFEST-sha256.txt).
- Fetch-back: 17/17 files byte-exact vs published MANIFEST (raw CDN + sha256sum; the first fetch-back pass hit a local missing-subdirectory artifact and was rerun correctly, no repo-side issue).

## Search appendix (pre-registered in the declaration; [HEURISTIC], truncated — disclosed)

On k_all(32)/min-complete-cap(32) ∈ [10,14]:
- **SA k=13, AG(2,32)**, 800k iters, t0=8, initmode=1: seeds 2, 3, 5, each 1000 restarts → **NOTFOUND** (all three completed post-declaration; logs observed; a 600-restart re-execution of the same three seeds after a later environment reset also returned NOTFOUND, consistent). NOTFOUND is a search statement, not nonexistence.
- **SA k=12 seed 2**: attempts killed by execution-environment resets before completion (one 1000-restart run killed at ~280s, one 600-restart parallel pair killed at ~280s) → **[NOT-RUN-TO-COMPLETION]**, no claim.
- **Greedy exact 250k restarts seeds 2,3**: **[NOT-RUN]**.
- Reason for truncation: five execution-environment resets in this session each destroyed the working tree and running processes; remaining sweeps did not fit the per-command time budget. The theorem is unaffected (published; outputs regenerated and byte-verified from scratch after the final reset).

## Incidents / lessons

1. Five execution-environment resets (bash commands exceeding ~280s kill the whole tree and background processes). Mitigations adopted: publish source parts to main early (kit part A right after declaration), single-process-per-command sweeps ≤ ~200s, 600-restart SA chunks. The k=12/greedy sweeps remain to be resumed by a future run with these constraints.
2. `points_on_line` needed canonical-form dedup (projective points are equivalence classes); caught by line-size assert q+1.
3. gfcap q=128 census impossible (96-point buffer) — disclosed, covered by a second independent Python implementation instead.
4. Fetch-back scripts must mkdir subdirectories before writing.
5. repo push tool could not read the declaration from GitHub into the kit copy (get_file_contents returned no text this time); the canonical copy was fetched via raw CDN instead and byte-verified.

## Resume (next candidates; re-fetch latest main before starting)

- Resume the truncated AG(2,32) sweeps: SA k=12 seeds 2,3 and greedy exact seeds 2,3 in ≤600-restart chunks, single process per command; any witness ≤ 13 improves both k_all(32) and min-complete-cap(32) upper bounds (census-verify before publishing).
- Open (new, from this theorem): complete caps of size q+1 covering all directions at even q (between parabola size q with D=q−1 and hyperoval section q+2 with D=q+1); secant-uniformity (q+2)/2 as an extremal notion (cf. parabola's q/2 per direction).
- K1418 open problems (a) D=q−1 for all size-q complete caps, (b) stronger D lower bounds, (c) k_all exact at q=32/64/128 remain open (this theorem only adds the universal q+2 upper bound).

標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点UNKNOWN・verdict不消費 (本成果は有限幾何bookkeepingのみ)。
