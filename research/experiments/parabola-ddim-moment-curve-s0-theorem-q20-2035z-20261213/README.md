# Theorem Q20: universal closed form of the reachable state set at cap 20m (d=2m)

Kit date: 2026-12-13 20:35Z session (fast lane, s0 parabola moment curve).
Extends Theorem Q / Q' (K2284, cap 14m-70 -> S41 and cap 14m-14 -> S54) to
cap = 20m, closing the top open item of K2287 section 7 ("cap 20m reachable
state set closed form is still open").

## Claim (proved, universal)

Let d = 2m, W = [0..m-1] u [m+1..4m] (relative coords, 4m stones, single
hole at m), unit exchange = block bottom x -> x-1 paired with block top
y -> y+1 (sum-preserving), states kept while cumulative
inc = norm(X) - norm(W) <= cap = 20m (census semantics: inc <= 0 kept).

**For all m >= 111 (tight), the reachable state set is EXACTLY S20(m)**,
where S20(m) = { schema_eval(p, m) : p in the 207 affine patterns of
output/q20-patterns.json, evaluation valid, inc_p(m) <= 20m }.
207 patterns, 159 distinct affine value forms, all with c <= 20
(and c = 20 only with d <= 0).

The threshold 111 is tight: at m = 110 the boundary family B119
(inc = 22m - 220) is still reachable (22*110-220 = 2200 = cap exactly),
so the closure fails there.

## Method (critical-value method, Theorem Q machinery, K2284)

1. **Extraction** (`q20_extract.py`): lockstep BFS at (m0, m0+1) with
   m0 = 5000; canonical parent-tree paths give a bijection between the
   reachable sets; affine block-endpoint schemas and inc forms fitted
   from the pairs; the schema evaluations at m0+2 reproduce the m0+2
   reachable set EXACTLY (X3). Implementation cross-check X1: the block
   BFS reproduces the published census (d2m_deep_census) FULL state sets
   at m = 58 (233 states) and m = 100 (208 states) and identical value
   sets. Independence V1: re-extraction at m0 = 200 gives the identical
   207 schemas + inc forms.
2. **Crossings**: 56 distinct forms (+- shifts), 508 crossings,
   M_forms = 26: every form comparison is constant for m >= 26.
3. **Symbolic closure** at m_big = 26: all 3,723 pattern-exchange edges
   classify as invalid (790) / stay (1854, result schema == another
   pattern schema) / exit (1079, result inc form has c_r > 20, or
   c_r = 20 with d_r > 0), 0 fails. Exit root bounds collected
   (max bound 111).
4. **Tight threshold**: concrete closure scan passes down to m = 111
   and fails at m = 110; form closure re-verified at m_big = 111.
5. **Chains**: all 207 canonical parent chains verified symbolically
   step by step at m_big = 111 (207/207).
6. **Concrete**: BFS == S20(m) at m in {111, 112, 113, 10^4}.

## Boundary inventory (computed, finite complete, machine-verified)

For m in [33, 111) the reachable set is S20(m) plus boundary states.
`q20_boundary.py` fits them by per-pair canon lockstep and verifies the
FULL decomposition at every m:

- **127 affine boundary families** (output/q20-boundary.json), every inc
  form c*m+d with c in {22,...,36} (all even), each with an explicit
  presence interval [m_lo, m_hi] from affine validity + inc <= cap
  conditions. Longest-lived: B119 inc = 22m-220 on [23,110],
  B089 inc = 22m-198 on [22,99], B097 inc = 22m-180 on [21,90].
- **20 one-off residual states** (present at a single m only), listed
  explicitly in output/q20-verify-run1.log (m = 33: 14, m = 34: 2,
  m = 35: 1, m = 36: 2, m = 38: 1).
- Verification: for every m in [33, 111), observed extras == predicted
  family evaluations present at m, with 0 phantoms everywhere; the only
  residuals are the 20 listed one-offs (5 m values). Total extras over
  [33,111): 2022 states; 2002 covered by the 127 families.
- Consistency with the published VO5 census (K2287): nstates at m = 34 is
  334 = 207 stable + 127 extras; at m = 100 it is 208 = 207 + 1 (B119).

## Value corollary (proved for m >= 111)

The reachable value spectrum at cap 20m is exactly the 159 affine forms
(mu_2 .. mu_160 in output/q20-theorem-run1.log). mu-order is stable for
m >= 96 (binding pair 18m+12 vs 20m-180, flip at m = 96), so the closed
form mu_j table holds for all m >= 111. Matches published stability
points: mu_8..mu_14 = 8m-24..8m+2 (K2278), mu_49..mu_53 = 14m-8..14m+8
(K2287 VO7), mu_110 = 18m-4 (R), mu_112 = 18m+2 (L'(2)), mu_157..mu_160
= 20m-8, 20m-6, 20m-4, 20m (T, Q(2)/R(1), U, H(6;1)).

Attribution of all 159 forms at m = 100 against the published family
value sets (V3, `q20_verify.py`): pool/model 76, G/G2/H (F) 62, J/K 12,
L/M/N 3, Omega(16) 6, unattributed 0 - i.e. the state-level theorem
subsumes the K2287 VO5 value-level coverage scan.

Cross-checks against Theorem Q/Q': reachable(14m-70) (41 states) and
reachable(14m-14) (54 states) are state subsets of reachable(20m) at
m in {60, 100} (cap monotonicity), consistent with K2284.

## Files

- scripts/q20_extract.py    - block BFS, X1 cross-check, lockstep, X3
- scripts/q20_theorem.py    - crossings, closure, tight threshold, chains,
                              concrete checks, mu table
- scripts/q20_boundary.py   - boundary family fitting + full verification
- scripts/q20_verify.py     - V1 re-extraction independence, V2 residual
                              listing, V3 attribution
- scripts/{s0_minnorm_theorem,d2m_deep_census,d2m_deep_model,
  omega_family_check,family_coverage,jk_family_check,lmn_family_check,
  lpq_family_check}.py - verbatim dependencies (sha256 == published pins
  of the 1915z / 1950z kits, see MANIFEST-sha256)
- output/q20-extract-run{1,2}.log, q20-theorem-run{1,2}.log,
  q20-boundary-run{1,2}.log, q20-verify-run{1,2}.log - all four scripts
  run twice, byte-identical (cmp)
- output/q20-patterns.json  - the 207 patterns (tag, schema, inc, canon)
- output/q20-boundary.json  - the 127 boundary families + intervals

Run order: q20_extract.py 5000 && q20_theorem.py && q20_boundary.py &&
q20_verify.py (from the scripts directory; q20_patterns.json /
q20_boundary.json are written to the CWD and published here renamed with
dashes as output/q20-patterns.json / output/q20-boundary.json).

## Epistemic status

- Theorem Q20 (m >= 111, state set == S20(m)): **proved** (universal:
  affine extraction + form-constancy beyond M_forms=26 + symbolic
  closure + symbolic chains + concrete spot checks).
- Boundary inventory [33, 111): **computed** (finite complete
  enumeration; 127 closed-form families machine-verified per m;
  20 one-off states listed).
- Value corollary (159 forms, mu table): **proved for m >= 111**.
- 11x11 empty board remains UNKNOWN; this kit does not touch verdicts,
  the n11 lane, or generated regions; check.py/build.py not run
  (no repo checkout, fast-lane convention); user's computer
  unreachable (scheduled task).
