# caps-ladderonly-rank3-20261229 — d=2 ladder-only lemma (manifest identity) and the universal d=3-champion rank theorem

Fast lane, 2026-12-29. Candidate K-item: K8060 (renumbered from K8059 after a K-number collision
with the parallel caps-crit2-ranks kit, which pushed K8059 36 seconds
earlier; see the log).
Depends on: K8052 (per-d champions, Thm E domination, runner-up A), K8053
(crit2-ladder slope proposition), K8058 (Phi-decreasing identity, CF1, CF3),
and the parallel crit2 note `research/log/2026-12-29-1830z-fast-lane-caps-crit2.md`
(crit2 closed form, machine-verified; intruder threshold observations).

## 0. Setup (notation of K8052/K8053/K8058)

Race parameters (w, q), t = q−1, N = t(w−1). A class is a deficiency profile
p = (p_1, ..., p_w), entries in [0, t], sorted. D(p) = {i : p_i <= t−1},
d = |D(p)|. Engine: raw_S(p) = sum_{r in D} [2C(k−r, t) + r·C(k−r, t−1)] + sum(D)
(with the K8052 convention; h = #{r = t} terms cancel per K8052), k = sum(p).
B(p) = raw_S(p) / d.

d=2 classes are patterns (i, j) (deficiency notation: entries t−i, t−j,
i <= j). The **d=2 ladder** is the family with j = 1, i.e. entries
(a, q−2) with a in [0, q−3] (entry notation); crit2(a) := B(a, q−2) − Phi(3).
Phi(d) = B of the d-champion profile (t−1 repeated d times, t elsewhere):
Phi(d) = 2C(N−d+1, t) + (t−1)C(N−d+1, t−1) − 2(w−d) + (t−1).
A := B(2,1) = ladder a = q−3 is the unique d>=2 runner-up (K8052 Thm E).

## 1. New manifest identity (the core of this kit)

**Identity (S42).** For all q >= 5, w >= 3, with t = q−1, N = t(w−1):

  S(4,2) − 2·Phi(3) = −8·C(N−4, t−1) − (2t+6)·C(N−4, t−2) − (t+2)·C(N−4, t−3) − 8.

Every coefficient and every constant on the right is negative, so

  S(4,2) − 2·Phi(3) <= −8      (manifest negativity; G2).

*Derivation (hand).* From the K8052 closed forms
S(4,2) = F(2, t−4) + F(4, t−2) − 4(w−2) with F(c, r) = 2C(N−c, t) + r·C(N−c, t−1) + r,
and 2·Phi(3) = 4C(N−2, t) + 2(t−1)C(N−2, t−1) − 4(w−3) + 2(t−1):

  S42 − 2Phi3 = −2C(N−2, t) − (t+2)C(N−2, t−1) + 2C(N−4, t) + (t−2)C(N−4, t−1) − 8.

Expand C(N−2, ·) on the N−4 basis (Pascal twice):
C(N−2, t) = C(N−4, t) + 2C(N−4, t−1) + C(N−4, t−2);
C(N−2, t−1) = C(N−4, t−1) + 2C(N−4, t−2) + C(N−4, t−3).
Substituting and collecting: the C(N−4, t) terms cancel (−2+2), the
C(N−4, t−1) coefficient is −4 − (t+2) + (t−2) = −8, the C(N−4, t−2)
coefficient is −2 − 2(t+2) = −(2t+6), and the t−3 term is −(t+2). QED.

*Engineering note (obstacle record).* A first hand pass dropped the
−2C(N−2, t) term and produced a wrong form that changes sign at large w,
briefly suggesting the ladder-only lemma was false. The numerical
full-agreement gate (G1a vs engine, 494 grid points) caught it. Third
confirmation of the lane rule: closed forms are trusted only through
exact numerical agreement gates (after the K8053 critA constant bug and
the K8058 Z sign inversion / d=3 increment coefficient omission).

## 2. Ladder-only lemma (universal)

**Lemma (d=2 ladder-only).** For all q >= 4, w >= 3: every d=2 class that
is not a ladder form and not (1,1) has B < Phi(3).

*Proof.* Non-ladder d=2 patterns are deficiencies (i, j) with 2 <= j <= i
(both entries <= t−2; zero entries allowed, j = t). By the K8052 Thm E
coordinate domination, B(i, j) <= max{B(2,2), B(3,2), B(4,2)}
(machine-checked on 21,242 patterns, q = 4..16 x w = 3..40, gate G5).
Then:
- B(2,2) < Phi(3): K8058 CF1, 2·Phi3 − S(2,2) = 2C(N−2, t−1) + 6 >= 8,
  so B(2,2) <= Phi(3) − 4;
- B(3,2) < B(2,2) <= Phi(3) − 4: K8058 CF3,
  S(2,2) − S(3,2) = 3C(N−3, t−1) + (t−1)C(N−3, t−2) + 1 >= 4;
- B(4,2) < Phi(3): the new identity above, S(4,2) <= 2·Phi(3) − 8,
  so B(4,2) <= Phi(3) − 4.
QED. (Note the coincidence: both anchors (2,2) and (4,2) sit at least 4
below Phi(3) after halving, via manifestly positive right-hand sides.)

## 3. Universal d=3-champion rank theorem

**Theorem.** For all q >= 4, w >= 3, within d >= 2 classes:

  rank(d=3 champion) = 2 + m(w, q),
  m(w, q) = #{a in [0, q−3] : crit2(a) > 0} = q − 2 − a_min,
  a_min = min{a : crit2(a) > 0}   (exists; crit2(q−3) > 0).

*Proof.* rank = 1 + #{d >= 2 classes with B > Phi(3)}. Classify:
- d = 2: the classes above Phi(3) are exactly (1,1) (which is Phi(2) >
  Phi(3) by the K8058 decreasing identity Phi(d) − Phi(d+1) =
  2C(N−d, t−1) + (t−1)C(N−d, t−2) − 2 >= 4) together with the ladder
  forms with crit2(a) > 0 (ladder-only lemma excludes all others;
  ladder forms with crit2(a) <= 0 are <= Phi(3); (1,1) is not a ladder
  form). Count: 1 + m.
- d = 3: none above (the d=3 champion attains the d=3 maximum Phi(3)
  uniquely, K8052 per-d champion theorem; ties do not raise rank).
- d >= 4: none above (max = Phi(d) <= Phi(4) < Phi(3), K8058 decreasing
  identity).
So rank = 1 + 1 + m = 2 + m. For the closed count: the K8053 crit2-ladder
slope identity S(a+1, q−2) − S(a, q−2) = 2C(N+a−t, t−1) + (q−2)C(N+a−t, t−2)
+ C(N−1, t−1) + 1 >= C(N−1, t−1) + 1 >= 2 shows B(a, q−2) is strictly
increasing in a (increments >= 2 in S, so floor(S/2) increases), hence
{a : crit2(a) > 0} is the contiguous range [a_min, q−3] and m = q−2−a_min.
crit2(q−3) = B(A) − Phi(3) > 0 by K8052 Thm E (A is the unique runner-up),
so a_min exists and m >= 1, rank >= 3. QED.

**Corollary (intruder thresholds, theorem-grade).** The step-up thresholds
of m(w=3, .) observed in the parallel crit2 note are now consequences of
a universal theorem: m(w=3, q) steps up at q = 10, 28, 73, 179, 421
(verified for q <= 600, gate G4; each step is computed from the
machine-verified crit2 closed form, re-verified here as identity G1c on
494 grid points against the engine).

## 4. Closure of the parallel crit2 note's program

The note listed three prerequisites for upgrading its machine-verified
rank formula to a universal theorem:

| # | Prerequisite | Status |
|---|---|---|
| 1 | crit2 closed form + strict monotonicity in a | closed form: note (machine-verified), re-verified G1c; monotonicity: K8053 slope proposition (theorem), re-verified G1e |
| 2 | Phi(d) strictly decreasing | K8058 identity (theorem), re-verified G1b |
| 3 | d=2 ladder-only lemma | proved here (Section 2), G2/G5 |

With (1)-(3) in place, the note's formula rank = 2 + #{crit2 > 0} and its
42-race enumeration (rank distribution 3/4/5) are now a universal theorem.
Cross-checks: this kit's G3 reproduces the rank distribution {3: 54, 4: 18,
5: 13} over 85 races including large-w races beyond the note's scan
((20,5), (25,5), (30,5), (15,6), (20,6), (12,7), (15,7), (10,8), (12,8),
(10,9), (10,10), (12,11), (12,12)); the note's q = 28 intruder observation
matches K8058's W-threshold q*_4(3) = 28 (recorded there as a mutual
cross-check).

