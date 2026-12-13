# H+L boundary threshold K^2+K+1 for cap 2Km (Theorem HL(K), proved) + universal labeling of the 206 S20 patterns + high-c witness shadowing

Kit date: 2026-12-13 21:50Z session (fast lane, s0 parabola moment curve).
Three independent results, all machine-verified twice byte-identical:

1. **Theorem HL(K) (proved, universal K >= 2)** - `scripts/hl_boundary_general.py`
2. **Universal labeling (proved upgrade of K2288 section 3c)** - `scripts/q20_label_universal.py`
3. **Shadowing: cap-admissible high-c witnesses above the threshold** - `scripts/hl_shadowing.py`

## Setting

Identical to Theorem Q20 (K2288): d = 2m, W = [0..m-1] u [m+1..4m]
(relative coords, 4m stones, single hole at m), unit exchange = block
bottom x -> x-1 paired with block top y -> y+1 (sum-preserving), states
kept while cumulative inc = norm(X) - norm(W) <= cap. This kit varies
the cap as cap = 2Km (K = 10 reproduces the Theorem Q20 census).

## Result 1: Theorem HL(K) - `hl_boundary_general.py` (HL_GENERAL_OK)

An **H+L-shaped state** removes two stones p < q from the left block
[0..m-1] and adds stones at -f (f >= 1) and at the hole m; sum
preservation forces f = m-p-q.

**Theorem (proved by hand; the hand proof's arithmetic steps and the
extremal data are machine-checked, P0-P4):**

- (i) inc = 2(m-p)(m-q).
- (ii) The state is a valid H+L witness with params (a,f,b) =
  (p, m-p-q, m-q) [alternatively (q, m-p-q, m-p)]; the canonical
  (min-c) decomposition is the first, c = 2(m-q); the state lies
  beyond the stable c <= 2K range iff m-q >= K+1.
- (iii) If m-q >= K+1 and inc <= 2Km then **m <= K^2+K**; equality
  uniquely at (p,q) = (K, K^2-1) with inc = 2Km = cap exactly.
- (iv) The fixed witness (a,f,b) = (K, 1, K+1), value form
  **2(K+1)m - 2K(K+1)**, is cap-admissible exactly for m <= K^2+K,
  valid for all m >= 2K+2, and realizes the extremal state at every
  such m.
- (v) Corollary: the **H+L boundary threshold is K^2+K+1**: for every
  m >= K^2+K+1, every cap-admissible H+L-shaped state has canonical
  c <= 2K.

Proof of (iii): u = m-p, v = m-q; u > v >= K+1; u+v = m+f >= m+1.
Case A (2v >= m): uv >= v(v+1) >= (m/2)(m/2+1) > Km for m >= 4K-1,
and K^2+K+1 >= 4K-1 for K >= 2. Case B (2v < m): u >= m+1-v, so
uv >= v(m+1-v) >= (K+1)(m-K) (increasing in v on [K+1, m/2]), and
(K+1)(m-K) <= Km iff m <= K^2+K. Equality forces v = K+1, u = m-K,
f = 1, p = K, q = K^2-1.

Machine checks:
- **P0**: hand-proof arithmetic identities, exact integers
  (case-A threshold 4K-1, case-B threshold K^2+K, extremal values,
  witness admissibility window) - bad=0.
- **P1**: exhaustive (p,q) enumeration, K in [2..16], m in
  [1, K^2+K+10]: last boundary m == K^2+K, unique extremal state
  (K, K^2-1, 1, cap), zero boundary states above - bad=0.
- **P2**: witness (K,1,K+1) form/canonicity/admissibility window
  [2K+2, K^2+K] - bad=0.
- **P3**: **capped-BFS reachability of the extremal state at
  m = K^2+K for ALL K in [2..16]**: reachable with inc == cap exactly
  in every case (state counts 5..1736) - bad=0. The H+L threshold is
  ATTAINED in the reachable set for every tested K.
- **P4**: cross-check vs the published q20-boundary.json (K=10):
  B119 has inc [22,-220] == [2(K+1), -2K(K+1)], interval m_hi 110 ==
  K^2+K (the unique maximal m_hi among the 127 families), and its
  schema diff at m=110 is exactly the witness (10,1,11)
  (removed {10, 99}, added {-1, 110}) - bad=0.

