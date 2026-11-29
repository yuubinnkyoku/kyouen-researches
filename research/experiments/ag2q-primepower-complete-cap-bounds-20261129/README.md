# ag2q-primepower-complete-cap-bounds (2026-11-29)

GF(p^e) extension of the K1410/K1412/K1413 complete-cap/complete-arc toolkit
to the prime powers q = 25, 27, 32. Rigorous two-sided bounds for the minimum
size of a complete cap in AG(2,q) and a complete arc in PG(2,q):

| space | lower | upper | lower source | upper source |
|---|---|---|---|---|
| AG(2,25) | 9 | 12 | field-free lemmas (A, B2, C) | verified 12-cap |
| AG(2,27) | 9 | 12 | field-free lemma A | verified 12-cap |
| AG(2,32) | 10 | 14 | field-free lemmas (A, C) | verified 14-cap |
| PG(2,25) | 9 | 12 | D4 external-line reduction | D2 closure of the 12-cap |
| PG(2,27) | 9 | 12 | D4 | D2 closure of the 12-cap |
| PG(2,32) | 10 | 14 | D4 | D2 closure of the 14-cap |

New versus prior knowledge: the AG(2,27) and PG(2,27) upper bounds (12), and
the AG(2,32)/PG(2,32) upper bounds (14, improving K1410's 15), are new. The
AG(2,25)/PG(2,25) bounds (9..12) and the lower bounds are new for q=25,27 as
such; the q=32 lower bound 10 re-derives K1410 independently. The exact
minima remain open for all three q.

## Why prime powers are "free"

The K1410 lemmas A/B2/C and the K1411/K1413 PG transfers D2/D4 use only
incidence facts that hold over any GF(q) ("two points determine a line",
"every line has q points", "two distinct lines meet in at most one point",
flag counting). Re-implementing the arithmetic over GF(p^e) therefore
carries the whole toolkit over; see PROOF.md for the field-freeness audit of
each lemma.

## Contents

- `scripts/gfcap.c` — C tool: GF(p^e) tables, selftest (full field axioms),
  randomized-greedy terminal caps, SA witness search with a CNT-drift audit
  mode, full line census (sec/tan/ext/directions/completeness).
- `scripts/gf_verify.py` — independent Python verifier (polynomial-class
  arithmetic, no shared code with the C tool).
- `scripts/lemma_bounds_fieldfree.py` — verbatim copy of the published
  K1410 lemma table script (field-free), run here for q=25,27,32.
- `scripts/make_outputs.py` — census+pyverify of all witnesses and the
  published calibration witnesses; GATE-OK only if both implementations
  agree everywhere.
- `scripts/make_results.py` — assembles `out/results.json`.
- `scripts/fresh_run.sh` — deterministic regeneration of everything
  (~25-35 min; zig 0.13.0 pinned).
- `PROOF.md` — field-freeness proofs, PG correspondence, verification
  protocol, calibration, non-claims.
- `out/` — logs and JSON artifacts, including the raw session logs
  (`neg_*.log`, `s2_*.log`, `s3_*.log`) of the search history.
- `DECLARATION.md` — pre-registration (HEAD pin, witness ids, sha256,
  scratch disclosure).

## Bugs found and fixed during development (full disclosure)

1. GF(p^e) addition/subtraction implemented as integer mod q instead of
   digit-wise mod p (caught by the full field selftest).
2. Incremental line evaluation used y = m*x - b instead of y = m*x + b
   (caught by calibration against the published K1412 prime-q witnesses).
3. SA unattacked counter initialized to 0 (caught by a q7 k=6 sanity run).
4. Terminal-subset SA initialization double-counted pair secants (caught by
   the CNT-drift audit; produced false witnesses before the fix).

Also: an intermediate session draft recorded NOTFOUND for q=27,k=12 and
q=32,k=14; continued runs refuted both premature negatives (see PROOF.md
section 4). The heuristic negative searches recorded in results.json are
search-effort context only, never nonexistence claims.
