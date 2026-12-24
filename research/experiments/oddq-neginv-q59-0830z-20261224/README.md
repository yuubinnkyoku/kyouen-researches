# oddq negation involution + q=59 extraction (0830z fastlane, 2026-12-24)

Continuation of the 0800z session (K3176 SEC-CHAR). Picks up the 0800z
residual leads (c) q=59 extraction and (d) ker B zero-sum 3-partition
t-space structure. Published as K3177 (+ K3162/K3163/K3164 updates).

## Contents

- `notes/notes-0830z.md` — proofs and observations:
  - §1 Lemma ZETA (order of zeta = g2^(q-1), zeta^h = -1)
  - §2 NEG-class / NEG-pair / NEG-row / Corollary SUM (proved)
  - §3 Lemma V-SQ (x^(q^2) = -x ⟹ x^2 nonsquare in K*)
  - §4 Corollary d-odd (proved, universal)
  - §5 Corollary tP=0 dichotomy (proved, universal)
  - §6 canonical-partition s-compatibility (computed, 3 cases)
  - §6b N9/N10 E-column pairing laws + Corollary RHO-FIX (proved)
  - §7 q=59 extraction numbers
  - §8 residual leads
- `scripts/` (8 new files):
  - `gf4_lite2.py` — GF4Lite2: log/alog built directly as array('i')
    (removes the boxed-int transient lists, ~440 MB at q=59)
  - `build_geometry_fast2.py` — tuple-keyed line_set (~230 MB -> ~112 MB)
    + early free; diff-verified against the 0400z original except the
    2 intended changes
  - `oddq_census_lowmem.py` — structure() with pt2lines :=
    G['point_lines'] reference sharing (~112 MB); diff-verified
  - `extract_q59.py` — driver installing all 3 fixes then running the
    UNCHANGED 0400z pipeline (cprime_data.extract + cprime_core.analyze),
    with an RSS monitor thread
  - `check_q59prep.py` — equivalence checks of the low-memory stack:
    C1 field tables (q=5,7,11,13), C3 geometry (q=7,11), C4 structure
    (q=7,11,13), C2 full-pipeline JSON equality in separate processes
    (q=11,13,19) — ALL PASS
  - `analyze_neginv.py` — pair-level analysis N1-N10 over the 0400z
    extraction data (q=3..43)
  - `verify_neginv.py` — class-level verifier V1-V8 from the model
    constants (q=5..23 run, ALL PASS)
  - `probe_delta_rho.py` — model-level probe of the row involution rho
    and exclusion of the bare Delta-level laws L1-L4 (q=5..19)
  - `analyze_ker_q59.py` — q=59 kernel structure verifier: 15
    nonzero vectors all zero-sum, 6-atom partition (each atom
    zero-sum), ker = E_3 (+) E_3, s(B_i) = B_{7-i}
- `outputs/`:
  - `neginv_analysis.json` — N1-N10 for q=3..43 (13 primes)
  - `verify_neginv.json` — V1-V8 for q=5..23, fails 0
  - `probe_delta_rho.json` — rho involution / fixed rows / L1-L4 false
  - `cprime_data_q59.json`, `cprime_core_q59.json` — q=59 extraction
    (0400z format)
  - `ker_structure_q59.json` — q=59 kernel structure verification
  - `extract_q59.log` — run log with RSS monitor (trimmed)

Dependencies: see MANIFEST-dependencies.txt (0400z kit scripts/outputs,
0630z kit gf4_lite; NOT duplicated here).

## Main results

### Proved (K3177, all odd primes q)

- **NEG**: T(c+h) = -T(c) class-level; s(pair(c)) = pair(c+h) is an
  involution on pairs with tP(s(P)) = -tP(P); row side
  t_{rho(j)} = -t_j; hence sum of tP over pairs = 0 mod q (explains the
  sum_t_mod_q = 0 field recorded unexplained in the 0400z
  zerosum_partitions.json).
- **Lemma V-SQ**: V = {x in GF(q^4)* : x^(q^2) = -x} is 1-dimensional
  over K* and x^2 is a nonsquare of K* for every x in V.
- **Corollary d-odd**: d = Klog(tau^2) canonical representative is odd.
- **Corollary tP=0 dichotomy**: a pair with tP = 0 exists iff
  q = 1 (mod 4), and is then unique; no pair has tP = 0 for
  q = 3 (mod 4).
- **Corollary RHO-FIX**: the row involution rho has exactly one fixed
  row iff q = 1 (mod 4) (the row tangent to the tP = 0 pair), none for
  q = 3 (mod 4).

### Computed (not proved)