**Consequences**:
- Theorem Q20's tight threshold 111 = K^2+K+1 at K=10, and its
  tightness witness B119, are the K=10 instance of the general
  extremal witness (K,1,K+1).
- The q24 kit's M24 = 157 (cap 24m) and its top family 26m-312 are
  the K=12 instance (witness (12,1,13)).
- Value-level predictions (proved by P1/P2 at the admissibility
  level, reachability untested): cap 16m (K=8) -> H+L threshold 73,
  top family 18m-144 on [18,72]; cap 28m (K=14) -> threshold 211,
  top family 30m-420 on [30,210].
- For K in {10,12} the H+L family is the unique threshold determinant
  of the FULL boundary (computed: B119 is the unique maximal-m_hi
  family; the q24 scan found 26m-312 the determinant). Whether H+L
  always determines the full cap-2Km threshold is open.

## Result 2: universal labeling - `q20_label_universal.py` (LABEL_UNIVERSAL OK, 206/206)

Upgrades K2288 section 3c from computed to proved (together with
K2290's box lemmas and the finite census enumeration). For every one
of the 206 labeled patterns (published q20-labels.json), with
canonical witness params:

- **U-A reconstruction identity, EXACT**: the witness state and the
  pattern schema agree as affine block schemas - exact coefficient
  comparison of block-endpoint forms fitted from two consecutive m
  (111, 112), plus direct state equality at m in {111, 112, 200, 201,
  500, 1000, 10^4}. (Two affine block schemas with m-independent
  block order agreeing at two consecutive m are identical - the
  "two consecutive points suffice" lemma, in coefficient form.)
- **U-B validity, EXACT**: every witness validity condition is a
  constant or a linear inequality in m; the exact validity interval
  is computed and contains [111, inf) for all 206 (in fact the max
  m_lo over all 206 witnesses AND schemas is **21**). The pattern
  schema's own validity interval (block nonemptiness + canonical
  gaps, all linear) is computed exactly and also contains [111, inf).
- **U-C inc identity, EXACT**: the generic column inc
  sum_L (f^2-a^2) + [H](m^2-(m-b)^2) + sum_R((4m+g)^2-(4m-e)^2)
  expands to (c, d) with c = 2b[H] + 8 sum(e+g), d = sum f^2 -
  sum a^2 - b^2[H] + sum(g^2-e^2); asserted equal to the pattern's
  inc form coefficient-wise (polynomial identity - no sampling).
  Also asserts each class sum-preservation relation (K2290 lemma 1)
  and the value-form condition c <= 20 (c == 20 -> d <= 0).
- **U-D uniqueness, EXACT**: the pattern's true moved-stone affine
  forms are recovered by enumerating all forms (slope, intercept)
  with slope in {0,1,4} present in the pattern-vs-W diff at ALL of 16
  sample m values (111..117, 200..205, 500, 1000, 10^4); candidates
  are generated from m=111. Pigeonhole: a form present at 16 points
  coincides with one of the <= 8 true forms at >= 2 points, hence IS
  a true form; the recovered forms are exactly the canonical
  witness's stone forms (all 206 - in particular every moved stone
  of every stable pattern has slope in {0,1,4}). Any fixed 3-column
  witness decomposing the pattern family on [111, inf) has its
  stones among the true forms, and column types are forced by slope
  (L: 0/0, H: 1/1 at the hole, R: 4/4), so its params equal the
  canonical params: **the label is UNIQUE**.

All 206 patterns PASS all four checks (bad=0).

**Epistemic effect**: with K2290 (box completeness, proved) and the
finite census (206 box witnesses == 206 patterns, a complete finite
check), U-A..U-D make the family identity

  S20 == {valid 3-column witnesses with c <= 20 value forms}

**proved** on the theorem range m >= 111 (and in fact on m >= 21,
where all 206 witnesses and schemas are valid). The remaining machine
component of the structural theorem is the finite census enumeration
itself.

## Result 3: shadowing - `hl_shadowing.py` (HL_SHADOWING_OK)

