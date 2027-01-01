# caps-m4row-leadflip-20270101 (K8422)

Lemma NUML-LEAD + Theorem THRESH-FLIP: the v-leading coefficient
of the NumL engine, the exact sign-flip threshold a0(k) of the
main pair M(k), and the superlinear drift of the G-k-POS
certificate base. Fast lane, 2027-01-01 (0820z session,
continuation 4, second result).

## Lemma NUML-LEAD (universal, hand proof)

For all integers a >= 4, t >= 1:

    [v^(a-1)] NumL_a(a,t,v) = 3(a-5) t^a,

and deg_v NumL = a-1 exactly for a != 5. The a = 5 slice is the
unique degree-degenerate one (the v^4 coefficient vanishes; t = 1
gives the zero polynomial NumL(5,1,v) = 0), echoing the K8417
Q-LEAD note that a = 5 is special.

Hand proof (coefficient bookkeeping on the six summands; write
P_J = prod_{j in J}(t(v+1)-j), Q_r = prod_{i=0}^{r}(tv-i)):
[v^m]P_J = t^m and [v^(m-1)]P_J = m t^m - (sum J) t^(m-1);
[v^(r+1)]Q_r = t^(r+1) and [v^r]Q_r = -r(r+1)/2 t^r.
The degree-a parts cancel (4-2-2 = 0). Collecting [v^(a-1)]:
the t^a terms give 4(a-4) + 2(t-1) - 2(a-1) - (t-a) - (t-1) =
3(a-5); the t^(a-1) terms give -4(S4+6) + 2S1 + a(a-1) with
S4 = sum_{4}^{a-1} = a(a-1)/2 - 6 and S1 = a(a-1)/2, which
telescopes to 0. Hence [v^(a-1)]NumL = 3(a-5)t^a.

## Corollary M-LEAD (universal)

For the main pair M(k) := NumL(k) - k NumL(k-1):

    [v^(a-1)] M(k) = 3(a-5) k [k^(a-1) - (k-1)^a],

nonzero for all integers a >= 2, k >= 2, a != 5 (coprimality of
k and k-1 forbids k^(a-1) = (k-1)^a for a >= 2), so
deg_v M(k) = a-1 there. Cross-tie: K8417 Q-LEAD's
[v^(t-1)]Q = 3t^t(a-5) is the same constant 3(a-5); the W-lead
LC(W_t) = t^(a-t) reconciles the two (LC(NumL) = LC(W) x
[v^(t-1)]Q).

## Theorem THRESH-FLIP (universal, hand proof)

For all integers k >= 2, a >= 6:

    sign([v^(a-1)] M(k)) = sign(a - a0(k)),
    a0(k) := min{a >= 2 : k^(a-1) > (k-1)^a}
          = floor(ln k / ln(k/(k-1))) + 1.

The floor form follows from strict monotonicity of (k/(k-1))^a;
the flip point a* = ln k/ln(k/(k-1)) is never an integer in the
relevant range (an integral a* would force k^(a-1) = (k-1)^a,
impossible by coprimality). The kit verifies the floor form via
the equivalent integer pinning inequalities
k^(a0-2) < (k-1)^(a0-1) and k^(a0-1) > (k-1)^a0.

Table (k = 2..14):
    a0 = 2, 3, 5, 8, 10, 13, 16, 19, 22, 26, 29, 33, 36.

Asymptotics: a0(k) = (k-1) ln k + (ln k)/2 + O(ln k / k), i.e.
the G-k-POS certificate base drifts superlinearly (~k ln k).
Law breaks pinned by the kit (k <= 60):
- 2k-2: equality exactly at k in {2,5,6}, strict above for
  k >= 7 (so the K8414/K8418 "base = 2k-2" pattern dies at k=7),
  and a0 < 2k-2 at k in {3,4};
- 2k-1 (the K8420 open-question candidate): fails from k=8 on;
- 3k-8 (the empirical k in [6,10] law): equality exactly on
  k in [6,10], strict above for k >= 11.
The certificate constant c(k) = k((k-1)/k)^(a0(k)-k) tends to e
(numeric observation: 2.5 < c(k) < 3 and |c(k) - e| < 0.2 for
k in [7,60]).

## Consequences for the T_k-EXACT program

- Obstruction (the point of the theorem): for a < a0(k) the
  v-lead of M(k) is negative, so M(k) < 0 for all sufficiently
  large v; no proof of out-regime positivity of M(k) can exist
  below a0(k). The G-k-POS route therefore has exactly the base
  a0(k). Published bases: a0(5)=8 (K8414), a0(6)=10 (K8418),
  a0(7)=13 (K8420) - all match the formula.