- **Canonical-partition s-compatibility** (q = 11, 17, 41): s permutes
  the three nonzero ker2 B(E) vectors; q=11 all blocks s-closed,
  q=17,41 two blocks exchanged + the s-closed block contains the
  tP=0 pair. Unproved step for a universal statement:
  s(ker2 B(E)) = ker2 B(E).
- **N9**: for q = 3 (mod 4) the per-pair E-column equal count is
  exactly h/2 for EVERY pair (uniform; q = 3,7,11,19,23,31,43),
  strengthening the h^2/2 aggregate.
- **N10 w-law**: w_j(P) := E[j][P]*E[j][s(P)] satisfies
  w_{rho(j)} = -w_j for ALL (j, P) when q = 3 (mod 4) (0 violations,
  q = 3..43); fails on all non-fixed row orbits when q = 1 (mod 4).
  Bare Delta-level laws L1-L4 are false, so the law lives at the
  u-normalized E level.
- **Negative results** (recorded to prevent re-search): no uniform
  entrywise law for epsP / u_P / (sel, dl) under s; E[j][s(P)] =
  +-E[j][P] vacuous (entries are +-1); the row-sign law
  E[j][s(P)] = eps_j E[rho(j)][P] is false at every q <= 43.

### q=59 extraction (computed, certificate lane)

Run: 1359.5 s, peak RSS 811 MB (memcg 1.09 GB). The 3-fix
low-memory stack was necessary (the 0630z stack would scale to
~1.5 GB at q=59).

- q = 59, h = 30 (3|h: 6th test case, POSITIVE), d = 15 (odd, as
  proved), sum tP = 0 mod 59.
- **det E_59 = 688075235655680000 = 2^35 * 5^4 * 179^2 != 0**:
  U1 finite certificate extended to q <= 59.
- det C_59 = 1281640000 = 2^6 * 5^4 * 179^2 = **35800^2** (a perfect
  square; the odd part 4475^2 continues the square-odd-part pattern).
- **dim ker2 B(E_59) = 4**: first dim-4 case, 4th shadow-exception
  prime {11, 17, 41, 59}. The 3|h dim-0 streak (23, 29, 47, 53)
  ends at q = 59.
- **CR3 fails for the first time**: dim ker B (4) != v2(det C) (6).
  The equality held for all 15 primes q <= 53 but is not a law of
  the E_q family. Lemma SNF stays consistent, now strict:
  v2(det E) = 35 >= (h-1) + dim ker B = 33.
- corank C mod 5 = 2, mod 179 = 2 (gamma = delta = 4475 type, as at
  q = 47). det F: not applicable (59 = 3 mod 4).
- **Kernel structure** (analyze_ker_q59.py, ker_structure_q59.json):
  all 15 nonzero kernel vectors are zero-sum; T splits into 6 atoms
  B1..B6 (size h/6 = 5, each individually zero-sum) in 2 triples;
  ker2 B(E_59) = E_3 (+) E_3 exactly (even-weight selections on each
  triple); s exchanges the triples block-by-block
  (s(B_i) = B_{7-i}), so s(ker2 B(E)) = ker2 B(E) — 4th s-compat
  case, first with dim 4.
- **Conjecture E3K** (recorded, not proved): ker2 B(E_q) = (E_3)^k
  (dim ker B = 2k always even, 3k | h, T partitioned into 3k
  zero-sum blocks in k triples). Data: k=0 (non-exceptions),
  k=1 (11, 17, 41), k=2 (59). Predictions: q=71 -> k=0,
  q=83 -> k in {1,2}, q=89 -> k in {1,3}. Heuristic mod-24 note:
  exceptions are 11 or 17 mod 24; 3|h non-exceptions are 5 or
  23 mod 24 (9 data points).

## Reproduction

```
# low-memory stack equivalence (fast, small q)
python3 scripts/check_q59prep.py

# class-level verifier (V1-V8)
python3 scripts/verify_neginv.py 5 7 11 13 17 19 23

# pair-level analysis (N1-N10) over the 0400z extraction data
python3 scripts/analyze_neginv.py

# rho probe + Delta-level law exclusion
python3 scripts/probe_delta_rho.py 5 7 11 13 19

# q=59 extraction (~23 min, ~811 MB peak RSS; deps per
# MANIFEST-dependencies.txt in scripts/ and outputs/)
python3 scripts/extract_q59.py 59

# q=59 kernel structure (needs outputs/cprime_data_q59.json)
python3 scripts/analyze_ker_q59.py
```

Verification is not part of the proofs; the proofs are in
notes/notes-0830z.md sections 1-5, 6b (RHO-FIX).
