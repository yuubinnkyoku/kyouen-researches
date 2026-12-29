# caps-nexttier-20261229 — non-ladder d=2 champion theorem, sub-Phi(3) d=2 champion theorem, U_{m+3} conjecture, and the w=3 crossing family

Fast lane, 2026-12-29. Candidate K-item: K8061 (K8060 was taken by the renumbered caps-ladderonly-rank3 item after a parallel K-number collision on K8059).
Depends on: K8052 (Thm E domination), K8053 (crit2-ladder strict
monotonicity), K8058 (CF1, CF3, Z-threshold q=20 at w=3), K8060
(ladder-only lemma, S42 manifest identity, a_min, intruder thresholds
10/28/73/179/421; renumbered from K8059 after a parallel collision).

## 1. New manifest identity

**Identity (S22−S42).** For all q >= 5, w >= 3, t = q−1, N = t(w−1):

  S(2,2) − S(4,2) = 6C(N−4, t−1) + (2t+2)C(N−4, t−2) + t·C(N−4, t−3) + 2 >= 2.

*Derivation (hand).* Take the difference of K8058 CF1
(2Phi3 − S22 = 2C(N−2,t−1) + 6) and the K8060 identity
(2Phi3 − S42 = 8C(N−4,t−1) + (2t+6)C(N−4,t−2) + (t+2)C(N−4,t−3) + 8):

  S22 − S42 = 8C(N−4,t−1) + (2t+6)C(N−4,t−2) + (t+2)C(N−4,t−3) + 2
              − 2C(N−2,t−1).

Expand C(N−2,t−1) = C(N−4,t−1) + 2C(N−4,t−2) + C(N−4,t−3) (Pascal twice)
and collect: (8−2)C(N−4,t−1) + (2t+6−4)C(N−4,t−2) + (t+2−2)C(N−4,t−3) + 2.
QED. Every coefficient is positive, so the chain
B(4,2) < B(3,2) < B(2,2) is manifest (with K8058 CF3 for the first step).

## 2. Theorem A (non-ladder d=2 champion, universal)

For all q >= 4, w >= 3: every d=2 class that is neither the ladder family
(entries (a, q−2)) nor the champion (1,1) satisfies B <= B(2,2), and
B(2,2) is attained. Hence the non-ladder d=2 champion is (2,2).

