# Pencil–trace bridge on ALL non-spread lines — derivations (0630z session)

Session: 2026-12-24 0630z fastlane (continuation of the 0500z→0600z bridge
work). All derivations below are universal (pure algebra over GF(q), q any
odd prime); the numerical verification (verify_bridge.py, q ∈
{5,7,11,13,17,19,23,29,31,37}) is an independent cross-check and is NOT
part of the proofs.

This session closes the twin/partner caveat of the 0600z kit: BRIDGE and
its corollaries hold for EVERY non-spread line, and the verification now
covers every non-spread line orbit (all 2q per q), not only the
asymmetric a_-rep orbits.

## 0. Setup and orbit structure

Same model as the 0600z notes §0. Recall the line-orbit structure
(K3071):

- The non-spread line orbits are exactly the 2q members of the q M-pairs.
  Each M-pair is a pair of line orbits (a_, b_) with t constant on it
  (K3071 Lem 1.2: t is σ- and M-invariant, hence M-pair-constant).
- K3071 Thm 4.1: each t₀ ∈ GF(q) is taken by exactly q²+1 non-spread
  lines = exactly 2 line orbits = exactly 1 M-pair. So the t-fiber over
  each t₀ IS one M-pair, and t : {non-spread M-pairs} → GF(q) is a
  bijection (asymmetric M-pairs onto {t_P}, twin M-pairs onto
  GF(q) ∖ {t_P}).
- The 0600z kit verified BRIDGE on the a_-rep orbits of the asymmetric
  M-pairs only. The two remaining orbit families are: the a_-orbits of
  the twin M-pairs ((q−1)/2 per q) and the b_ partner orbits of all
  M-pairs (q per q). There are NO other non-spread orbits (2q total).

## 1. The 0600z proof is line-type-free (scope observation)

The BRIDGE derivation (0600z notes §2–§3) uses only:

- (LIN), a class-only lemma on K (no line involved);
- K3109 Lemma (D) disc(T_{c+h})·N(g_{c+h}) = 2(t−t_P(c)), proved for
  every non-spread line (2350z closure kit; equivalent to K3071 Lem 2.2
  / (2.3) under a change of normalization; verified numerically over all
  non-spread line orbits);
- the m-normalization m(u0, v2) = τ·τ_K, available for every non-spread
  line (m = 0 exactly on the 2 spread orbits per q).

Hence, with no new algebra:

**Theorem (BRIDGE-ALL).** For every odd prime q, every non-spread line
ℓ = ⟨u0, v2⟩ in its m-normalized basis, and every class c ∈ Z_{q+1}:

    2 · N(g_{c+h}) · Δ_c = (t(ℓ) − t_P(c)) · det(g_{c+h}, g_c)²   in GF(q).

Likewise XLAM (disc(T_{c+h}) = 4Δ_c/det(g_{c+h},g_c)²), DISC, and CHI
hold verbatim for every non-spread line.

The only parts of the 0600z notes that DO reference the line type are
(P4)/KAPPA (the factorization Δ_c = κ_j·det(g_{i₁},g_c)·det(g_{i₂},g_c)
needs the tangent pair {i₁, i₂}, so it is an asym-type statement) and
the case split in the degenerate dichotomy (§5b), whose case (b) is now
shown to be asym-only (T2 below).

Also line-free is the pencil root-set fact used for tangency: for ANY
line ℓ = ⟨u0, v2⟩ (any basis, no normalization needed for this),
P_c(r,s) = det(N(ru0+sv2), g_c) vanishes exactly at the class-c points
of the line, because det(N(x), g_c) = 0 ⟺ class(N(x)) = c (and
N(x) ≠ 0 for x ≠ 0). So Δ_c = 0 ⟺ P_c has a double root ⟺ the line
meets the class-c orbit in exactly one point ⟺ class c is TANGENT.

**Corollary (tangency, pencil side, all lines).** For every non-spread
line ℓ and every class c:  class c tangent to ℓ  ⟺  Δ_c = 0  ⟺
t(ℓ) = t_P(c).  (K3071 Lem 2.2's criterion on the pencil side, now for
every non-spread line.)

## 2. Corollaries for twin-type lines

Call a non-spread line **asym-type** if t(ℓ) ∈ {t_P} and **twin-type**
otherwise. By K3109 (iv) + K3111 this is equivalent to
χ(t²−N(m²)) = −1 (asym-type) / +1 (twin-type); this is a t-only
distinction, so both orbits of an M-pair always have the same type
(t is M-pair-constant).

**(T1)** A twin-type line has NO tangent class: by the Corollary above,
tangency at c would force t = t_P(c) ∈ {t_P}. In particular
Δ_c ≠ 0 for every class c. (Numerically: TWIN/TWIN-COMP checks.)

**(T2)** At the degenerate class c₀ = class(Nu) (α_{c₀} = 0,
Δ_{c₀} = β_{c₀}²), a twin-type line has β_{c₀} ≠ 0: the
degenerate-tangent case (b) of the 0600z notes §5b NEVER occurs for
twin-type lines. All degenerate-tangent rows are asym-type (this kit's
census: 45 rows over q ≤ 37, of which 17 on asym a_-orbits and 28 on
partner orbits; each has t ∈ {t_P}, consistent with T1 since a
degenerate-tangent row has c₀ tangent).

