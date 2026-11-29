# PROOF — prime-power extension of the complete-cap/arc bounds toolkit

## 0. Scope of this note

This kit extends the K1410/K1412/K1413 toolkit from prime q to prime powers
q = p^e by supplying GF(p^e) arithmetic. All combinatorial lemmas and PG
correspondence steps used here are **field-free**: their proofs use only
incidence statements that hold in AG(2,q)/PG(2,q) over any GF(q). This note
records why, and what is new versus what is inherited.

## 1. Fields and encodings

- GF(25) = GF(5)[t]/(t²+2) (t²+2 has no root mod 5), elements encoded as
  base-5 digit strings of (a₀, a₁) = a₀ + a₁t.
- GF(27) = GF(3)[t]/(t³+2t+1) (no root mod 3), digits (a₀,a₁,a₂).
- GF(32) = GF(2)[t]/(t⁵+t²+1) (standard irreducible), 5 binary digits.
- Field addition/subtraction is **digit-wise mod p**, NOT integer mod q
  (bug v1 in the bug list of results.json was exactly this).
- Point index i = y·q + x (same convention as the published
  verify_witness.py). Lines: vertical x = c (q lines) and y = m·x + b
  (q² lines), total q² + q. `gfcap ... selftest` verifies commutativity,
  associativity and distributivity of the full multiplication table and
  existence of inverses for every nonzero element (i.e. that the modulus is
  irreducible), plus a subtraction/addition roundtrip, on every run.

## 2. Field-freeness of the K1410 lemmas (lower bounds)

The published lemma_bounds.py (reused verbatim as
scripts/lemma_bounds_fieldfree.py) implements lemmas A, B2, C from K1410.
None of their proofs references prime-field arithmetic:

- **Lemma A (secant capacity).** A complete k-cap requires each of the q²−k
  off-cap points to lie on ≥ 1 secant. Over any field, two distinct points
  lie on exactly one line, and each line contains exactly q points, so each
  secant covers at most q−2 off-cap points besides its endpoints, and two
  distinct point-pairs give distinct secant lines. Hence
  C(k,2)·(q−2) ≥ q²−k. Only "two points determine a line", "every line has
  q points" (a 1-dim subspace or its affine coset has q elements over
  GF(q)), and "distinct secants" are used. ✔ field-free.
- **Lemma B2 (direction classes are matchings).** For a fixed direction
  (slope m, or vertical), the q lines of that parallel class partition the
  q² points (translation-invariance of affine lines over GF(q)); a secant
  of direction m meets S in 2 points, and secants of the same direction are
  disjoint, so there are at most ⌊k/2⌋ of them: C(k,2) ≤ (q+1)⌊k/2⌋. ✔
- **Lemma C (secant-pair concurrency).** As reproduced from the K1410
  proof (verbatim in the published kit): (C1) two distinct secants are
  parallel or meet in exactly one point (two distinct lines meet in ≤ 1
  point over any field); (C2) the m secants through a non-S point p
  pairwise meet only at p, hence have disjoint 2-point endpoint sets in S;
  (C3) elementary algebra on binomials; (C4) counting multiplicities, each
  secant contributing q−2 covered points. Every step is incidence counting
  over GF(q). ✔

