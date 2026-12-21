# ag2q17-q19 k=8 exhaustion, fixed-triangle census, leaf-count verification, q>=23 upper bounds (2026-11-29)

Takeover of declaration `6d8497ab` (published by a parallel high-speed lane that
then went silent for >3h; its claims were pre-registered as contingent on
committed outputs). This kit records a **fresh re-execution of the declared
computations from scratch by the takeover lane**, with every tool byte-identical
to published sources. See STATUS.md for the phase-1/phase-2 split.

## Tools

- ecc = K1412 kit `research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/exhaustive_complete.c`
  (reused byte-identical; sha256 df31a3938deac8a5c695184e4dbd3cae21a9fb6ab89481699f419d181740a7b0;
  rebuild: zig cc 0.13.0 -O2)
- greedy_cap.py / verify_witness.py / lemma_bounds.py / witness_search.py = same K1412 kit, unchanged
  (byte-identical, fetched from main; reused under their published paths, not republished here)
- new here: `scripts/capcount.c` (fixed-triangle cap census, pure collinearity DFS),
  `scripts/leafcount.c` / `scripts/leafcount.py` (independent leaf counters),
  `scripts/build_results.py`

## Phase-1 results (committed outputs)

1. **AG(2,17) has no complete 8-cap** — ecc run1 `EXHAUSTED leaves=335351688 complete=0`
   (fresh run, q=17 k=8 ncand=241). Together with the lemma exclusions
   (k<=6 by A, k=7 by C, PROOF of K1412 kit) and the K1412 greedy k=10 terminal:
   **9 <= min complete cap AG(2,17) <= 10**.
   Via the met-lines/external-line reduction (D1): **no complete 8-arc in PG(2,17);
   min complete arc PG(2,17) >= 9** (upper open).
2. **Leaf-count triple verification** — ecc calibration q11 k6 = 39,216 and q13 k7 = 1,429,940
   reproduced byte-identically to the published K1412 exhaustion outputs, and both
   values independently reproduced by leafcount.c and leafcount.py (different traversal,
   no completion masks): 3 independent implementations agree.
3. **Verified greedy upper bounds** (independent verifier PASS; closed-form identities
   sec=C(k,2), tan=k(q+2-k), ext=q(q+1)-sec-tan all consistent):
   - AG(2,23): k=12 (24/24 directions) => 9 <= min <= 12; PG(2,23): 9 <= min arc <= 12 (D2)
   - AG(2,29): k=14 (29/30 directions) => 10 <= min <= 14; PG(2,29): >= 10 (upper open, witness not all-dirs)
   - AG(2,31): **k=14 (32/32 directions) => 10 <= min <= 14; PG(2,31): 10 <= min arc <= 14 (D2)**
     — improves the declaration's pre-registered k=15 witness claim
   - AG(2,37): k=16 (38/38 directions) => 10 <= min <= 16; PG(2,37): 10 <= min arc <= 16 (D2)
   Lower bounds from lemma first-admissible-k (re-confirmed: 17:8, 19:8, 23:9, 29:10, 31:10, 37:10).
   PG lower bounds via the met-lines argument: a k-arc meets at most
   C(k,2)+k(q+2-k) lines (C(k,2) secants + at most q+2-k non-secant lines through
   each of the k points); for k=8 and q=17 this is 28+8*11=116 < 307, so an external
   line exists and D1 restricts to a complete 8-cap in AG(2,17), excluded by the
   exhaustion. For k=9 and q>=23 the same count is < q^2+q+1 and the AG side is
   excluded by the lemma table (first-admissible 9 for q=23, 10 for q>=29).
4. Lemma re-confirmation: first-admissible-k table matches the published K1412
   lemma_bounds.json for q in {17,19,23,29,31,37}.

## Pending (phase 2, disclosed)

- q19 k8 ecc exhaustion (declaration item 2) — heuristic expectation complete=0, NOT evidence
- fixed-triangle census AG(2,17) d=3..8 by capcount (declaration item 3, pre-registered
  1 / 241 / 23,835 / 1,175,930 / 29,093,050 / 335,351,688) — in flight at the point the
  takeover session's execution environment went down; the d=8 value is independently
  corroborated by ecc run1 leaves (identical traversal set) and by the declaring lane's
  pre-registered capcount value
- ecc q17 k8 determinism run2
- SA search for a complete 9-cap in AG(2,17) (would pin min = 9 exactly; beyond the declaration)

## Not claimed

No exhaustion at k=9 (q17/q19) or any k for q>=23; no PG upper bounds for q=17,19,29;
no prime-power statements; greedy/SA negatives are heuristics only; the standard 11x11
board and all game positions remain UNKNOWN (no verdict consumed; bookkeeping only).
