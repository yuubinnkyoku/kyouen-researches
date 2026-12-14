# L3 PROPG-FAILURE-MODES: classification of the failure modes of Proposition G's premises (K2357 / K2358), on five constructed 2-D instances

Kit: `parabola-ddim-moment-curve-s0-l3-propg-failure-modes-1915z-20261214`
Verifier: `scripts/propg_failure_modes.py` -- prints
`PROPGFAILUREMODES_OK checks=75 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime < 1 s.

## RECAP (K2357 / K2358)

Proposition G-2D: let g(v) = e+ - (v-c)^T M (v-c) with M
symmetric positive definite in k=2, W = {x in Z^2 :
x1 >= x2+1, x2 >= 1}, m = (2,1).  If (G1) every entry of M
is nonnegative and (G2) both vertex shifts shift_i(m) =
g(m+e_i) - g(m) = -2(M(m-c))_i - M_ii are strictly negative,
then the argmax of g over the INFINITE wedge is exactly {m}.
This kit delimits where the conclusion actually needs its
premises: which parts of (G1)/(G2) are necessary, which are
dispensable, and by which mechanism each failure breaks (or
fails to break) the conclusion.

## LEMMA R (hand proof; membership premises machine-checked)

For BOTH published wedge families -- W2 above with m = (2,1),
and the 3-D census wedge W3 = {x : x1 >= x2+1, x2 >= 2,
1 <= x3 <= x2-1} with m = (3,2,1) -- we have m+e_1 in W but
m+e_2 not in W (and m+e_3 not in W3).  Hence shift_1(m) > 0
implies g(m+e_1) = g(m) + shift_1(m) > g(m) with m+e_1 in W,
so the Proposition-G conclusion FAILS.  I.e. (G2) restricted
to direction 1 (the free direction) is NECESSARY for both
wedge families.  Directions 2 (both families) and 3 (W3)
admit no immediate witness: FM4/FM5 below show that
direction-2 positivity is then NOT decisive.

## The five constructed instances

All five are self-defined (outside the published template
family -- disclosed as such); every argmax below is a
COMPLETE enumeration of S^W = S intersect W, hence a
rigorous finite conclusion.  Since m is in S^W (g(m) >= 0
checked) and every wedge point outside S has g < 0 <= g(m),
the argmax over the INFINITE wedge equals the argmax over
S^W in every instance.

| mode | M | c | e+ | vertex shifts | (G1) | argmax | g* | conclusion |
|---|---|---|---|---|---|---|---|---|
| FM1 | [[2,1],[1,2]] | (5,5) | 150 | +18/+20 | yes | {(5,4),(6,4),(6,5)} | 148 | FAILS |
| FM4 | [[2,5],[5,20]] | (-3,3) | 308 | -2/+10 | yes | {(2,1)} | 278 | HOLDS |
| FM5 | [[2,1],[1,2]] | (3/2,13/5) | 1791/50 | -4/5,+17/5 | yes | {(3,2)} | 162/5 | FAILS |
| FM2 | [[3,-1],[-1,3]] | (0,0) | 100 | -13/-5 | no | {(2,1)} | 89 | HOLDS |
| FM3 | [[3,-1],[-1,3]] | (27/10,17/10) | 100 | -1/5,-1/5 | no | {(3,2)} | 2491/25 | FAILS |

## Findings

1. (G2) direction 1 is necessary (Lemma R, general, both
   wedge families).  FM1 demonstrates it concretely: witness
   (3,1) in W with g = 94 > g(m) = 76; the full argmax is a
   THREE-point tie {(5,4),(6,4),(6,5)} at g = 148, each
   point at A-distance^2 exactly 2 from c (the integer wedge
   points closest to c in the A-metric) -- the argmax moves
   off m toward c and need not be unique.
2. (G2) direction 2 is NOT decisive.  FM4: vertex shift
   +10 in direction 2 only, yet the conclusion HOLDS -- the
   reversal is absorbed by the wedge geometry (m+e_2 = (2,2)
   is not in W; the two-step m -> m+e_1 -> m+(1,1) has gain
   shift_2(m+e_1) + shift_1(m) = 0 + (-2) = -2 < 0, with
   shift_2(m+e_1) = 0 EXACTLY: g(3,2) = g(3,1) = g(m) - 2).
   FM5: vertex shift +17/5 in direction 2 only, and the
   DIAGONAL step breaks it: gain = 7/5 - 4/5 = 3/5 > 0,
   argmax = {(3,2)} = m+(1,1).
3. (G1) is NOT necessary (FM2: conclusion holds without it,
   argmax = {(2,1)}, g* = 89, even though S^W contains LOCAL
   shift reversals away from the argmax: (5,1) with
   shift_2 = +1 and (6,1) with shift_2 = +3; no direction-1
   reversal exists in S^W since shift_1 = -6b+2d-3 <=
   -4d-9 < 0 on W) but CANNOT BE DROPPED (FM3: with (G2)
   holding -- both vertex shifts -1/5 -- the negative
   cross-term tilts the A-metric, c lies exactly on the
   wedge edge b = d+1, and the interior point (3,2) =
   c + (0.3,0.3) beats m = c - (0.7,0.7) by g(3,2) - g(m)
   = 8/5 > 0; S^W contains 9 reversal points yet the argmax
   is a single point).

## Enumeration protocol (rigorous, exact Fractions, no floats)

For 2x2 PD M, lambda_min >= det/tr (lambda_min lambda_max =
det, lambda_max <= tr), so g(v) >= 0 forces
(det/tr)|v-c|^2 <= e+, i.e. |v-c|^2 <= R2 = e+ tr/det.  The
box [floor(c_i) - Rint - 1, floor(c_i) + Rint + 1] with
Rint = floor(sqrt(R2)) (exact integer isqrt) contains every
such v; enumerating the box gives the COMPLETE set S^W
(FM1: 70 points, FM2: 13, FM3: 27, FM4: 29, FM5: 11).  A
second enumeration with the box padded by +2 confirms
stability in every instance.  All arithmetic is exact
integer/Fraction; the JSON records fractions as "p/q"
strings.

## Protocol

Zero import from the published verifiers; the five
instances are self-defined (no dependency pins).  Exact
integer/Fraction arithmetic throughout.  Deterministic;
run three times, byte-identical.  Final line
`PROPGFAILUREMODES_OK`.

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
