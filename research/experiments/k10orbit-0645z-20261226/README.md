# k10orbit-0645z-20261226 — K63-K10ORBIT (K3414): K = 10 family, both gamma types (M = 5^10 q)

fastlane 0645z, 2026-12-26. Verifier: `scripts/k10orbit.py` (deterministic,
stdlib only). Completes the K = 10 I10R1 picture for both gamma types;
companion of K3410 (K = 8) and the orbit-level grand theorem K3413
(K63-ORBITALL), whose G3 alternation rule predicts: K = 10 ≡ 2 (mod 4) →
type M has the endpoints, type R is a pure lift.

## Setting

M = 9765625q = 5^10 q, q ≡ 1 (mod 12) prime, q ≥ 13, π_q = a+bi canonical
(a ≥ b ≥ 1). Type R reps {(1,0),(0,1),(5,0),(0,5)}, type M reps
{(3,2),(2,3),(3,4),(4,3)} (K3347). Orbits O_j = unit · π5^j π5c^(10−j) · π_q^ε.
π5^10 = −237−3116i, π5c^10 = −237+3116i.

## Theorem (R1–R3, M1–M4), universal over all q

**(R1) Type R K=10.** Every class C_kx has exactly k = 5 points, one per
passing orbit O_1, O_3, O_5, O_7, O_9 (both kx always nonempty; constructive
proof of GAMMATYPE B4's I10R1 type R k=5; endpoint orbits {0,10} FAIL —
pure lift). {1,3,5,7,9} = 5×K=8 {0,2,4,6,8} pointwise (K3406 L0, kx
swapped, eps preserved).

**(R2) eps 5-tuples** (kx = 1; kx = 5 flips; conjugation lemma f0 = −f1):

| rep | (O_1,O_3,O_5,O_7,O_9) | free | threshold (eps=1 iff) |
|---|---|---|---|
| (1,0) | (e1,0,0,1,1) | O_1 | 527b > 336a |
| (5,0) | (e1,1,1,0,0) | O_1 | 336a > 527b |
| (0,1) | (0,e3,1,1,0) | O_3 | 7a > 24b |
| (0,5) | (1,e3,0,0,1) | O_3 | 24b > 7a |