Cap-admissible high-c witnesses exist ARBITRARILY FAR ABOVE the
Theorem Q20 threshold, but their states are S20 states (shadowed by
low-c census witnesses):

- Family W_A = (a=(A,0), f=(1,2), b=A+3), A >= 8: value form
  c = 2A+6 > 20, d = -2A^2-6A-4; cap-admissible iff
  m <= (A+1)(A+2)/(A-7); valid iff m >= A+4 (duplicate-stone
  collision at m = A+3). Nonempty admissibility window
  [A+4, floor((A+1)(A+2)/(A-7))] minus {2A+3}, length ~7, sliding to
  infinity with A: for EVERY m >= 111 some A works (S1, A in [8..130]
  exact window check, bad=0).
- At any window m, the state remove {A, 0, m-A-3} / add {-1,-2,m}
  has canonical decomposition (a=(0, m-A-3), f=(1,2), b=m-A) with
  c_canon = 2(m-A) <= 14 - a c <= 20 census witness. **Shadowing
  identity** state(W_A, m) == state(canonical, m): 217/217 window
  points for A in [100,130], bad=0 (S3).
- For A = 110 (window [114,120], entirely above threshold 111): every
  state is REACHABLE in the capped BFS (cap 20m) - hence an S20(m)
  state by Theorem Q20 - and equals the evaluation of a UNIQUE
  stable pattern at each m: P037, P056, P078, P107, P132, P162, P204
  (the (0, a2, 1, 2, a2+3) family, canonical c = 8..20) (S2, bad=0).

**Consequence**: admissibility alone does not control the boundary -
reachability (Theorem Q20) does. The H+L class is special: by Theorem
HL(K) it is admissibility-clean above K^2+K, while other classes
(e.g. H+L+L) admit infinitely many high-c cap-admissible families at
every large m; these are systematically shadowed (proved for the
W_A family) and do not enlarge the state-level witness space.

## Method

- BFS engine: `q20_extract.py` (verbatim dependency, git blob SHA-1
  178eb3b00dd0d99346c7b6601a96783b9c0083be, sha256 == the published
  q20 kit MANIFEST pin).
- Data inputs (sha256 == the published q20 kit MANIFEST pins):
  q20-patterns.json (207 patterns), q20-labels.json (206 labels),
  q20-boundary.json (127 boundary families). They live in `input/`;
  the scripts read them from cwd - run e.g.
  `cp input/*.json scripts/ && cd scripts && python3 hl_boundary_general.py`.
- All three scripts run twice, byte-identical (cmp); the logs are in
  `output/` (run1 == run2 for each).

## Files

- scripts/hl_boundary_general.py   - Theorem HL(K) P0-P4
- scripts/q20_label_universal.py   - universal labeling U-A..U-D
- scripts/hl_shadowing.py          - shadowing S1-S3
- scripts/q20_extract.py           - verbatim dependency (block BFS)
- input/q20-patterns.json          - verbatim data (q20 kit pin)
- input/q20-labels.json            - verbatim data (q20 kit pin)
- input/q20-boundary.json          - verbatim data (q20 kit pin)
- output/hl-general-run{1,2}.log
- output/label-universal-run{1,2}.log
- output/hl-shadowing-run{1,2}.log
- README.md, MANIFEST-sha256

## Epistemic status

- Theorem HL(K): **proved** (universal K >= 2, hand proof; P0-P4
  machine-check the arithmetic and the finite instances K in [2..16];
  P3 reachability of the extremal state is computed evidence for
  K in [2..16]).
- Universal labeling: the 206 family identities are **proved** (exact
  coefficient/interval identities per pattern; the underlying data
  are the published machine-verified census and labels).
- Shadowing: the W_A family analysis is **proved** (window formula,
  shadowing identity); the reachability of W_110's states at
  m in [114,120] is computed (BFS); the general claim "every
  cap-admissible witness state at m >= 111 is an S20 state" remains
  open.
- 11x11 empty board: UNKNOWN, untouched. No verdicts consumed. The
  n11 lane is not touched. check.py/build.py not run (no repo
  checkout, fast-lane convention, disclosed). Owner's computer
  unreachable (scheduled task).