## 5. Verification gates (all fail-closed, all PASS)

- G1 identities (494 grid points, q = 4..16 x w = 3..40, all a):
  (a) S42 manifest form == engine; (b) Phi-decreasing identity == closed
  form, >= 4; (c) parallel note's crit2 closed form == engine;
  (d) CF1/CF3 (K8058 regression); (e) K8053 slope identity == engine,
  strict monotonicity of crit2.
- G2 manifest negativity: S42 − 2Phi3 <= −8 on q = 5..40 x w = 3..60
  (2,088 points).
- G3 rank theorem by full enumeration: 85 races (w = 3..8 x q = 4..10,
  w = 3 x q = 11..40, plus 13 large-w races); rank(d3champ within d >= 2)
  == 2 + m == 2 + m_crit2 == 2 + (q−2−a_min) everywhere; distribution
  {3: 54, 4: 18, 5: 13}.
- G4 intruder sequence: m(w=3, q) step-ups at exactly [10, 28, 73, 179,
  421] for q <= 600; m >= 1 on q = 4..200 x w = 3..20.
- G5 domination anchors: all 21,242 non-ladder d=2 patterns (deficiencies
  2 <= j <= i, including zero entries) satisfy B <= max{B(2,2), B(3,2),
  B(4,2)} on q = 4..16 x w = 3..40.

Output: `output/ladderonly_rank3_verification.json`.
Run: `python3 scripts/verify_ladderonly_rank3.py` (exit 0 iff all gates
pass; fail-closed).

## 6. Scope and non-claims

- The theorem is universal over q >= 4, w >= 3 within d >= 2 classes;
  it makes no claim about d = 1 or d = 0 classes, about 11x11 boards, or
  about game outcomes; CAPS verdicts are not consumed.
- The crit2 closed form is used as a machine-verified identity (the
  parallel note's verification plus G1c here); a fully hand-written
  derivation of that specific form is left open (it is a fixed
  Pascal-expansion exercise; the rank theorem itself does not depend on
  the form, only on crit2's definition and monotonicity).
- a_min has no simpler closed form known; m is computable in O(q) from
  the closed form or the engine.