One free orbit per rep; thresholds UNCHANGED from K=8 (336/527 m=8 at O_1,
7/24 m=4 at O_3; forms are 5× the K=8 forms with kx swapped). G tables =
25×K=8 type R (LEMMA G); Gt ∈ {25, 15625} (25 = 25×K=8's Gt=1 branches).
Sweep cross-validation: the K=10 type R Gt=25 count (6,225 q < 1e6) EXACTLY
matches K3410's K=8 type R Gt=1 count (6,225 q).

**(R3) re-gap divisibility** (mirror (1,j) ↔ (10−j,9); all = 5×K=8 type R):
90 | gap(1,3), gap(7,9); 1440 | gap(1,5), gap(5,9); 3510 | gap(1,7),
gap(3,9); 2250 | gap(3,5), gap(5,7); 20160 | gap(1,9); 36000 | gap(3,7).

**(M1) Type M K=10.** Every class has exactly k = 6 points, one per passing
orbit O_0, O_2, O_4, O_6, O_8, O_10 (constructive proof of B4's I10R1 type M
k=6; K3413 G3 endpoint advantage for type M at K ≡ 2 mod 4). Lifted
{2,4,6,8} = 5×K=8 {1,3,5,7} pointwise (kx swapped, eps preserved); NEW
endpoint orbits O_0 (π5c^10 = −237+3116i) and O_10 (π5^10 = −237−3116i)
pass with forced units per rep.

**(M2) eps 6-tuples** (kx = 1; kx = 5 flips), orbits (O_0,…,O_10):

| rep | (O_0,O_2,O_4,O_6,O_8,O_10) | free | thresholds |
|---|---|---|---|
| (3,2) | (0,0,1,1,e8,0) | O_8 | e8 ⟺ 117b > 44a |
| (3,4) | (1,1,0,0,e8,1) | O_8 | e8 ⟺ 44a > 117b |
| (2,3) | (1,0,0,e6,1,e10) | O_6, O_10 | e6 ⟺ 3a > 4b; **e10 ⟺ 3116b > 237a** |
| (4,3) | (0,1,1,e6,0,e10) | O_6, O_10 | e6 ⟺ 4b > 3a; **e10 ⟺ 237a > 3116b** |

NEW THRESHOLD **3116/237** (m = 10, π5^10 coefficient ratio) at the new
endpoint O_10 for reps (2,3)/(4,3) — extends ETHRESH E7 with m = 10. For
(3,2)/(3,4) the endpoints are FIXED by sign classification (forms
(−237,−3116)/(237,3116) always neg/pos). **BRANCH EXCLUSION (new
phenomenon):** (2,3)/(4,3) have TWO free orbits (O_6 lifted + O_10 new),
nominally four eps branches — but the thresholds are ORDERED
(4/3 < 3116/237), so for (2,3) e6 = 0 (a/b ≤ 4/3) forces e10 = 1 (a/b <
3116/237): the branch (e6,e10) = (0,0) is IMPOSSIBLE; dually (1,1) is
impossible for (4,3). THREE realizable branches per rep (18 grounding keys,
not 20). Border 237a = 3116b → q = 5^10 t² (never prime).

**(M3) G tables by LEMMA G.** NEW VALUES at K = 10: **5^10 = 9765625**
(G(O_0,O_10) for eps(O_0)=1, eps(O_10)=0 — the largest G in the family so
far); G(O_0,O_10) = q (both eps equal); and **Gt = 1 for type M returns**
(first since K=6, K3407): (3,2)/(3,4) ALWAYS; (2,3) iff e10 = 1; (4,3) iff
e10 = 0; Gt = 25 in the complementary branches. Sweep: m_gt1 = 9,336 q
(q < 1e6), 8,395 q (OOS).

**(M4) re-gap divisibility** (mirror (0,j) ↔ (10−j,10)):
18 | gap(0,2), gap(8,10); 288 | gap(0,4), gap(6,10); 702 | gap(0,6),
gap(4,10); 4032 | gap(0,8), gap(2,10); 450 | gap(2,4), gap(6,8);
7200 | gap(2,6), gap(4,8); 11250 | gap(4,6) (= 5×2250, lifted);
17550 | gap(2,8) (= 5×3510, lifted); **1422 | gap(0,10)** (NEW, both new
endpoints; 1422 = 6·237). The new-endpoint pairs (0,2)/(0,4)/(0,6)/(0,8)
carry the SAME constants as K=8 type R (18/288/702/4032), not 5×.

## Proof status

Universal: forced-unit and pass-fail are finite mod-6 computations; eps
forms are symbolic linear forms with the conjugation lemma (f0 = −f1);
free/fixed classification is sign analysis under the canonical ordering
a ≥ b ≥ 1; branch exclusion is the threshold ordering 4/3 < 3116/237;
G tables are LEMMA G (UFD, K3410); gap divisibility is symbolic via the
6-lattice, per (type, rep, branch, pair); lifts are K3406 L0. Sweeps are
CONFIRMATION, not the proof.

## Verification (outputs/)

- `k10orbit-subcase.json`: 10 checks ALL PASS — forced units/pass-fail,
  conjugation lemma, eps forms + free orbits + exact m=10 forms, m=10
  sign structure, BRANCH EXCLUSION, borders, L0 lift, symbolic gap
  divisibility per branch, Gt structure per branch + G(O_0,O_10) new
  value, grounding 18/18 keys.
- `k10orbit-sweep-1000000.json`: all q < 1e6: 19,564 q / 39,128 classes,
  0 violations (r_gt25 = 6,225 = K3410's K=8 type R Gt=1 count exactly;
  m_gt1 = 9,336).
- `k10orbit-sweep-oos-2000000.json`: OOS [1e6, 2e6): 17,616 q / 35,232
  classes, 0 violations (r_gt25 = 5,656; m_gt1 = 8,395).

## Scope and next tasks

- Orbit-level structure at K = 10 is now COMPLETE for both types (with
  K3413); remaining per-K detail at K = 12 can follow the same pattern
  (type R endpoints, π5^12 = ...? threshold m=12).
- Gt=1 appearance conditions in general (min s = min(K−s) = 0 mixing):
  K=10 type M realizes it via the endpoint pair (O_0,O_10) with opposite
  eps.
- 11×11 connection: gap divisibility constants (20160, 36000, 1422) are
  usable pruning priors; not consumed here.
- 11x11 empty board: UNKNOWN invariant, no verdicts consumed; check.py /
  build.py not run (no repo checkout, per fastlane convention).
