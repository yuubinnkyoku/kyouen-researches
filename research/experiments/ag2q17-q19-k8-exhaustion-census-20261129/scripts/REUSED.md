# Reused tools (not republished here; byte-identical to K1412 kit)

From `research/experiments/ag2q-prime-complete-cap-minima-20261129/scripts/` on main:
- exhaustive_complete.c (ecc)  sha256 df31a3938deac8a5c695184e4dbd3cae21a9fb6ab89481699f419d181740a7b0
- greedy_cap.py, verify_witness.py, lemma_bounds.py, witness_search.py (unchanged)

Calibration in this kit: ecc q11 k6 -> EXHAUSTED leaves=39216 complete=0 and
q13 k7 -> EXHAUSTED leaves=1429940 complete=0, byte-identical to the published
K1412 exhaustion outputs. Point index convention i = y*q + x everywhere
(verify_witness.py); witness_search.py is x*q+y internally (transpose is a linear
automorphism; K1412 PROOF lesson).
