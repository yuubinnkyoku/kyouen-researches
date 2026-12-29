# caps-nt-universal-20261229 — Theorem NT (universal no-tie): the ladder never ties Φ(3), K8061 Conjecture C closes unconditionally, rung (2,1) is always above (R21), and the a_min case map is explicit

Fast lane, 2026-12-29. Candidate K-item: K8069 (provisionally numbered
K8068 at kit build; renumbered after the concurrent caps-x1-wedge lane took
K8068 at ~19:52Z, itself renumbering after our K8067 push at 19:34:27Z;
K8067 = caps-belowphi3 published by this lane). This kit upgrades K8067's
Lemma NT from a
labeled wide finite verification (q ≤ 80 × w ≤ 60) to a **universal theorem**,
removing the last caveat on K8067's Theorem BT and closing K8061's Conjecture C
unconditionally.

Depends on: K8067 (Theorem BT, Lemma NT finite, engine conventions),
K8061 (Conjecture C, M), K8053/K8059 (ladder monotonicity context),
K8058 (Φ conventions). Engine conventions identical to caps-belowphi3-20261229:
raw_S(p,q) = Σ_{ri∈D}[2C(k−ri,t) + ri·C(k−ri,t−1) − 2h] + ΣD, k = Σp,
D = [r ≤ t−1], h = #{r = t}, B = floor(raw_S/|D|), Φ(d) = 2C(N−d+1,t) +
(t−1)C(N−d+1,t−1) − 2(w−d) + (t−1), N = t(w−1), t = q−1. Ladder rung
(a, q−2) = profile (a, q−2, (q−1)^{w−2}), entries (t−a, 1); S(a,1) is its raw_S.

## Statement

**Theorem NT (universal, q ≥ 4, w ≥ 3, 0 ≤ a ≤ q−3)**: with
D(a) := 2Φ(3) − S(a,1),

  D(a) ∉ [−4, 17]   (D > 0 ⟹ D ≥ 18; D < 0 ⟹ D ≤ −5).

Consequences (all universal):
1. **No tie**: B(a, q−2) ≠ Φ(3) for every a (B = Φ(3) ⟺ S ∈ {2Φ(3), 2Φ(3)+1}
   ⟺ D ∈ {0, −1}, both excluded by the gap).
2. **a_min ≥ 1** whenever a_min := min{a : B(a,q−2) > Φ(3)} exists
   (D(0) ≥ 18 > 0 means rung 0 is strictly below).
3. **L = B(a_min − 1, q−2)** (the largest ladder value below Φ(3) is the rung
   immediately below the crossing); if no rung exceeds Φ(3), L = B(q−3, q−2).
4. **K8067 Theorem BT = K8061's M unconditionally**:
   below-Φ(3) tier = max{B(a_min−1, q−2), B(2,2)}. K8061 Conjecture C is now
   a theorem with no finite-verification caveat.

## Proof

The gap claim reduces to two universal lemmas plus induction on a.

**Lemma A (step, universal)**. For 0 ≤ a ≤ q−4:

  ΔS(a) := S(a+1,1) − S(a,1) = C(N−1,t−1) + 2C(N−t+a,t−1) + (t−1)C(N−t+a,t−2) + 1 ≥ 23,

with equality iff (t,w,a) = (3,3,0).

*Derivation*: S(a,1) = 2C(N−1,t) + aC(N−1,t−1) + a + g(N−t+a) + (t−1) − 4(w−2)
where g(m) = 2C(m,t) + (t−1)C(m,t−1). Only the a-linear term and g depend on a:
ΔS = C(N−1,t−1) + 1 + [g(m+1) − g(m)], and Pascal gives
g(m+1) − g(m) = 2C(m,t−1) + (t−1)C(m,t−2) with m = N−t+a.

