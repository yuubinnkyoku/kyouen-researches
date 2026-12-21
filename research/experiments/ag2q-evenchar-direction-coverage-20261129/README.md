# Direction coverage of complete caps in AG(2, 2^e): structure, parabola theorem, and exact all-direction thresholds

Experiment: `research/experiments/ag2q-evenchar-direction-coverage-20261129/`
Date: 2026-11-29. Lane: 高速レーン (fast lane, finite-geometry bookkeeping only).
Claim types are labeled throughout: **[PROVEN]** (self-contained proof in PROOF.md), **[EXHAUSTIVE]** (finite complete enumeration), **[WITNESS]** (verified object), **[HEURISTIC]** (randomized search, seeds stated, existence claims only), **[OPEN]**.

## Motivation

K1416 (addendum q121..169) observed that small complete caps in GF(2^7), e.g. 32- and 37-point caps, cover only 31..127 of the 129 secant directions, so the PG-transfer (K1413 D2) requires an all-directions witness (first seen at a 38-cap). K1414's resume listed "GF(2^e) direction-coverage restriction structure" as a fast-lane candidate. This session studies direction coverage of complete caps in AG(2,2^e) systematically.

## Headline results

1. **[PROVEN] Parabola theorem.** For every q = 2^h, h >= 2, the parabola P = {(t, t^2)} is a **complete cap of size q in AG(2,q)** that determines **exactly q-1 directions**: all nonzero slopes; the two undetermined directions are the horizontal (slope 0) and the vertical. Elementary proof (secants through the origin + trace-kernel argument), verified computationally for e = 2..7. Since GL(2,q) is transitive on ordered pairs of distinct directions, AGL-images give complete q-caps whose undetermined pair is any prescribed pair. In particular the Lemma-1 lower bound D >= q-1 for k = q caps is *attained*, and "complete" does not imply "all directions" at any even q.
2. **[PROVEN] Lemma 1 + corollaries.** Undetermined direction ⟹ |S| <= q (any cap in that direction class has <= 1 point per line, q lines). Each direction class of a k-cap carries at most floor(k/2) secants; hence D >= C(k,2)/floor(k/2) >= k-1, and an all-directions cap needs k(k-1)/2 >= q+1.
3. **[EXHAUSTIVE] q = 4, 8 full censuses** (all caps enumerated; calibration: totals and maximal counts match published K1408/K1300 exactly: 1792+empty = 1793; 9,136,800+empty = 9,136,801; maximal {4:120, 6:48} and {6:959616, 8:20160, 10:12544}):
   - **On complete caps, D is a function of k at q = 4, 8**: q=4: k=4 → D=3 (all 120), k=6 → D=5 (all 48). q=8: k=6 → D=9 (all 959,616, i.e. ALL complete 6-caps are all-direction), k=8 → D=7 (all 20,160; exactly the parabola value D=q-1), k=10 → D=9 (all 12,544).
   - **k_all(4) = 6 and k_all(8) = 6 exactly** (smallest complete cap covering all q+1 directions; no smaller all-directions complete cap exists because the census is complete).