Consequently the lemma table computed by the published script applies to
q = 25, 27, 32 unchanged: first-admissible k = 9, 9, 10 respectively
(out/lemma_bounds.json), giving the rigorous lower bounds
min ≥ 9 for AG(2,25), AG(2,27), and min ≥ 10 for AG(2,32) (the last
already implied by K1410's q32 row; we re-derive it independently).

## 3. PG correspondence for prime powers (upper bounds transfer)

K1411 (D1–D5) and K1413 (D2/D4 applications) transfer AG bounds to PG by
two field-free arguments, which we restate:

- **(D4, external-line counting).** For a k-arc in PG(2,q) (over any GF(q)):
  secants = C(k,2); counting flags (P, ℓ) with P on the arc: each of the k
  points lies on q+1 lines, so tangents + 2·secants = k(q+1), i.e.
  tangents = k(q+2−k). Hence external lines = q²+q+1 − C(k,2) − k(q+2−k).
  For our ranges this is positive (q=25,k≤12: 405; q=27,k≤13: 471;
  q=32,k≤15: 667), so **every** complete arc of size ≤ upper in PG(2,q)
  has an external line ℓ; deleting ℓ gives an AG(2,q) complete cap of the
  same size (secants and attacked points off ℓ are unaffected, and every
  point of AG(ℓ) off the cap lies on a secant that is not ℓ). Therefore
  min_PG(q) ≥ min_AG(q) throughout these ranges.
- **(D2, direction coverage).** Conversely, an AG complete k-cap whose
  secants cover all q+1 directions yields a PG complete k-arc: cap ∪ (the
  line at infinity ℓ∞), since each point at infinity (direction) lies on a
  secant by direction coverage. All five witnesses below have full
  direction coverage (verified by both implementations), so
  min_PG(2,25) ≤ 12, min_PG(2,27) ≤ 12, min_PG(2,32) ≤ 14.

Both arguments use only: line sizes over GF(q), flag counting, and "two
lines meet in ≤ 1 point". ✔ field-free.

## 4. Upper-bound witnesses and their verification

Witnesses were found by seeded simulated annealing (SA) initialized from
random k-subsets of randomized-greedy terminal caps (a terminal of greedy
growth is a complete cap by construction: growth stops when no point is
addable). Deterministic given the seed; parameters in results.json.

Published witnesses (all cap + complete, all with full direction coverage):

- AG(2,25) 12-cap (seed 9 run, first witness; bounds AG/PG(2,25) above by 12)
- AG(2,27) 12-cap (seed 11 run; improves the 13-cap witness of the same
  session; bounds AG/PG(2,27) above by 12)
- AG(2,27) 13-cap (seed 10 run; secondary witness, kept for reference)
- AG(2,32) 14-cap (seed 12 run, first witness at restart 135; improves both
  this session's 15-cap witness and the K1410 upper bound of 15; bounds
  AG/PG(2,32) above by 14)
- AG(2,32) 15-cap (seed 9 run; secondary witness, kept for reference)

Correction note (full disclosure): an intermediate session draft recorded
"NOTFOUND" SA results for q=27,k=12 and q=32,k=14. Both were premature:
continued runs of the same binary found a complete 12-cap in AG(2,27)
(restart 186 of a 300-restart run) and a complete 14-cap in AG(2,32)
(restart 18 of a 150-restart run). The first q32 14-cap found covered only
31 of 33 directions; a continued seeded run then produced a full-coverage
14-cap, which is the published witness. The published final logs are
deterministic seeded runs; the raw session logs (neg_*.log, s2_*.log) are
kept in out/ as-is, including the superseded records.

Each witness is verified by **two independent implementations**:
- `gfcap census` (C): full line census over all q(q+1) affine lines,
  cap check (max 3-on-a-line count ≤ 2), closed-form line statistics
  (sec = C(k,2), tan = k(q+2−k), ext = q(q+1)−sec−tan),
  completeness (every off-cap point on ≥ 1 secant, via secant coverage
  with endpoints excluded), direction coverage.
- `gf_verify.py` (Python): polynomial-class field arithmetic (vs. the C
  tool's precomputed tables), the same checks written independently,
  including the closed-form assertions as hard `assert`s.

Both must agree on cap / complete / all_dirs and on sec/tan/ext
(gate in make_outputs.py). Additionally the C SA maintains its secant
coverage counters incrementally; every published run passes an explicit
**drift audit** (fresh recount vs. incremental counters every 50 000
iterations, zero mismatches, see AUDIT-OK lines in out/final_*.log).

## 5. Calibration against published results (encoding pinning)

- K1412 prime-q witnesses q=7 (k=6), q=11 (k=7), q=13 (k=8):
  reproduced exactly (sec/tan/ext/dirs match the published results.json).
- K1410 AG(2,16) 9-cap B&B witness [0,1,16,17,36,40,70,133,138]:
  verified as cap + complete + all_dirs under GF(16) = GF(2)[t]/(t⁴+t+1)
  with our encoding (sec=36, tan=81, ext=155, dirs=17). This pins the
  published q16 witness to the same field encoding as this toolkit and
  cross-validates the GF(2^e) code path against an independently published
  witness.

## 6. What is NOT claimed

- The exact minima for AG/PG(2,25), (2,27), (2,32) remain open. The
  heuristic negative searches listed in results.json are search-effort
  context only, not nonexistence proofs.
- No statement about the 11×11 kyouen board or any game position is made
  anywhere in this kit (all results are finite-geometry bookkeeping).