*Lower bound (termwise, each term minimized at the corner t=3, w=3, a=0 and
monotone non-decreasing in each variable separately)*:
- C(N−1,t−1) = C(t(w−1)−1, t−1) ≥ C(2t−1,t−1) ≥ C(5,2) = 10;
- 2C(N−t+a,t−1) = 2C(t(w−2)+a, t−1) ≥ 2C(t+a,t−1) = 2C(t+a,a+1) ≥ 2C(3,2) = 6;
- (t−1)C(N−t+a,t−2) ≥ (t−1)C(t+a,t−2) = (t−1)C(t+a,a+2) ≥ 2·C(3,1) = 6;
- plus 1. Total ≥ 23. All monotonicity steps: C(n,k) is non-decreasing when n
  increases by ≥ 1 and k is fixed or increases by ≤ the n-increment with n ≥ k
  (diagonal monotonicity of Pascal's triangle); each application site has
  n ≥ k with slack ≥ 0 at the corner.

**Lemma B (base, universal)**. D(0) ≥ 18, equality iff (t,w) = (3,3).

*Closed form* (Pascal on C(N−1,t) = C(N−2,t) + C(N−2,t−1)):

  D(0) = 2C(N−2,t) + 2(t−2)C(N−2,t−1) − 2C(N−t,t) − (t−1)C(N−t,t−1) + t + 3.

*Case w ≥ 4*: group as [2C(N−2,t) − 2C(N−t,t)] + [2(t−2)C(N−2,t−1) −
(t−1)C(N−t,t−1)] + t + 3. Since t ≥ 3 gives N−t ≤ N−3 < N−2:
- first bracket ≥ 2C(N−2,t) − 2C(N−3,t) = 2C(N−3,t−1) (Pascal);
- second bracket ≥ [2(t−2) − (t−1)]C(N−2,t−1) = (t−3)C(N−2,t−1) ≥ 0.
So D(0) ≥ 2C(N−3,t−1) + t + 3, and N−3 = t(w−1)−3 ≥ 3t−3 gives
C(N−3,t−1) ≥ C(3t−3,t−1) ≥ C(6,2) = 15, hence D(0) ≥ 30 + 6 = 36 ≥ 18.

*Case w = 3* (N = 2t, N−2 = 2t−2, N−t = t): D(0) = f(t) where

  f(t) = 2C(2t−2,t) + 2(t−2)C(2t−2,t−1) − t² + 2t + 1,  f(3) = 18.

Write B(t) = C(2t−2,t−1) (central binomial C(2(t−1), t−1)) and use
C(2t−2,t) = ((t−1)/t)·B(t):

  f(t) = 2B(t)(t²−t−1)/t − t² + 2t + 1.

With B(t+1) = ((4t−2)/t)·B(t) (exact ratio C(2t,t)/C(2t−2,t−1)), the step is

  f(t+1) − f(t) = (2B(t)/t)·(3t² − t − 3 + 6/(t+1)) − 2t + 1.

For t ≥ 3: 3t² − t − 3 + 6/(t+1) ≥ 2t² (since t² − t − 3 ≥ 3 > 0 at t = 3 and
increasing) and B(t) ≥ B(3) = 6, so

  f(t+1) − f(t) ≥ (2·6/t)·2t² − 2t + 1 = 24t − 2t + 1 = 22t + 1 > 0.

f is strictly increasing on t ≥ 3 with f(3) = 18, so f(t) ≥ 18 for all t ≥ 3.
(Equality only at t = 3, i.e. q = 4, w = 3.)

**Induction (Theorem NT)**. D(0) ≥ 18 by Lemma B. Suppose D(a) ≥ 18; then
D(a+1) = D(a) − ΔS(a) ≤ 18 − 23 = −5 by Lemma A. Suppose D(a) ≤ −5; then
D(a+1) = D(a) − ΔS(a) ≤ −5 − 23 < −5 (ΔS ≥ 23 > 0). By induction,
D(a) ∈ (−∞,−5] ∪ [18,∞) for every 0 ≤ a ≤ q−3. ∎

The consequences 1–4 follow as in K8067: B = floor(S/2) and |D| = 2 for ladder
profiles give B = Φ(3) ⟺ S ∈ {2Φ(3), 2Φ(3)+1}; the gap excludes both. With no
ties, the ladder's below-Φ(3) values are exactly the rungs below a_min, whose
maximum is B(a_min−1, q−2) by the K8053 ladder monotonicity (S(a,1) strictly
increasing in a, ΔS ≥ 23 > 0 here reproves the needed strictness directly).
Substituting into K8067 Theorem BT (below-tier = max{L, B(2,2)}, unconditional)
gives BT = max{B(a_min−1,q−2), B(2,2)} = M.

## Verification (fail-closed gates, ALL PASS)

- **N1** ΔS identity vs engine (raw_S of both ladder profiles) and vs the
  closed form, 4914 pts (q=4..30 × w=3..15, all a); ΔS ≥ 23 with equality
  exactly at (q,w,a) = (4,3,0).
- **N2** termwise corner bounds (≥10, ≥6, ≥6) on 178,640 pts
  (q=4..80 × w=3..60, all a).
- **N3** D(0) closed form vs engine, 2072 pts (q=4..59 × w=3..39).
- **N4** w ≥ 4 Pascal bound chain: D(0) ≥ 2C(N−3,t−1)+t+3 ≥ 36 on 2016 pts;
  min bound value 36 (at q=4, w=4).
- **N5** w = 3: f(t) identity vs engine (197 pts, exact integer form, no
  division), f(3) = 18; exact rational step identity
  f(t+1)−f(t) = (2B/t)(3t²−t−3+6/(t+1)) − 2t + 1 on t=3..300; bracket ≥ 2t²,
  B ≥ 6, step ≥ 22t+1, min observed step 85 (at t=3).
- **N6** conclusion regression: 178,640 pts scanned, D ∉ [−4,17] everywhere;
  engine-level ties B(a,q−2) = Φ(3): 0 on q=4..40 × w=3..20; min positive
  D = 18 (at (4,3,0)); max negative D = −5; min D(0) = 18.
- **N7** unconditional BT == M by full profile enumeration, 92 races.
- **N8** L == B(a_min−1, q−2) (engine), 92 races; a_min = 0 never occurs.
- **N9** Corollary R21: D(q−3) closed form vs engine and ≤ −5, 2072 pts;
  engine B(q−3,q−2) ≥ Φ(3)+2; max D(q−3) = −5 (at q=4, w=3).
- **N10** a_min case map: w ≥ 4 (w=4..12, t up to T1(w)+3, 938 pts):
  a_min = q−3 iff t < T1(w), else q−4; no intruder at a ≤ q−5;
  L = B(a_min−1). w = 3 (q=4..299): a_min = q−3−j*(q).

## Scope and epistemic labels

- Lemma A, Lemma B, Theorem NT and consequences 1–4: **universal theorems**
  (q ≥ 4, w ≥ 3), hand proof above + machine cross-checks of every identity
  and inequality chain link against the engine.
- The finite scans (N2, N6) are regression checks of the proven statements,
  not the proof's basis.
- Not claimed: d = 1 / d = 0 classes, w = 2, q ≤ 3, the exact value of a_min
  in closed form (that is K8059/K8062 territory), 11×11 adjudication, game
  outcomes. CAPS verdicts are not consumed.

## Relation to parallel lanes

- K8062 (w-star ladder thresholds, w=3): the thresholds q*_j are exactly the
  a_min of the shifted ladders; Theorem NT's "no tie" removes the possibility
  that a threshold is ambiguous (B = Φ(3) exactly at the boundary), which
  strengthens the iff-statements of K8062 from "≥ q*" to a clean strict
  crossing with no boundary case.
- K8066 (w ≥ 4 ladder absence) and the concurrent x1-wedge kit (K8068,
  T1(w) thresholds for rung (3,1)): see the case map below.

## CORRECTION (2026-12-29, same day, before any dependent use)

The first published version of this README wrongly said: "at w ≥ 4 no rung
exceeds Φ(3), so by consequence 3, L = B(q−3, q−2) there; the below-Φ(3) tier
at w ≥ 4 is max{B(q−3,q−2), B(2,2)}, fully explicit." That is wrong twice:
K8066 only covers rungs (j+2,1) with j ≥ 2 (i.e. a ≤ q−5), and rung (3,1)
(a = q−4) exceeds Φ(3) for t ≥ T1(w) per the x1-wedge kit (K8068), while the
top rung (2,1) (a = q−3) exceeds ALWAYS (Corollary R21 below). Theorem NT,
Lemma A, Lemma B and consequences 1–4 are unaffected (they never used the
wrong remark). The corrected statement is the case map below.

## Corollary R21 (universal) and the a_min case map

**Corollary R21 (universal, one line)**: with a = q−3 (top rung (2,1)),

  D(q−3) = 5 − C(N−2,t−1) − (t−2)C(N−2,t−2) ≤ 5 − 6 − 4 = −5,

so S(q−3,1) ≥ 2Φ(3)+5 and **B(q−3, q−2) ≥ Φ(3)+2 > Φ(3) always**
(q ≥ 4, w ≥ 3). The ladder always has at least one rung above Φ(3):
a_min always exists, L is never −inf, and the "no rung above" branch of
consequence 3 never occurs. (This is the j = 0 side of the intruder
analysis; it is implicit in K8059's rank = q − a* baseline, here made
explicit with a one-line universal proof. Derivation of the closed form:
Pascal on both C(N−1,·) terms of 2Φ(3) − S_lad(q−3).)

**a_min case map (synthesis of K8066 + K8068-x1 + R21; every piece
re-verified by engine in gate N10)**:

- w = 3: a_min = q − 3 − j*(q), j*(q) = #{j ∈ 1..10: q ≥ q*_j} (K8062
  thresholds; regression-verified q = 4..299).
