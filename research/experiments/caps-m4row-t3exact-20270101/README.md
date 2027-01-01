# caps-m4row-t3exact-20270101 (K8411, fast lane)

Theorem T3-EXACT: complete zero set of d_3(0)|(a,v) for all a >= 6, v >= 0:

    d_3(0)|(a,v) = 0  <=>  0 <= v <= (a-4)//3,
    strictly positive outside that band.

This discharges the K8409 open task (b) "T3-EXACT": the converse
direction of K8406 DK-ZEROS for k=3 (no extra zeros beyond the
band), with the outside-band sign fully determined.

## Proof (hand, universal)

d_3(0)|(a,v) = NumL(3) - 3 NumL(2) + 3 NumL(1), NumL(0) = 0.
Four regimes; band := (a-4)//3, v_lo := (a-1)//2 = (a-3)//2 + 1.

(i) v <= band: v <= a-2 so NumL(1) = 0 (T1, K8404); v <= (a-3)/2
    so NumL(2) = 0 (T2-EXACT band, K8409); NumL(3) = 0 (BOARD-ZEROS,
    K8406) with all six summands vanishing individually (v = 0 via
    tv factors; v >= 1 via j = 3v+3 in [4,a-1] and i = 3v in
    [0,a-4]). d_3 = 0. (DK-ZEROS k=3.)

(ii) band < v <= (a-3)//2: NumL(1) = NumL(2) = 0, so d_3 = NumL(3)
     = W_3 * Q_3(v) > 0: all factors of W_3 positive (3v >= a-3 >
     a-4) and Q_3 positive definite (K8406 T3-DISC:
     disc(Q_3) = -81 g_4(a) < 0, lead 81(a-5) > 0, a >= 6).

(iii) v >= v_lo (mid2 and tail together): NumL(1) >= 0 (T1), so
     d_3 >= W_3 Q_3 - 3 W_2 Q_2. PAIR-32: 3v-m >= (3/2)(2v-m)
     (2(3v-m) - 3(2v-m) = m >= 0) gives
     W_3 >= (3/2)^(a-3) W_2 / (2v-a+3), and on v >= v_lo:
     W_2 > 0, 2v-a+3 >= 1, Q_3 > 0, hence
         d_3 >= W_2 * E_a(v) / (2^(a-3) (2v-a+3)),
         E_a(v) := 3^(a-3) Q_3(v) - 3*2^(a-3) Q_2(v)(2v-a+3).
     E_a is a quadratic, strictly increasing on [v_lo, inf):
     E'(v) >= A(a-2) + B = 9*3^(a-3)(a-5)(7a-13)
                       - 12*2^(a-3)(2a^2-13a+17) > 0,
     via (3/2)^(a-3) >= 27/8 > 44/87 >= (4/3) g(a) with
     g(a) = (2a^2-13a+17)/((a-5)(7a-13)) strictly decreasing
     (g' numerator -5a^2+22a-29 < 0 for all a) and g(6) = 11/29.
     Parity closed forms at v_lo (even: v_lo = (a-2)/2,
     2v_lo-a+3 = 1, Q_2(v_lo) = 4(a-4)^2,
     Q_3(v_lo) = Pe(a)/4; odd: v_lo = (a-1)/2, 2v_lo-a+3 = 2,
     Q_2(v_lo) = 2(2a^2-13a+17), Q_3(v_lo) = Po(a)/4):
       even: E_a(v_lo) = (3^(a-3) Pe(a) - 48*2^(a-3)(a-4)^2)/4,
       odd:  E_a(v_lo) = (3^(a-3) Po(a) - 48*2^(a-3)(2a^2-13a+17))/4,
       Pe(a) = 53a^3-459a^2+1186a-984,
       Po(a) = 53a^3-333a^2+403a-219,
     both > 0 (a = 6,8 resp. 7 directly; a >= 10 even via
     Pe >= 71a^2 and (27/8)*71a^2 > 48(a-4)^2; a >= 9 odd via
     Po >= 144a^2 and (27/8)*144a^2 > 48(2a^2-13a+17)).
     Hence d_3 > 0 for all v >= v_lo.

## Kit contents

- scripts/verify_t3exact.py: stdlib-only, exact integer/Fraction,
  deterministic, fail-closed. 8 gates, ALL PASS in ~5 s:
  - G1-REG (3,063): engine regression; T1 closed form; T2/T3
    product forms as per-a polynomial identities (a+1 points vs
    degree <= a, a in [6,40]: complete per-a proof); Q_3 positive
    definite (disc identity complete via 6 points, quartic pinned
    [6,12], a >= 13 via 4a^3(a-13) >= 0 + 267a^2-674a+695 > 0);
    Q_2 root position a in [6,200].
  - G2-BAND (245 + 1,470 summands): regime (i) mechanism.
  - G3-MID1 (131): regime (ii).
  - G4-OUT (2,135 + 832 pins + 2,835 mono tie): regime (iii) chain,
    E coefficient identities, E' bound, g-ratio, parity closed
    forms, Pe/Po lower-bound pins, E numeric monotonicity.
  - G5-CENSUS (1,377): zero set exact on a in [6,30] x v in [0,50]
    + sparse {50,100}.
  - G5X-EXT (8,305): extended census a in [6,60] x v in [0,150].
  - G6-DKX (861): DK-ZEROS cross-tie k in {1,2,3,4}.
  - G7-KMAP (50,172): general-k finite observation (NOT a theorem):
    k in [1,12] x a in [max(6,k+1),45] x v in [0,110]; k-EXACT
    pattern clean for k <= 4; violations pinned: k in [5,12] only
    a = k+1 (negatives at v in {1,2}), k in [9,12] additionally
    a = k+2 (negative at v = 1 only); no extra zeros anywhere.
- output/t3exact_verification.json: gate outputs (byte-identical
  rerun, md5 c60576b2702663f18f5331f7f529093c).
- MANIFEST.sha256.

Tamper tests: 8/8 detected (band +1, Q_3 +1, engine t-selective +1,
engine constant +1 [caught by G1 product forms, cancels in diff],
diff +1, Pe +1, Po +1, quartic +1).

## Epistemic status

Universal theorem, hand proof; the machine verifies every
algebraic identity per (a,t) completely (product forms), the
inequality chain and certificates on finite supports, and
independent-engine census. The G7 general-k map is a finite
observation and is NOT claimed as a theorem. check.py / build.py
not run (PC unreachable, scheduled task). 11x11 empty board
remains UNKNOWN; verdicts not consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's prerogative.
