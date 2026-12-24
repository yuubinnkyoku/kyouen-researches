# 0930z fastlane session (2026-12-24): SNF(M'_q) full table, universal w-law UW, q=61 extraction

Session scope: (a'') SNF(M'_q) complete table q=3..61 with the CR3 gap located at the
invariant-factor level; (b) universal w-law UW discovered and verified at the E and X
levels with a proved phi-toolkit and a partial proof reduction; (c) q=61 extraction
(U1 certificate extension, U2 det F, CR3-K test).

All computations run from extraction data only (cprime_data JSONs, byte-identical to the
published kits); no re-extraction except the new q=61 run.

## §1 SNF(M'_q) complete table and CR3-K

**Setup.** For each odd prime q, h=(q+1)/2, let M'_q be the h×h integer matrix
M'_q = [E[0]; (E[i]-E[0])/2 for i=1..h-1] (rows: E[0] and halved differences).
Lemma CR (proved earlier, K-series): det M'_q = ± det C_q, and ker2 B(E_q) = ker2 M'_q
(mod-2 kernels agree). So the SNF of M'_q is the SNF of an integral lift of the mod-2
boundary matrix B, and det C_q = |det M'_q|.

**Computed table (snf_table.py -> outputs/snf2_all.json, all q = 3..61, 17 primes):**

| q | h | dim ker B | v2(det C) | gap | e2 of even inv. factors | nonunit SNF | det C |
|---|---|-----------|-----------|-----|--------------------------|-------------|-------|
| 3 | 2 | 0 | 0 | 0 | - | [] | 1 |
| 5 | 3 | 0 | 0 | 0 | - | [] | 1 |
| 7 | 4 | 0 | 0 | 0 | - | [] | 1 |
| 11 | 6 | 2 | 2 | 0 | [1,1] | [2,2] | 4 |
| 13 | 7 | 0 | 0 | 0 | - | [3] | 3 |
| 17 | 9 | 2 | 2 | 0 | [1,1] | [2,2] | 4 |
| 19 | 10 | 0 | 0 | 0 | - | [3,3] | 9 |
| 23 | 12 | 0 | 0 | 0 | - | [7,7] | 49 |
| 29 | 15 | 0 | 0 | 0 | - | [5,25] | 125 |
| 31 | 16 | 0 | 0 | 0 | - | [97,97] | 9409 |
| 37 | 19 | 0 | 0 | 0 | - | [571,571] | 326041 |
| 41 | 21 | 2 | 2 | 0 | [1,1] | [254,1270] | 322580 |
| 43 | 22 | 0 | 0 | 0 | - | [1059,1059] | 1121481 |
| 47 | 24 | 0 | 0 | 0 | - | [1649,1649] | 2719201 |
| 53 | 27 | 0 | 0 | 0 | - | [22049,154343] | 3403108807 |
| 59 | 30 | 4 | 6 | 2 | [1,1,2,2] | [2,2,17900,17900] | 1281640000 |
| 61 | 31 | 0 | 0 | 0 | - | [4153, 20765] | 86237045 |

(q=61: 3 does not divide h=31, dim ker B = 0 as predicted by E3K/CR3-K.)

**q=59 structure (first case with an invariant factor divisible by 4):**
SNF(M'_59) = [1^26, 2, 2, 17900, 17900], 17900 = 2^2·5^2·179 = 4·4475.
The odd part of det C_59 is 4475^2 (5^2·179)^2, confirming gamma = delta = 4475 at the
odd-part level (K3177's gamma/delta are odd-part invariants).

**SNF-theory framework (PROVED, elementary).** For any integer matrix M with SNF
M = UDV, U,V unimodular: M mod 2 = (U mod 2)(D mod 2)(V mod 2) with U mod 2, V mod 2 in
GL_h(F_2), hence
  corank(M mod 2) = #{i : d_i even}      ("dim ker B = number of even invariant factors")
  v2(det M) - corank(M mod 2) = sum over even d_i of (e_i - 1) >= 0,
where e_i = v2(d_i). Applied to M = M'_q this locates the CR3 gap exactly:
**the CR3 gap equals sum(e_i - 1) over the even invariant factors of M'_q**, and the
observed failure "4 != 6" at q=59 is precisely e2 = [1,1,2,2]: two invariant factors
divisible by 4.

**CR3-K conjecture (new, sharpens the old "gap in {0,2}").** Write dim ker2 B(E_q) = 2k.
Then the 2-adic exponent multiset of the invariant factors is
  e2 = [1,1,2,2,...,k,k]   (each of 1..k twice),
equivalently v2(det C_q) = k(k+1) and gap = k(k-1).
Fits all 17 primes q<=61 (k=0: v2=0, 13 primes; k=1: q=11,17,41, v2=2; k=2: q=59, v2=6).
The old "gap in {0,2}" is superseded: gap = k(k-1) grows without bound (k=3 -> gap 6).
Consistency: #even factors = 2k = dim ker B, matching the proved SNF-theory identity,
and compatible with E3K (ker = (E_3)^k pattern).

**Odd-part side observation (recorded, unexplained).** For most q the two largest
invariant factors have equal odd parts (d,d): q=19..47,59. Exceptions with ratio:
q=29 [5,25] (x5), q=41 [127,635] (x5), q=53 [22049,154343] (x7), q=61 [4153,20765]
(x5), and q=13 has a single nonunit factor [3]. det C is a perfect square exactly
for q in {3,5,7,11,17,19,23,31,37,43,47,59} and not for q in {13,29,41,53,61}
(all five = 1 mod 4, but 5,17 = 1 mod 4 are squares, so it is not a clean mod-4
law; however every q = 3 mod 4 in range has square det C).

## §2 Universal w-law UW

**Statement (conjectured, all q).** Let rho be the row involution with
tau_{rho(j)} = s(tau_j) (s = pair involution on secant classes, s(P) = pairrep(P+h)),
and w_j(P) = E[j][P]·E[j][s(P)]. Then

  UW:   w_{rho(j)}(P) = chi(-1) · w_j(P)     for all rows j and secant classes P,

including diagonal (tangent) entries. chi(-1) = +1 if q = 1 mod 4, -1 if q = 3 mod 4.

**E-level verification (analyze_wlaw.py -> outputs/wlaw_decomp.json).** All 17 primes
q=3..61, all h^2 pairs (j,P) per prime, diagonal cases included: **0 failures in 5372
cases** (4411 for q<=59 + 961 at q=61). The old N10-style check w_{rho(j)} = -w_j fails exactly and only on q = 1 mod 4
(all cases), i.e. N10's "failure branch" is the chi(-1)=+1 branch of UW: N10 was the
q=3 mod 4 shadow of a universal law.

**X-level verification (xlaw.py -> outputs/xlaw.json).** For q in {5,7,11,13,17,19},
using E[j][P] = chi(X[j][P]) (proved, K3139): the ratio
R = X[rho j][P]·X[rho j][sP] / (X[j][P]·X[j][sP]) satisfies **-R is a square in GF(q)**
(0 failures; equivalently chi(-R)=+1, i.e. the X-level shadow of UW).

**UW => N9 (proved implication).** Summing UW over j: for q = 3 mod 4, rho has no fixed
row, so sum_j w_j(P) = sum over rho-orbits (w_j + w_{rho j}) = (1+chi(-1))·(...) = 0.
Hence #equal = #negated = h/2 per pair, which is N9's per-pair h/2 uniformity. For
q = 1 mod 4 the fixed row contributes w_{j0}(P) and uniformity genuinely fails.

**Phi-toolkit (PROVED; numerically verified q=3..31, 200 samples each, ALL PASS,
phi_toolkit.py -> outputs/phi_toolkit.json).** With g2 a generator of GF(q^2)*,
zeta = g2^{q-1}, eta = g2^{q+1}, h=(q+1)/2, g_a = g2^a:
  CHART-FORM: det(g_a,g_b) = g2^{a+b}(zeta^a - zeta^b)/(g2 - g2^q)  [GF(q)-valued]
  DET-SHIFT:  det(g_{a+h},g_{b+h}) = -eta · det(g_a,g_b)
  DET-CROSS:  det(g_{a+h},g_b) = -det(g_a,g_{b+h})
  CHI-ETA:    eta generates GF(q)*, hence chi(eta) = -1
  PHI-PROD:   phi(a+h,b)·phi(a,b+h) = chi(-1),  phi = chi(det)
CHART-FORM is the engine (chart determinant in closed form); DET-SHIFT/DET-CROSS are
immediate; CHI-ETA is a norm/generator fact; PHI-PROD follows from DET-CROSS + CHI-ETA
up to the chi(-1) factor contributed by the norm of the cross term.

**Lambda-level reduction (computed, q=5..19; the precise proof target).** By HB
(K3136, proved), every halfbit is a label comparison: for the secant points of (j,P)
(two points of line j in class c_P(j), with EQUAL full labels lambda(j,P) in
{c, c+(q+1)}), dl = (-1)^[lambda(j,P) != c_P(j)]; the tangent entry is the same bit for
the tangent point; u_P is the tangent-row Vieta bit. Hence

  E[j][P] = (-1)^lbit(j,P) * u_P^[P != P_tau(j)] * [c_P(j) = i2_P]

and UW is equivalent to a mod-2 identity on the lambda-bits plus u-compensation.
lambda_probe.py (-> outputs/lambda_probe.json) reconstructs E from labels+u_P alone
and reproduces UW with 0 failures for q=5..19 (all (j,P)), validating the reduction.
The joint tabulation (off-tangent cases, all 6 primes) reveals the structure:

- **LINKED ALIGNMENT (computed law, q=5..19, 0 exceptions)**: the class-alignment bit
  a = [c_P(rho j) = c_P(j)] equals the bit b = [c_{sP}(rho j) = c_{sP}(j)] in EVERY
  case: alignment happens simultaneously for P and s(P). (Only (a,b) in {(1,1),(0,0)}
  occur.) This sharpens the negative result "S1 false": misalignment, when it occurs,
  is s-synchronized.
- **ALIGNED-FLIP PARITY (computed law, q=5..19, 0 exceptions)**: in aligned cases
  (a=b=1), no u-factor occurs and
    lbit(rho j,P)+lbit(rho j,sP)+lbit(j,P)+lbit(j,sP) = [q = 3 mod 4]  (mod 2),
  i.e. the number of s-pair columns whose full label flips by (q+1) under rho is odd
  exactly when q = 3 mod 4. In K*/(K*)^2 terms: the product of the four labels
  lambda(rho j,P)·lambda(rho j,sP)/(lambda(j,P)·lambda(j,sP)) has Klog-class
  (q+1)·[q=3 mod 4] mod 2(q+1) — a clean target for a geometric proof via the
  half-period shift machinery of K3177 (NEG-class/pair/row).
- **MISALIGNED COMPENSATION (computed, = UW in that regime)**: in misaligned cases
  (a=b=0) the u-product satisfies u_P·u_{sP} = (-1)^{s4}·chi(-1), which is exactly UW
  restated; the two regimes together are equivalent to UW.

So the remaining proof burden splits into two independent geometric statements
(linked alignment; aligned-flip parity) plus the misaligned regime of UW itself.

**Negative results (recorded to prevent re-search).**
- S1: selection alignment sel_{rho(j)}(P) = sel_j(P) is FALSE (fails ~half of
  off-diagonal cases for every q >= 7; e.g. q=59: 420/840).
- S1b: same on s(P): FALSE (same counts).
- D1: dl-product law dl_{rho j}(c_P)·dl_{rho j}(c_{sP}) = -dl_j(c_P)·dl_j(c_{sP}) is
  FALSE in general (fails for all q = 1 mod 4 and partially for q = 3 mod 4,
  e.g. q=59: 220/840). The u_P factors compensate the misalignment.
- u_P is NOT constant for q >= 7 (takes both +-1; constant only q=3: {1}, q=5: {-1}).
- P1/P2 entrywise X-level laws are FALSE (P1_const = P2_const = False for all q probed);
  only the product-level law (-R square) holds.

## §3 q=61 extraction

Run: `python3 scripts/extract_q59.py 61` (same 3-fix GF4Lite2 stack as q=59),
started 10:00:12Z, finished 10:35:32Z (**2120s, peak RSS 919MB**, memcg 1.09GB).
Outputs: cprime_data_q61.json (0400z format, 31 pairs / 31 asym rows / 930 sec
entries), cprime_core_q61.json.

Results (h = 31, 3 does NOT divide h):
- **dim ker2 B(E_61) = 0** — E3K (K3163) predicts k=0, CR3-K (K3178) predicts
  v2(det C) = 0: both confirmed. Shadow exceptions remain {11, 17, 41, 59}.
- det E_61 = −92596321994670080 ≠ 0 → **U1 certificate extended to q <= 61**.
- det C_61 = 86237045 = 5·4153², v2 = 0. CR2 (det E = ±2^30 det C) ✓,
  CR3 (0 = 0) ✓, CR4 (odd parts) ✓.
- **det F_61 = 667776158564215686 ≠ 0** (detF_from_data.py, 61 = 1 mod 4) →
  **U2 certificate extended to q <= 61**.
- **SNF(M'_61) = [1^29, 4153, 20765]**, 20765 = 5·4153: the "single small
  prime x square" odd-part type (like q=29 [5,25], q=41 [127,635],
  q=53 [22049,154343]), SNF ratio 5. det C is NOT a perfect square, so the
  non-square det C set is now {13, 29, 41, 53, 61} — ALL = 1 mod 4, while
  every q = 3 mod 4 in range (3,7,11,19,23,31,43,47,59) has square det C.
  (q = 5, 17 = 1 mod 4 are squares, both dim ker B = 2, so the =1 mod 4 side
  has no clean law yet.)
- **UW at q=61: 0 failures / 961 (j,P) cases** (17th prime, E level).
  Old N10 sign fails 961/961 = the chi(-1)=+1 branch, as expected.
  S1 fails 432/900, D1 fails 552/900 (diagnostics, negative results).
- rho fixed rows = 1 (q = 1 mod 4) ✓ RHO-FIX.
- Memory: peak 919MB of 1.09GB. Scaling to q=71 (~1.15-1.25x on tables and
  geometry) would exceed the budget; see §4.

## §4 Residual leads

- q=71 does NOT fit in the current stack: projected peak ~1.4-1.6 GB vs 1.09 GB memcg.
  The dominant costs are the GF(q^2) log/alog tables (~200 MB at q=71) and the
  line_list/point_lines incidence lists (~420 MB). Flat array('i') incidence would save
  ~230 MB, still insufficient. Candidate routes: (a) streaming census that never
  materializes point_lines, (b) per-line-orbit chunked extraction with checkpointing,
  (c) recompute-on-the-fly geometry with canonical-form hashing only.
- UW full proof: complete the selection-misalignment case analysis with the phi-toolkit;
  the target identity is w_{rho j}(P) = chi(-1) w_j(P) with all four entries expanded
  via CHART-FORM.
- CR3-K: test k=0 prediction at q=61 (3 does not divide h=31 -> dim ker B = 0,
  v2(det C) = 0 expected); next k>=1 test is q=71 (3 | h=36).

## §5 det F kernel structure (addendum, same session)

Run: `python3 scripts/detf_kernel.py` (uses the saved extraction data for all
q = 1 mod 4 in range). Output: `outputs/detf_kernel.json`.

F = E with the tangent diagonal zeroed. Computed observations, 8/8 primes
q = 5, 13, 17, 29, 37, 41, 53, 61 (all q = 1 mod 4 with saved data):

- **dim ker2 F = 1 for every q, and the kernel is spanned by the all-ones
  vector 1**: every row of F has an even number of odd entries
  (`ker2_F_is_all_ones: true` 8/8). Zeroing the tangent diagonal *creates*
  this kernel: at primes with dim ker2 B(E) = 0 (e.g. q = 61) the all-ones
  vector is NOT in ker2 E, so the row sums of E reduce mod 2 to the tangent
  diagonal entries. Proof lead: a row-parity argument on the dl/w factor
  structure of E entries.
- **v2(det F_q) = 1 if q = 5 mod 8, = 2 if q = 1 mod 8** (8/8). Together with
  dim ker2 F = 1 this pins the 2-part of SNF(F_q) to **[2]** (q = 5 mod 8)
  resp. **[4]** (q = 1 mod 8): exactly one even invariant factor, of
  2-valuation 1 resp. 2. Conjecture (only 2 data points, q = 17, 41, on the
  q = 1 mod 8 side): the even invariant factor is 2 if chi(2) = -1 and 4 if
  chi(2) = +1, i.e. v2(det F_q) = 1 + [chi(2) = +1].
- **The squarefree kernel of det F is supported on {2, 3} only** (8/8):
  det F_q = ±2^v · m · s² with m ∈ {1, 3}. Contrast: the det C kernels in
  range are {1, 3, 5, 7} (q = 13: 3, q = 29: 5, q = 41: 5, q = 53: 7,
  q = 61: 5). So F is arithmetically much "closer to a square" than C.
- m = 3 exactly at q = 37, 61 so far. All of q = 13, 37, 61 have 3 | h, so
  3 | h is necessary but NOT sufficient (q = 13 has m = 1) in current data.
  No relation between the det F kernel and the det C kernel is apparent
  (q = 13: detC kernel 3 / detF kernel 1; q = 37: 1 / 3; q = 61: 5 / 3).

Status: computed observations on 8 primes; no universal claim. Next data
point for the q = 1 mod 8 branch and the m = 3 branch: q = 73 (1 mod 8,
3 | h = 36) — requires the q >= 71 memory route of §4.

## §5.1 Upgrade: the all-ones kernel of F is PROVED (same session, follow-up)

The first bullet of §5 ("proof lead: a row-parity argument") closes trivially,
and the observation is upgraded from computed to proved:

**PROVED (universal, all q = 1 mod 4).** 1 ∈ ker2 F_q.
Proof: dl and tang_D are ±1 by the extraction pipeline (cprime_data.py
asserts `abs(dl) == 1`; verified across all 5114 sec entries and all rows of
the 17 saved primes). Hence E is a ±1 matrix and E mod 2 = J (all-ones
matrix). F has order h = (q+1)/2 (odd for q = 1 mod 4), each row has exactly
one zero (at column tau_j) and h−1 entries ±1; mod 2 every ±1 entry is 1, so
each row sum ≡ h−1 ≡ 0 (mod 2). ∎

Corollaries and consequences for the rest of §5:
- E·1 ≡ h·1 (mod 2): for q = 1 mod 4 (h odd) every row sum of E is odd, so
  1 ∉ ker2 E — the published dim ker2 B(E) = 0 primes are consistent
  trivially. For q = 3 mod 4 (h even) E·1 ≡ 0, i.e. 1 ∈ ker2 E always; the
  core reduction (Lemma CR, K3162) is what removes this trivial vector.
- For the six q = 5 mod 8 primes, v2(det F) = 1 (computed) now PROVES
  corank(F mod 2) = 1 exactly (two or more even invariant factors would
  force v2 ≥ 2). For q = 17, 41 corank = 1 is computed directly. Universal
  conjecture remaining: corank(F_q mod 2) = 1 for all q = 1 mod 4.
- Negative result (recorded to prevent re-search): any mod-2 statement
  about E entries is vacuous because E mod 2 = J. In particular the
  tempting "pair symmetry" E[j][s(P)] ≡ E[j][P] (mod 2) holds trivially
  for ALL (j, P) at every q (checked: 0 failures / 5224 cases, both
  q = 1 and 3 mod 4) and carries no information.
  The non-trivial content of §5 is exactly: v2(det F) = 1 + [q = 1 mod 8],
  corank(F mod 2) = 1, and the {2, 3}-supported squarefree kernel of det F.

## §6 UW corollary bundle: UW-X equivalent form + Gram/product laws (addendum 3)

Run: `python3 uw_corollaries.py` (saved extraction data only, all 17 primes).
Output: `outputs/uw_corollaries.json`. All checks 0 failures.

**UW-X (EQUIVALENT to UW, proved equivalence).** With
X[j][P] := E[j][P]·E[ρ(j)][P]:
    X[j][s(P)] = χ(−1)·X[j][P]   for all (j, P).
Proof of equivalence (elementary ±1 arithmetic):
X[j][P]·X[j][sP] = w_j(P)·w_{ρj}(P), and UW says w_{ρj} = χ(−1)·w_j with
w² = 1. So UW-X is literally UW restated in the "cross-row chart" X: the
matrix X is s-equivariant (s-antisymmetric for q = 3 mod 4, s-symmetric for
q = 1 mod 4). This reframes the UW proof burden: the λ-probe decomposition
(linked alignment + aligned-flip parity + misaligned u-compensation, §2) is
exactly UW-X read in λ-bits. Verified 0/5372 (all 17 primes, tangent
diagonal included).

**Corollaries for q = 3 mod 4** (s and ρ fixed-point-free, χ(−1) = −1;
all PROVED as UW implications, all verified 9/9 primes):
- GRAM-ZERO: the column Gram G = E^T E satisfies G[P][sP] = Σ_j w_j(P) = 0
  (sum over ρ-orbits: w_j + w_{ρj} = 0).
- RG-ZERO: the row Gram R = E E^T satisfies R[j][ρj] = Σ_P X[j][P] = 0
  (sum over an s-transversal: X[j][P] + X[j][sP] = 0 by UW-X).
- RP-CHI2: row products rprod_j = ∏_P E[j][P] satisfy
  rprod_{ρj} = χ(2)·rprod_j. Proof: ∏ over an s-transversal T (|T| = h/2)
  of w_j(P) = rprod_j (each column once), and UW multiplies by
  χ(−1)^{h/2} = (−1)^{(q+1)/4} = χ(2) for q = 3 mod 4.
- CP-CHI2: column products cprod_P = ∏_j E[j][P] satisfy
  cprod_{sP} = χ(2)·cprod_P. Proof: cprod_P·cprod_{sP} = ∏_j w_j(P) = χ(2)
  (ρ-orbit), and cprod² = 1.

**Corollaries for q = 1 mod 4** (exactly one s-fixed pair P0, one
ρ-fixed row j0, χ(−1) = +1; all PROVED as UW implications, verified 8/8
primes, 0/132 each):
- RP-FIX: rprod_{ρj} = rprod_j · E[j][P0] · E[ρj][P0].
  Proof: the s-transversal contains P0, which contributes E[j][P0]² = 1,
  so ∏_{P∈T} w_j(P) = rprod_j / E[j][P0]; UW with χ(−1) = +1 equates the
  ρj and j versions.
- CP-FIX: cprod_P · cprod_{sP} = w_{j0}(P).
  Proof: ∏_j w_j(P) = ∏ over ρ-orbits of (w_j·w_{ρj}) · w_{j0}(P) =
  χ(−1)^{(h−1)/2}·w_{j0}(P) = w_{j0}(P).

Status: every statement above is a PROVED implication (UW ⟹ corollary);
UW itself remains conjectural (0 failures q = 3..61, K3179). The corollary
verification (0 failures across 5372 + 132 + 132 + 9·(h summed) cases) is
an independent re-confirmation of UW through derived consequences.