**(T3)** For every non-spread line ℓ with n ∉ GF(q)*·g_{c₀}
(β_{c₀} ≠ 0): χ(t(ℓ) − t_P(c₀)) = χ(2)·(−1)^{c₀+h} — a class-only
value. The map c₀ ↦ χ(t(ℓ) − t_P(c₀)) is therefore a function on ALL
non-spread lines (verified: singleton fibers across all 2q orbits per
q, c0_chi in the outputs).

**(T4)** (profile, pencil route, all lines) For every non-spread line
and every class c: c is secant ⟺ χ(2)(−1)^{c+h}χ(t−t_P(c)) = +1,
tangent ⟺ t = t_P(c), empty ⟺ the character is −1. (K3071 Thm 2.3's
profile criterion re-derived on the pencil side for every non-spread
line: CHI + the tangency Corollary.)

## 3. Verification (independent cross-check, NOT part of the proofs)

scripts/verify_bridge.py (extended this session; supersedes the 0600z
version, which checked asym a_-orbits only) runs three line loops:

- asym loop: a_-orbits of the asym M-pairs — TAN (tangent pair {i₁,i₂}
  from the nmat halfbit sums: t_P(i) = t_j, Δ_i = 0), KAPPA ((P4)
  c-independence + the K0 closed form at c₀), plus the common checks;
- twin loop: a_-orbits of the twin M-pairs — TWIN (no class with
  t_P(c) = t_j, Δ_c ≠ 0 ∀c), TWCHI (K3111 re-check: χ(t_j²−N(m²)) = +1;
  asym lines: −1), plus the common checks;
- all loop: every remaining non-spread orbit (the b_ partner orbits) —
  TANall (nmat halfbit sum 1 ⟺ t_P(c) = t_j ⟺ Δ_c = 0, per class),
  plus the common checks;

where the common per-class checks are XLAM, DISC (K3109 Lemma (D)
re-verified in this normalization), BRIDGE (exact), CHI, and the common
per-line checks are the DEG dichotomy at c₀ (α = 0, Δ_{c₀} = β², the
case (b) consistency, the class-only χ of T3) and the c₀ ↦ χ function
property over all lines. LIN and PAIRC are as in the 0600z kit.
TWIN-COMP re-checks the partition {t_P values} (exactly (q+1)/2
distinct) ⊔ {twin t-values} ((q−1)/2 distinct) = GF(q).

Coverage: all 2q non-spread line orbits per q (the 2 spread orbits are
skipped, m = 0), i.e. every non-spread orbit of the geometry.

Results (outputs/verify_bridge.json): ALL PASS for q ∈
{5,7,11,13,17,19,23,29,31,37}; 384 non-spread orbits verified; 9812
per-class row checks; 5108 LIN checks; 0 fails. Degenerate-tangent rows:
45 total (17 asym a_-orbits: 1,1,1,3,2,1,2,2,2,2 per q as in the 0600z
kit; 28 on partner orbits: 2,1,3,2,4,2,2,2,4,6 per q), all asym-type
by T2. c₀ ↦ χ: singleton fibers for every q.

Runtime: q ≤ 23 one batch ~22 s; q = 29 ~84 s; q = 31 ~115 s;
q = 37 ~268 s (foreground; a background/nohup attempt does not survive
between tool calls in this sandbox — noted for the q = 41 split-run
plan).

## 4. Structural cross-checks (data only; the statements are K3071's)

These were re-verified numerically with this kit's own t implementation
(they are proved in K3071; recorded here as independent cross-checks):

- t(a_) = t(b_) for every M-pair (t is M-pair-constant), q ≤ 23.
- Exactly 2 non-spread orbits per t-value and the 2 orbits form the
  M-pair (K3071 Thm 4.1), q ≤ 23: the t-multiset over all non-spread
  orbits has multiplicity exactly 2 everywhere.
- Partner b_-orbits of asym M-pairs are asym-type and of twin M-pairs
  twin-type (χ(t²−N(m²)) is t-only), q ≤ 19 type probe: per q the
  partner orbits split (q+1)/2 asym-type / (q−1)/2 twin-type.

A near-miss worth recording: an initial reading of the partner orbits
as "non-M-pair lines" was wrong — there are no non-M-pair non-spread
orbits; the b_ orbits are the second members of the M-pairs. The
verification coverage statement (all non-spread orbits) is unaffected.

## 5. Leads

- The G[Q][P] = Σ_j E[j][Q]E[j][P] character-sum route (0600z §6) now
  has its obstruction √(t_j − t_P(c)) uniformly in t-space for ALL
  non-spread lines; whether summing over the doubled orbit fibers helps
  the j-sum is open (the E-matrix is indexed by M-pair rep lines, so
  this needs care).
- q = 41: geometry build exceeds the 300 s tool window (q = 37 already
  takes ~4.5 min); needs a split run (build → cache → verify) as in the
  0500z plan. The proofs are universal, so this is only a coverage note.