- w ≥ 4, t < T1(w): only rung (2,1) is above; a_min = q−3,
  L = B(q−4, q−2), below-Φ(3) tier = max{B(q−4,q−2), B(2,2)}.
- w ≥ 4, t ≥ T1(w): rungs (2,1) and (3,1) are above, nothing at a ≤ q−5
  (K8066); a_min = q−4, L = B(q−5, q−2), below-Φ(3) tier =
  max{B(q−5,q−2), B(2,2)}.
  T1(3) = 9, T1(4) = 17, T1(w) = 2w²−6w+10 for w ≥ 5 (x1-wedge, K8068;
  independently reproduced by engine here on w = 4..12 up to each T1(w)+3).

## Cross-check with K8070 (concurrent xedge kit, 31-second K-number race)

The concurrent xedge kit (published 31 s after this one, renumbered
K8069 → K8070) proves X ∉ {0,1} for K8058's X, i.e. no tie for rung (3,1),
by assembling K8068's jump structure (their value-range gap num₁ ∉ [−6,1],
num₁ = S(3,1) − 2Φ(3)), and closes the U4 case map. Relationship: their
no-tie statement for rung (3,1) is the j = 1 special case of our Theorem NT
consequence 1 (no tie for every rung), and NT's gap D ∉ [−4,17]
(num ∉ [−17,4]) is strictly stronger on both sides than their
num₁ ∉ [−6,1]. The proofs are independent (theirs: K8068 jump assembly;
ours: ladder-step induction); their U4 case-map closure is complementary
and not claimed here. Recorded as a cross-check, not a dependency.
