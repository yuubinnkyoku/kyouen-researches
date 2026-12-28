# Theorem B9 — band-9 (z = R−9) closed form via B8 types + B7 types

Derived 2026-12-28 (fast lane). Kit: `research/experiments/band9-ladder-20261228/`.
This is the fourth rung of the band ladder (B6 → B7 → B8 → B9), each proved
conditional on the previous two, mirroring the engine's child structure.

## 0. Engine child structure (pinned engine.py, sha256 952fcdae…)

For a cell (R, X, z) the raw recursion enumerates, for each distinct part x of X:
- x ≥ 2: decrement child `(R−1, X[x→x−1], z)`      (value: band (R−1−z) = k−1)
- x = 1: removal child `(R−1, X∖1, z+1)`           (value: band k−2)
- z ≥ 1: radius child `1 ⊕ H(R−1, X, z−1)`         (value: band k, SAME X)

For band 9 (z = R−9), at radius R:
- A children (decrement): band 8 @ R−1, value g(t8(Y), q), q = (R−1) mod 2
- B child (remove a 1):   band 7 @ R−1, value g(t7(X∖1), q)
- C child (z ≥ 1 only):   1 ⊕ v9(R−1, X) — same X, XOR-1
where g(t, q) = t if t ∈ {0,1} else 2q (Theorems B8/B7 typed value maps).

Domain note: the census domain is R ≤ s, so at any band-9 cell every A/B child
has s′ = s−1 ≥ R−1 = R′, i.e. stays inside the verified B8/B7 domain.

## 1. Typed recurrence (THEOREM, conditional on B8 + B7 only)

With class(X) = (T8, b7t), T8 = {t8(Y) : Y decrement children},
b7t = t7(X∖1) if r1 ≥ 1 else −1, and

  S(q) = {t : t ∈ T8 ∩ {0,1}} ∪ {2q if 2 ∈ T8} ∪ {b7t if b7t ∈ {0,1}} ∪ {2q if b7t = 2},

the band-9 value in the typed region R ≥ 9 is the unique solution of

  v9(9, X)  = mex(S(0))                    (base: z = 0, no C child)
  v9(R, X)  = mex(S((R−1) mod 2) ∪ {1 ⊕ v9(R−1, X)})    for R ≥ 10.

Proof: induction on R. At R = 9 (z = 0) the engine has no C child and A/B
children are B8/B7 typed cells at R′ = 8 ≥ 8 / ≥ 7. For R ≥ 10 the C child is
1 ⊕ v9(R−1, X) with the SAME X, so the option set is S((R−1)%2) ∪ {1 ⊕ v9(R−1,X)},
a function of (class, R) alone. No separation lemma is needed for this step.
Verified: V1 (value = function of (class, R), 11,508 cells s ≤ 18, 0 conflicts)
and V2 (recurrence simulation vs engine, 0 mismatches), see verify_b9.py.

## 2. Per-class solution of the recurrence (classes_b9.py, all 40 classes)

Every class (T8 ⊆ {0,1,2}, b7t ∈ {−1,0,1,2}) reaches its cycle from R = 9 with
EMPTY transient. 25 classes agree with the 3-clause law below; 15 disagree,
with solutions including the constant 2 and the 2-cycle [2, 4] — i.e. VALUE 4
would occur in band 9 if those classes were realizable. The realizable-class
census (complete π9 enumeration, §3) shows 15 realizable class rows, of which
14 agree with the 3-clause law and exactly one disagrees (§4).

## 3. Separation lemmas W1–W3 (complete π9 enumeration, check_w123.py)

π9(X) = (min(r1,6), min(c2,7), min(c3,5), min(c4,5), min(c5,4), min(c6,3),
min(c7,2), ε8), ε8 = [exists part ≥ 8]. Space 7·8·6·6·5·4·3·2 = 241,920,
nonempty 241,919; representative (1^a 2^b 3^c 4^d 5^e 6^f 7^g [8]).
Each π9 cap = the corresponding π8 cap + 1, absorbing exactly one decrement.

- W1: 0 ∈ T8 ⟹ 1 ∉ T8 (no t8 0/1 mixing among A children) — 0 violations.
- W2: 0 ∈ T8 ⟹ b7t ≠ 1 — 0 violations.
- W3: 1 ∈ T8 ⟹ b7t ≠ 0 — 0 violations; the residual case b7t = 2 occurs at
  exactly two representatives: X = (5,3,1) (class {1,2}×2, harmless, §4) and
  X = (3,1,1) (class {1}×2, the unique member of its class, s = 5).

Sufficiency of π9 for (T8, b7t) — cap-stretch: 3,400 random X with parts up
to 12 and counts beyond the caps, klass(X) = klass(rep(π9(X))) in all cases
(0 mismatches). Same epistemic status as B8's cap-stretch validation.

