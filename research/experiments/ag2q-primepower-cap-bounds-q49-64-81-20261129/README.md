# ag2q-primepower-cap-bounds-q49-64-81 (2026-11-29)

GF(p^e) extension of the K1410/K1412/K1413/K1414 complete-cap / complete-arc
toolkit to the prime powers q = 49 (=7²), 64 (=2⁶), 81 (=3⁴). Rigorous
two-sided bounds for the minimum size of a complete cap in AG(2,q) and a
complete arc in PG(2,q), all **new** for these q (no prior repo item covers
q ≥ 49):

| space | lower | upper | lower source | upper source |
|---|---|---|---|---|
| AG(2,49) | 12 | 19 | field-free lemmas (A, C; first_admissible_k=12) | verified 19-cap |
| AG(2,64) | 13 | 23 | field-free lemmas (A, C; first_admissible_k=13) | verified 23-cap |
| AG(2,81) | 15 | 27 | field-free lemmas (A, C; first_admissible_k=15) | verified 27-cap |
| PG(2,49) | 12 | 19 | D4 external-line reduction | D2 closure of the 19-cap |
| PG(2,64) | 13 | 23 | D4 | D2 closure of the 23-cap |
| PG(2,81) | 15 | 27 | D4 | D2 closure of the 27-cap |

Upper-bound witnesses are greedy terminals (a terminal of greedy growth is a
complete cap by construction) of the deterministic 40-restart seed-1 exact-scan
runs; each is verified as cap + complete + full direction coverage by **two
independent implementations** (C census + polynomial-class Python verifier,
`GATE-OK`). Lower bounds re-apply the field-free K1410 lemmas; the PG
transfers are the field-free K1413 D4/D2 arguments. None of this affects the
11×11 kyouen board (all finite-geometry bookkeeping; the board stays UNKNOWN).

## Fields

- GF(49) = GF(7)[t]/(t²+1) (−1 is a non-residue mod 7), mod spec `1,0,1`.
- GF(64) = GF(2)[t]/(t⁶+t+1) (primitive polynomial), mod spec `1,1,0,0,0,0,1`.
- GF(81) = GF(3)[t]/(t⁴+t+2), mod spec `2,1,0,0,1`.
Irreducibility is not assumed: `gfcap ... selftest` verifies commutativity,
associativity, distributivity on the full multiplication table and the
existence of inverses (dies if the modulus were reducible). Encodings are the
K1414 ones (poly basis, digit-wise mod p add/sub, point index i = y·q + x).

## Contents

- `scripts/gfcap.c`, `scripts/gf_verify.py`, `scripts/lemma_bounds_fieldfree.py`
  — verbatim copies of the published K1414 kit scripts (byte-identical with
  main; reused unchanged, only q/p/e/mod arguments differ).
- `scripts/make_outputs_ext.py` — assembles `out/results.json`, dual-
  implementation witness gate (fails closed on any disagreement).
- `scripts/fresh_run.sh` — deterministic regeneration of everything published
  here (~2 min, zig 0.13.0 pin `d45312e6…` for the C build; byte-identical
  rerun verified twice in-session).
- `out/` — logs and JSON. `neg_*.log` are the heuristic SA NOTFOUND runs
  (context only, **not** nonexistence claims). `q*_greedy400.log` are
  400-restart secondary greedy runs (seed 2).
- `PROOF.md` — what is inherited vs new, verification protocol, non-claims.
- `DECLARATION.md` — pre-registration (HEAD pin, witness ids, sha256).

## Heuristic negative searches (search-effort context, NOT claims)

SA (terminal-subset init, t0 ∈ {2,3,8,16}; random init, t0=16; iters up to
4M/restart, up to 400 restarts, seeds 1–6) found **no** complete cap at
k = greedy-min − 1 for any of the three q (q49 k≤18, q64 k≤22, q81 k≤26 all
NOTFOUND; raw logs in `out/neg_*.log`). This contrasts with q=25..32 where SA
found caps one below the greedy minimum. The exact minima remain open; the
NOTFOUNDs are not exclusion proofs.
