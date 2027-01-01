# caps-m4row-tfactor-20270101 (K8406)

T-FACTOR / T-CLOSED-FORM: the complete product decomposition of NumL_a(a,t,v)
for every t, and its threshold corollaries. Fast lane, 2027-01-01 (0730z session).

## Theorem T-FACTOR (universal, hand proof)

For all integers a >= 2 and 1 <= t <= a-1, NumL_a(a,t,v) factors in Q[v] as

    NumL_a(a,t,v) = W_{a,t}(v) * Q_{a,t}(v),
    W_{a,t}(v) = prod_{m=0}^{a-1-t} (t v - m),      deg_v Q_{a,t} = t - 1,

    Q_{a,t}(v) = (4 A_t + 2(t-1)t B_t) L_t + t(a - t - 2v) C_t - 2 D_{a,t} - (t-1)t E_{a,t}

    A_t = prod_{i=max(0,4-t)}^{3} (tv - i),   B_t = prod_{i=max(0,4-t)}^{2} (tv - i),
    L_t = prod_{s=1}^{t-4} (tv + s)  (empty product = 1),
    C_t = prod_{s=1}^{t-1} (tv + s),
    D_{a,t} = prod_{s=0}^{t-1} (t(v+1) - a - s),   E_{a,t} = prod_{s=0}^{t-2} (t(v+1) - a - s).

Hand proof: write each of the six terms t1..t6 of NumL_a with the substitution
t(v+1) - j = tv - (j - t). Each term then contains every factor (tv - m),
m in [0, a-1-t], at least once (t1: [0,3] cup [4-t, a-1-t]; t2: [0,2] cup
[4-t, a-1-t]; t3,t4: [1-t, a-1-t]; t5: [0, a-1]; t6: [0, a-2]; each covers
[0, a-1-t] for t >= 1). Dividing term by term leaves only t-bounded products:
the six quotients are 4 A_t L_t, 2(t-1)t B_t L_t, -2tv C_t, (a-t)t C_t,
-2 D_{a,t}, -(t-1)t E_{a,t}; their sum is Q_{a,t}. The leading (degree t)
parts of the t3/t4 and t5 groups cancel against the t1/t2 group, leaving
deg_v Q = t - 1.

## Corollaries (universal, hand)

- BOARD-ZEROS: for integer v with 0 <= v <= floor((a-1-t)/t), tv is an integer
  in [0, a-1-t], so W = 0 and NumL_a(a,t,v) = 0. The t-th "board identity"
  holds exactly on this v-range.
- DK-ZEROS: diff(k,0,a,v) = sum_{j=0}^{k} (-1)^{k-j} C(k,j) NumL_a(a,j,v) = 0
  for 0 <= v <= floor((a-1-k)/k), since (a-1-j)/j >= (a-1-k)/k for j <= k and
  NumL_a(a,0,v) = 0 identically.
- T1-CLOSED (recovers K8404): Q_{a,1} = 3(a-5) exactly.
- T2-CLOSED: Q_{a,2}(v) = 12(a-5)v - 2a^2 + 10a + 4; unique root
  v0 = (a^2-5a-2)/(6(a-5)) = a/6 - 1/(3(a-5)) < (a-1)/2 for a >= 6.
  Hence T2-THRESHOLD: for a >= 6, NumL_a(a,2,v) = 0 iff 0 <= v <= floor((a-3)/2),
  and NumL_a(a,2,v) > 0 for v >= floor((a-3)/2) + 1.
- T3-CLOSED: Q_{a,3}(v) = 81(a-5)v^2 - 9(2a^2-15a+25)v + 2(a^3-9a^2+29a-33).
  disc Q_{a,3} = -81 g(a), g(a) = 4a^4-52a^3+267a^2-674a+695; g > 0 on [6,12]
  (values 215, 828, 2151, 4592, 8655, 14940, 24143) and for a >= 13 by
  4a^3(a-13) >= 0 with 267a^2-674a+695 > 0 (its discriminant is negative).
  Lead 81(a-5) > 0, so Q_{a,3} is positive definite for a >= 6.
  Hence T3-THRESHOLD: NumL_a(a,3,v) = 0 iff 0 <= v <= floor((a-4)/3),
  and > 0 beyond, for a >= 6.

## Conjecture TT-POSITIVITY (NOT a theorem)

For all t >= 1, a >= 6: NumL_a(a,t,v) > 0 for integer v >= floor((a-1-t)/t)+1.
Proved for t in {1,2,3}; census-verified for t in [1,10], a in [6,40], v in [0,60]
(18306 positive values, 0 violations, gate G3).

## Verifier

`scripts/verify_tfactor.py` (stdlib only, exact Fraction arithmetic,
deterministic, fail-closed). Gates:

- G1-QDIV: per-(a,t) complete proof by exact polynomial division of NumL by W
  (zero remainder, quotient identical to the Q formula), t in [1,8] x a in [6,40]
  (274 cases).
- G2-ENGINE: independent integer engine tie NumL == W*Q at integer points,
  t in [1,6] x a in [6,40] x v in [0,50] (10659 cases).
- G3-ZEROS: BOARD-ZEROS + TT-POSITIVITY census on the engine,
  t in [1,10] x a in [6,40] x v in [0,60].
- G4-T123: the three closed forms as bivariate polynomial identities
  (differences deg_a <= 4, deg_v <= 4; the 11x11 integer grid is a complete
  identity proof) + T2-ROOT exact rational root position, a in [6,40].
- G5-T3DISC: disc identity (deg 4 in a, complete via 6 points) + pinned
  quartic values on [6,12].
- G6-DKZ: DK-ZEROS on the engine, k in [1,6] x a in [6,30] (996 zero values).
- Tamper T1..T6: each gate's data is corrupted in place; every gate must fail.

Run: `python3 scripts/verify_tfactor.py` (exit 0 = all gates PASS + all tampers
detected; writes `output/tfactor_verification.json`).

## Relations

- Extends K8404 (T1-CLOSED-FORM is the t=1 special case; T1-THRESHOLD is the
  t=1 threshold corollary).
- Related: K8400/K8401 (NumL_a engine and t=0 band), K8403/K8405 (v>=4 low
  diagonal slices; T-FACTOR explains all structural zeros seen in their
  censuses via BOARD-ZEROS/DK-ZEROS).
- OPEN: TT-POSITIVITY for t >= 4 (Q_{a,t} sign analysis); Q_{a,t} closed forms
  for t >= 4; LOW-DIAG-NONNEG-V4 for j >= 6.