## 4. The 3-clause typed law (R ≥ 9)

  c0: 1 ∈ T8 and 2 ∉ T8        → 0
  c1: 1 ∉ T8 and b7t ≠ 1       → 1
  c2: else                     → 2·(R mod 2)

Of the 15 mismatched classes of §2, W1 kills 8 (0/1 mixing), W2 kills 2,
W3-with-b=0 kills 3, and 2 are trivially unrealizable in the domain s ≥ 1
(T8 = ∅ with b7t = −1 needs X = (); T8 = ∅ with b7t = 1 needs all-ones X with
t7(all-ones∖1) = 1, but t7 of all-ones is always 0). The last mismatched class
({1}×2) is realized solely by X = (3,1,1), s = 5 < 9 ≤ s, hence OUTSIDE the
typed domain. Therefore the 3-clause law holds for every band-9 typed cell.

## 5. Edges (R ≤ 8; z < 1, so never a C child)

- R = 1..4 → 1, 0, 1, 0 (X-independent, same as all previous bands).
- R = 5 → 1 (A = B8@4 = 0, B = B7@4 = 0).
- R = 6 → 1 if X all-ones else 0. (A = B8@5 = 1; B = B7@5 = 0 iff X∖1
  all-ones, which for X with a part ≥ 2 never happens; all-ones X has no A
  child and B = 0, so mex{0} = 1. Census: exactly the 13 all-ones X, s = 6..18.)
- R = 7 → mex({law_b8(6, Y) : Y dec} ∪ {law_b7(6, X∖1)}).
- R = 8 → mex({law_b8(7, Y) : Y dec} ∪ {law_b7(7, X∖1)})  [B7@7 = typed base].

## 6. Verification (all in this kit)

- Census s ≤ 20: 46,014 cells, bad = 0 (law_b9.py, output/census_s20.txt).
- V0: b8type reconstruction vs published law_b8 (R ≥ 8): bad = 0.
- V1: value = function of (class, R): 11,508 cells s ≤ 18, 0 conflicts.
- V2: recurrence simulation vs engine: 0 mismatches.
- W-enum: 241,919 profiles, W1/W2/W3 violations as stated (output/w123_enum.txt).
- Cap-stretch: 3,400 samples, 0 mismatches (output/stretch.txt).
- TAMPER: 8/8 mutations of the law detected by the census at s ≤ 14; the
  naive c0 variant ("b7t ≠ 2" instead of "2 ∉ T8") fails with exactly the
  204 cells predicted by the class analysis (output/tamper.txt).

## 7. Structural notes and next steps

- The ladder's abstraction stabilized: B9's law has the same 3-clause shape
  as B8, with the "type of type" T8 replacing T7 and a STRENGTHENED W3
  (b7t = 2 also excluded, up to the single small-X anomaly (3,1,1) outside
  the domain). Separation-lemma count stays 3 (F1–F5 → S1–S4 → U1–U3 → W1–W3).
- Value 3 never occurs in band 9; the mismatched classes would produce 2,
  3 or 4 (first appearance of 4 in the ladder's potential), but W1–W3 plus
  the (3,1,1) anomaly exclude all of them in the typed domain.
- π9 space is 241,919 (the earlier "161,280" estimate in the band-8 log was
  a miscount; 7·8·6·6·5·4·3·2 − 1 = 241,919).
- Anomaly record: the first explore_b9 run in this session produced a
  feature table inconsistent with a rerun (same code, same inputs); the
  induced naive law (c0 with b7t ≠ 2) was refuted by the recurrence analysis
  and the tamper test. Lesson: in long sessions, re-run exploratory outputs
  and always cross-check law derivations against the engine (V0/V2 style).
- Next: band-10 reconnaissance (expect the same recurrence shape with T9 =
  b9types and b8t; watch for the W3-analogue exceptions and the value-4
  boundary), SIG-cap sharpness, and a general theory of the W-lemmas
  (why 0/1 mixing dies at every level).

## 8. Epistemic status

- Typed recurrence (§1): theorem, conditional on Theorems B8 and B7 (both
  published with complete verification), plus the pinned engine semantics.
- W1–W3 (§3): proved by complete enumeration over π9 representatives, given
  π9 sufficiency; sufficiency is validated by cap-stretch sampling (3,400
  cases, 0 mismatches) and cap arithmetic, NOT by a general proof — same
  status as B8's cap-stretch. The (3,1,1) exception is exact: its class has
  a single member (unique π9 profile).
- 3-clause law + edges (§4, §5): theorem given the above; census-verified
  s ≤ 20 (46,014 cells, 0 bad), tamper-verified 8/8.
- 11×11: UNKNOWN; verdicts not consumed; all rows adoption-pending scratch;
  WIN/LOSS adjudication remains the chain owner's prerogative.