*Proof.* K8052 Thm E coordinate domination bounds every non-ladder d=2
pattern by max{B(2,2), B(3,2), B(4,2)} (machine-checked on 21,242 patterns
in K8060's G5; the anchor set is the same here), and the manifest chain
of Section 1 gives max = B(2,2). QED.

## 3. Theorem B (sub-Phi(3) d=2 champion, universal)

Let a_min = min{a : crit2(a) > 0} (exists, K8060). Then every d=2 class
other than (1,1) and the ladder forms a >= a_min satisfies

  B <= max{ B(a_min−1, q−2), B(2,2) } =: M,

and M is attained (by B(2,2), which is non-ladder and below Phi(3) by
K8058 CF1). So M is exactly the maximum over d=2 classes strictly below
the Phi(3) block.

*Proof.* Non-ladder classes: B <= B(2,2) <= M (Theorem A). Ladder forms
with a < a_min: B(a,q−2) <= B(a_min−1, q−2) <= M by the K8053 strict
monotonicity (slope increments >= 2). The remaining classes ((1,1) and
ladder a >= a_min) are the Phi(3) block and above (K8060 rank theorem).
QED.

## 4. Conjecture C (U_{m+3}; labeled CONJECTURE, not a theorem)

The tier of all d>=2 classes immediately below Phi(3) equals M, i.e. no
d >= 3 non-champion class and no Phi(d), d >= 4, exceeds
max{B(a_min−1, q−2), B(2,2)}. Status: verified by full enumeration on 90
races (G4); the d=3 runner-up (1,1,2) and Phi(4) stay below M on the
w <= 30, q <= 14 candidate grid (G5). RISK FACTOR: the ratio
B(1,1,2)/B(2,2) increases with w (0.9175..0.9881 on the G5 grid,
max at (30,14)); whether it crosses 1 at extreme w is unresolved. A
proof needs the d=3 (and d>=4) runner-up domination structure, which is
open. NOT claimed as a theorem.

## 5. Observation D (w=3 crossing family; finite scan, machine-checked G6)

In block m = k (q in [intruder_k, intruder_{k+1}), intruders at
q = 10, 28, 73, 179, ...), a_min = q−2−m (K8060), so the ladder side of M
is B(m+2, 1). Define cross(j) := min{q in block j−2 : B(j,1) >= B(2,2)}.
Computed at w=3 (G6, fail-closed):

  cross(3) = 4 (tie at q=4: B(3,1) = B(2,2) = 13, the known q=4 tie),
  cross(4) = 20  <- exactly K8058's Z-threshold (B(4,1) > B(2,2) iff q >= 20),
  cross(5) = 57,   cross(6) = 147.

The winner of M alternates in q-windows: B(2,2) wins exactly on
[intruder_k, cross(k+2)) = [10,20), [28,57), [73,147), and the ladder side
wins on [cross(k+2), intruder_{k+1}) = [20,28), [57,73), [147,179).
Switch sequence (w=3, q=4..178): [5, 10, 20, 28, 57, 73, 147]
(5 = tie resolution at q=4). Each crossing lands strictly before the
next intruder in all scanned blocks. This is the K8052 fractal
alternation structure surfacing one tier lower: the intruder sequence
(Phi(3)-crossings of the ladder) and the crossing family
(B(2,2)-crossings of the ladder) interleave. At w >= 4 the ladder side
wins throughout the scan (q=4 tie only), i.e. no B(2,2)-window appears
for q <= 12, w <= 20; whether windows appear at larger q, w >= 4 is open.

## 6. Verification gates (all fail-closed, all PASS)

- G1 identities (456 pts, q=5..16 x w=3..40): S22−S42 manifest form ==
  engine; CF3 regression; engine cross-checks of S22/S32/S42; strict
  chain S42 < S32 < S22.
- G2 Theorem A by full enumeration (90 races: w=3..8 x q=4..12,
  w=3 x q=13..40, large-w (10,5),(15,5),(20,5),(10,6),(12,6),(8,7),(10,7),
  (8,8)): max over non-ladder d=2 == B(2,2).
- G3 Theorem B by full enumeration (same 90 races): every d=2 class
  except (1,1) and ladder a >= a_min has B <= max{lad(a_min−1), B22}.
- G4 Conjecture C support (labeled): tier immediately below Phi(3) over
  all d>=2 == M on the same 90 races; winner table recorded in the JSON.
- G5 candidate scan (30 pts, w in {7,10,15,20,30} x q in
  {5,6,8,10,12,14}): B(1,1,2) < M and Phi(4) < M; ratio
  B(1,1,2)/B(2,2) in [0.9175, 0.9881] (risk factor for Conjecture C).
- G6 crossing family (w=3, q=4..178): winner switch sequence exactly
  [5, 10, 20, 28, 57, 73, 147].

Output: `output/nexttier_verification.json`.
Run: `python3 scripts/verify_nexttier.py` (exit 0 iff all gates pass).

## 7. Scope and non-claims

- Theorems A and B are universal over q >= 4, w >= 3 (d=2 classes).
- Conjecture C is a labeled conjecture: finite verification only; the
  d >= 3 runner-up domination is open; the B(1,1,2)/B(2,2) ratio trend is
  a recorded risk, not a proof.
- Observation D is a finite machine-checked scan (w=3, q <= 178; w <= 30,
  q <= 14 for candidates); no universality claim for the window structure
  beyond the scanned range; cross(j) for j >= 7 uncomputed.
- No claims about d=1/d=0 classes, 11x11 boards, or game outcomes; CAPS
  verdicts are not consumed.