- T8-EXACT: certificate base 16, constant 8(7/8)^8, explicit
  small-a closure for a in {9..15} (7 slices, the largest
  closure load so far). T9: base 19, closure {10..18}. The
  closure load grows like a0(k) - k - 1 ~ k ln k - k.
- The K8419 README induction skeleton ("per-k G-k-POS at base
  a0 = 2k-2") is corrected: the base is a0(k) = floor(ln k /
  ln(k/(k-1))) + 1, and the number of explicit small-a slices is
  not uniformly bounded.

## Census (finite observation, clearly labeled)

On the G-k-POS regime v >= band_{k-1}+1 (band_{k-1} =
(a-k)//(k-1)), for k in [5,14]:
- M(k) has negatives for every a < a0(k) (first negative found
  by early-exit scan, v <= 1000 on the a in {a0-1, a0} slices,
  v <= 400 elsewhere);
- M(k) > 0 for every a in [a0(k), a0(k)+4] on v <= 400/1000;
- the a = a0(k) slices are clean to v <= 2000 for k in [8,14].
Cap artifact demonstrated: (k=13, a=32) = (a0-1 slice) is clean
to v <= 400 (its first negative is at v = 952, pinned exactly in
G5), so a fixed-cap census can underestimate the threshold -
the lead-flip law is the right invariant, and at cap 1000 the
census threshold again equals a0(k) for all k in [5,14].

## Verifier

`scripts/verify_leadflip.py` (stdlib only, exact integer/
Fraction arithmetic, deterministic, fail-closed). Gates
(ALL PASS, ~1.4 s, 9,292 checks):

- G1-LEAD 1,191: NUML-LEAD identity + degree grid
  t in [1,14] x a in [4,45], incl. the a=5 degenerate slices
  (v^4 coefficient 0, deg <= 3, NumL(5,1) = 0).
- G2-MLEAD 777: M-LEAD identity + degree + never-zero grid
  k in [2,14], a in [max(k+1,4), 3k+4] (a=5 degenerate slice
  checked separately).
- G3-THRESH 6,769: a0(k) integer search + both pinning
  inequalities (floor-form equivalence) + sign pattern
  a in [6, a0+5] + table k in [5,14] + law-break pins
  (2k-2 / 2k-1 / 3k-8), k in [2,60].
- G4-CENSUS 157: regime census k in [5,14] (band-definition
  pin against the published K8406 band_t, negatives below a0,
  clean a0..a0+4), v caps 1000/400.
- G5-DEEP 10: a = a0(k) slices clean to v <= 2000 (k in [8,14]);
  (13,32) first-negative pin: negative at v = 952, nonnegative
  at 951 and on the whole regime below 952.
- G6-CROSS 10: published bases (8, 10, 13); published
  certificate constants 320/125, 625/216, 326592/117649 as
  exact Fractions; LC value pins 28086390 at (k=6,a=10) and
  131139655080 at (k=7,a=13), closed form vs polynomial engine.
- G7-ASYM 221: c(k) bounds (2.5, 3) for k >= 5, |c(k) - e|
  < 0.21 (k >= 5) / < 0.2 (k >= 7), drift a0(k+1)-(k+1) >
  a0(k)-k strictly increasing for k in [5,59] (numeric
  observation, float e).

Tamper tests 8/8 fail-closed: numllead (expected constant 3->4),
mlead (+1 on the difference), table (a0(7) 13->12), pin (lower
pinning inequality reversed), engine-t7 (t=7-selective t1
coefficient 4->5), band (regime band +1, caught by the
definition pin), const625 (625/216 -> 625/215), deep952 (952 ->
953). Deterministic: md5 eaff66ab1fcef11c46306711ef5f9bdd
(byte-identical across reruns; timing field excluded from the
hash).

## Relations

- Answers the K8420 open question "2k-1 stable or drift":
  drift, with the exact law a0(k) = floor(ln k/ln(k/(k-1)))+1.
- Corrects the K8419 README induction skeleton (base 2k-2).
- Explains the K8414/K8418/K8420 certificate constants
  5(4/5)^3, 6(5/6)^4, 7(6/7)^6 as c(k) at a0(k), and their
  -> e asymptotics.
- Depends on K8406 (band definitions), K8404/K8407 (engine).
- Open: prove M(k) > 0 on the whole regime v >= band+1 for all
  a >= a0(k) (G-k-POS generalization; known for k <= 7, census
  k in [8,14]); the a=k+1 exception-row law; T8-EXACT assembly
  (base 16 + 7 explicit slices).