4. **[WITNESS] k_all(16) = 9**: lower bound from K1410's published exact min complete cap 9 in AG(2,16); upper bound by a verified all-directions complete 9-cap (greedy, seed 1, restart 4457; double-verified by independent Python implementation).
5. **Bounds for q = 32, 64, 128** (all-directions complete caps):
   - q=32: k_all in **[10, 14]** (lower: K1414 min-complete lower bound 10; upper: K1414's published all-directions 14-cap; our greedy witness at 15, seed 1).
   - q=64: k_all in **[13, 24]** (lower: max of K1410-Lemma-A first-admissible k = 13 (K1416) and Corollary 1(ii) k >= 12; upper: verified greedy witness 24, seed 1, 3000 restarts).
   - q=128: k_all in **[18, 38]** (lower: K1410-Lemma-A first-admissible k = 18 (K1416), which dominates Corollary 1(ii) k >= 17; upper: verified greedy witness 38, seed 1, 2000 restarts, corroborating K1416's observation that 38 is the first all-directions cap among their witnesses).
6. **[HEURISTIC] Terminal D-spectra** (greedy terminals, seeds stated in out/*.json):
   - q=16 terminals k=16 (=q) have D=15 uniformly (1575/1575), matching the parabola value; k=18 (=q+2) terminals all-direction (5121/5121). k_all-relevant small terminals (k=9) all-direction (17/17).
   - q=32: k=32 terminals D=31 (2/2, parabola value); terminals k=15..21 mostly all-direction, D_min = 31 possible up to k=20.
   - q=64: terminals k=24..29; D_min = 63 at k=25 (2 missing); all-directions already at k=24 (5/5).
   - q=128: terminals k=38..45; k=38 terminal all-direction (1/1); k=39..42 terminals can miss exactly 1 direction (D=128); greedy2 (direction-preferring greedy, 800 restarts, seed 1) yields all-direction terminals uniformly but never below k=39, so **no all-directions complete cap with k <= 37 was found** (SA not attempted this session; NOTFOUND is a search statement, not nonexistence).
   - Direction-preferring greedy (greedy2) at q=64: all terminals all-directions (D=65 uniform), min terminal 24 unchanged vs plain greedy in expectation.
7. **[EXHAUSTIVE] D-determinism per k holds at q=4,8 but fails at q=16** (greedy terminals k=10 have D in {15,16,17}).

## Relation to the PG transfer

The all-directions property is precisely what the external-line reduction (K1413 D2, reused in K1416) needs from an AG witness. k_all(q) is therefore the minimal size of a D2-usable AG(2,q) witness. Exact/known: 6 (q=4,8), 9 (q=16); bounds: [10,14] (32), [13,24] (64), [18,38] (128).

## Verification

- C implementation `scripts/dircover.cc` (zig c++ 0.13.0, pin in DECLARATION.md): internal from-scratch re-verification of every emitted witness (arc via cross products, completeness via full secant-line marking, direction census).
- Independent Python implementation `scripts/verify_independent.py` (log/exp-table GF(2^e), same moduli as C — required for identical point labels; K1409 lesson): (a) brute-force census over all 2^16 point subsets of AG(2,4) reproducing per-k complete-cap counts, all-direction counts, D-ranges and k_all=6 exactly; (b) verification of every published witness (q=16 k=9, q=32 k=15, q=64 k=24, q=128 k=38, greedy2 q=64 k=24): arc + complete + all q+1 directions PASS; (c) parabola check e=2..7: arc, complete, D=q-1, missing = {horizontal, vertical} PASS. Overall exit 0 (ALL: PASS).
- Calibration anchors: enumeration totals and maximal-cap counts match published K1408 (AG(2,4) 1,793 caps incl. empty, maximal {4:120,6:48}; AG(2,8) 9,136,801 incl. empty, maximal {6:959616,8:20160,10:12544}).
- Post-publication fresh rerun of `scripts/fresh_run.sh` byte-compared against the published outputs (see completion log).

## Files

- `scripts/dircover.cc` — single-file C implementation (modes: enum, greedy, greedy2, parabola, verify).
- `scripts/verify_independent.py` — independent verifier.
- `scripts/fresh_run.sh` — deterministic regeneration of all out/*.json.
- `out/out_enum_q4.json`, `out/out_enum_q8.json` — exhaustive censuses.
- `out/out_greedy_q{16,32,64,128}.json`, `out/out_greedy2_q{64,128}.json` — terminal spectra with embedded verified witnesses.
- `out/out_parabola_e{2..7}.json` — parabola witnesses (k=q complete caps, D=q-1).
- `out/verify_independent.log` — independent verification output.
- `PROOF.md` — definitions, Lemma 1 + corollaries, parabola theorem (full proof), open problems.
- `DECLARATION.md` — pre-registration (HEAD pin, expected values, sha256 pins).
- `MANIFEST-sha256.txt`.

## Scope discipline

All results are finite-geometry bookkeeping in AG/PG(2,q). The standard 11x11 empty board, 19 central-reply roots, two-stone root {60,27}, third move {100,108}, S2, and all closure classes remain UNKNOWN at all times; this work consumes no verdicts.
