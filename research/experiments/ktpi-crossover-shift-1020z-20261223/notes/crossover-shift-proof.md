# The O(phi) crossover shift: independent derivation, equivalence with K3046, and structural corollaries

Session 1020z, 2026-12-23. This note records an INDEPENDENT derivation of the
O(phi)/O(phi^2) crossover-shift laws of the winner map, carried out in this
session from a different parametrization and with a different verification
methodology than the parallel 1015z session, and the equivalence audit that
relates the two. The parallel session published the parity-free Theorem A' and
the first-through-fifth-order shift laws as K3046
(`research/knowledge/items/K3046-diag-hi-range-exact-windows.md`) while this
session was in flight; the audit below shows the two derivations meet
exactly. Statements genuinely new here: Theorem F (phi^2-cleanliness), Theorem
U (uniform territory-extension direction), the argmin semantics of the winner
map, and the term-by-term equivalence lemma for the two mu-parametrizations.

Throughout, `phi` is the sector angle (phi = atan(1/t)), `s*` the shape
parameter in (0,1), and `2N^k` the record's common scale. Windows are
normalized as `W/(2N^k)`; we write W for the normalized value.

## 0. Setup, conventions, and the winner-map semantics

The winner map of K3044/K3045 assigns to each record the *verdict-relevant*
window: the tighter (smaller) of the best family (shadow) window and the best
diagonal window. Equivalently,

```
winner = "fam"  iff  W_shadow(s*) < W_diag(s*),   else "diag"
```

with NOFAIL certified by the winner window. This argmin semantics is the one
used by the K3045 scan outputs (`shadow_ratio` = W_shadow/minTT,
`diag_ratio` = W_diag/minTT, recorded winner "fam" iff shadow_ratio <
diag_ratio) and it is the semantics verified here. The *max*-window question
(which window is largest) is a different question and is NOT tracked by the
winner map; the crossover equation W_fam(s*) = W_diag(s*) is, of course,
label-independent.

Family windows are indexed by the eight crossover constants of K3044:
`b_0 = sqrt(2)/8`, `c_1 = 1 - sqrt(2)/2`, `c_2 = sqrt(2)/4`,
`c_3 = (4-sqrt(2))/6`, `c_4 = (2+sqrt(2))/6`, `c_5 = (2-sqrt(2)/2)/2`,
`c_6 = sqrt(2)/2`, `c_7 = 1-sqrt(2)/8`. Each constant c_k carries an adjacent
family with a window of the form

```
W_fam = 2 N^k sin(sigma(s*) phi) cos(c(s*) phi),     (normalized: drop 2N^k)
```

with the following table (valid in the phase band containing c_k; n is the band
parameter, kmod8 the record class):

```
family   phase   sigma(s*)        c(s*)              sigma' = dsigma/ds*
ZS       b_0     4s*              4n                 +4
F        c_1     1 - s*           4n+1+s*            -1
E        c_2     2s*              4n+2              +2
G        c_3     2 - 3s*          4n+2+s*           -3
J        c_4     3s* - 1          4n+3-s*           +3
H        c_5     2 - 2s*          4n+2+2s*          -2
H'       c_6     s*               4n+4-s*           +1
I        c_7     4 - 4s*          4n+4              -4
```

Verification P0 (477/477 records, dedup corpus) confirms the geometric mu and
the family sigma/c table against the raw scan, to 5.0e-10.

## 1. Theorem A' (single-band parametrization) and the equivalence lemma

Let `frac_bar(x)` be x folded into (-1/2, 1/2]. This session's closed form for
the best diagonal window is

```
W_diag = 2 N^k sin(phi) sin(pi/4 + 2 phi mu),
mu = min_m |frac_bar(beta_m + 1/2)|,
beta_m = (k mod 8)/8 - n/4 - sigma_m(2m+1) s*/4  (mod 1),
sigma_m(2m+1) = (1, -3, 5, -7)   for m = 0..3.
```

**Equivalence Lemma.** This parametrization is TERM-BY-TERM identical mod 1 to
the parity-free form of K3046 (1015z):

```
dev_m = |frac_bar(A_m - (2m+1) u + 1/2)|,   A_m = frac((2m+1) w/4),
u = s*/4,   w = ((k mod 8)/2 - n) mod 4.
```

Proof: (k mod 8)/8 - n/4 = ((k mod 8)/2 - n)/4 == w/4 (mod 1), and
A_m = frac((2m+1)w/4) satisfies A_m == w/4 (mod 1) for even m (difference
m·w/2, an integer since m is even) and A_m == -w/4 (mod 1) for odd m
(difference (m+1)w/2, an integer since m+1 is even). The sign flip on odd m is
absorbed by sigma_m = (1,-3,5,-7) = (-1)^m(2m+1). QED.

Consequences:
- The single-band form is valid for BOTH parities of w on the k-even domain:
  it was verified against the raw-scan geometric mu on all 477 corpus
  records INCLUDING 93 records with w = ((k mod 8)/2 - n) mod 4 odd
  (max deviation 9.67e-14; w-even subset 5.33e-13). So the K3046 erratum's
  "single-band constant form is valid for w even only" applies to a
  reduced draft variant (with kappa' = k/2-based constants), not to this
  unreduced form.
- Verification P1: 477/477 records (including the full hi range), max
  relative deviation 1.17e-15. This independently re-verifies K3046's
  Theorem A' through the equivalent parametrization.
- Audit: 16016-point grid (kmod8 in {0,2,4,6} x n in 0..3 x 1001 s* values),
  0 disagreements between the two closed forms.

The only s* at which two distinct m-columns of the argmin coincide are the
resonance rationals s* in {1/3, 1/2, 2/3} (K3046's list {1/3, 1/2, 4/7, 2/3,
4/5} is the full 6-phase boundary set for the residue sort; {1/3, 1/2, 2/3}
are the ones where the mu-argmin degenerates in this parametrization); the
formula extends through them by continuity.

## 2. Theorem F: family windows are phi^2-clean

**Theorem F.** For every family window W = 2 sin(sigma phi) cos(c phi)
(normalized), the Taylor expansion at phi = 0 has NO O(phi) term:

```
W = 2 sigma phi (1 + e phi^2 + O(phi^4)),   e = -(sigma^2/6 + c^2/2).
```

The O(phi) term vanishes identically because the sine contributes odd powers
and the cosine even powers only. This is the structural reason the crossover
comparison against W_diag = sqrt(2) phi (1 + 2 mu phi + ...) is clean at
first order, and it is why the family side of every crossover balance carries
no phi^2-anomaly. (New named lemma; implicit in K3046's order-by-order
derivation.)

Verification P2: 72 checks (8 families x 9 sector angles), max residual
against the closed form 1.67e-8.

## 3. Theorem W: the crossover expansion to O(phi^2) — same laws as K3046

Let s_x be the exact crossing point of the adjacent family window and the
diagonal window near the constant c_k: W_fam(s_x) = W_diag(s_x). Then

```
s_x = c_k + d1 phi + d2 phi^2 + O(phi^3)

d1 = sqrt(2) mu_k / sigma'_k

d2 = [ sqrt(2)(2 mu'_k d1 - 2 mu_k^2 - 1/6) + sigma_k(sigma_k^2/3 + c_k^2) ] / (2 sigma'_k)
```

where mu_k = mu(c_k) and sigma_k, c_k, sigma'_k are the family table values at
s* = c_k, and mu'_k = dmu/ds*|_{c_k} = -sigma_m(2m+1) sign(fb_m)/4 for the
minimizing m (mu is piecewise linear, so mu'' = 0).

*Derivation sketch.* Expand both windows at s* = c_k, phi small, and match
powers of phi in W_fam(s*) = W_diag(s*). By Theorem F,
W_fam = 2 sigma_0 phi + 2 sigma' d1 phi^2 + (2 sigma_0 e + 2 sigma' d2) phi^3
+ O(phi^4) (sigma_0 = 1/sqrt(2) at the constant; the c'(s*) phi term of the
cosine enters at O(phi^4) only). Theorem A' gives
W_diag = sqrt(2) phi + 2 sqrt(2) mu_0 phi^2 + sqrt(2)(2 mu' d1 - 2 mu_0^2 - 1/6)
phi^3 + O(phi^4). Matching: phi^1 fixes sigma_0 = 1/sqrt(2) (this IS the
constant c_k), phi^2 gives d1, phi^3 gives d2.

**Identity with the K3046 shift laws.** With their notation a' = sigma',
A = 1/sqrt(2), B = c(s*) at the constant, their first law is
d_i mu with d_i = sqrt(2)/a' — identical to d1 — and their second law is

```
delta_2 = [2 d_i mu mu' - 2 mu^2 - 1/6 + A^2/6 + B^2/2] / (sqrt(2) a')
```

which is algebraically equal to d2 above (substitute d_i = sqrt(2)/a' and
sigma_k = A). Audit D: over all 128 (family, kmod8, n) cases,
max |d1 - d_i mu| = 0.0 and max relative |d2 - delta_2| = 1.16e-15.
This session's independent derivation therefore arrived at the SAME
first/second-order laws as K3046 by a different route; the equivalence audit
is the certificate.

Verification PN (this session's independent method): 128/128 cases
(8 constants x 4 kmod8 x 4 n), numerically extracted crossovers (adaptive
window fit + Richardson chain) give d1 max rel dev 2.8e-8, d2 max 2.7e-5
relative (normalized: 3.6e-6; the raw figure is noise-amplified for small
|d2|). This is complementary to K3046's P5 (86 exact float64 solves) and
60-digit re-solves: it covers the full (kmod8, n) grid per family.

## 4. The b_0 row subsumes the published K3039 Theorems B and B' exactly

For the band-0 row (c = 4n, sigma = 4s*), the Theorem W formulas reduce to:

```
d1 = (sqrt(2)/4) mu_0                                   (= published c(kappa))
d2 = (sqrt(2)/8)(8n^2 - 1/12 - 2 mu_0^2 + (sqrt(2)/2) mu_0 mu_1)
                                                        (= published C_2(kappa, n))
```

symbolically: the numerator of the Theorem W d2 at the b_0 row is
mu_0 mu_1 - 2 sqrt(2) mu_0^2 - sqrt(2)/12 + 8 sqrt(2) n^2, and dividing by 8
reproduces the published C_2 term-by-term (the K3039 formula is the n = 0
special case). Checked symbolically and numerically against the PUBLISHED
c(kappa)/C_2(kappa, n) tables (P6: 16/16 cases, max rel dev 1.78e-15) — a
direct published-table match, complementary to K3046's exact-solve check of
the same claim.

## 5. Theorem U: the uniform direction of the O(phi) shift

**Theorem U.** mu >= 0 always; hence sign(d1) = sign(sigma'). The family's
argmin-territory (the set of s* where W_fam < W_diag, i.e. where the winner
map says "fam") always extends PAST the nominal constant, by the amount
sqrt(2) mu_k phi/|sigma'_k| + O(phi^2):
- sigma' > 0 (ZS, E, J, H'): fam territory is below c_k and extends UP past it
  (d1 > 0 moves the crossing above c_k);
- sigma' < 0 (F, G, H, I): fam territory is above c_k and extends DOWN past it
  (d1 < 0).

In winner-map language: the eight constants are not the actual boundaries;
the actual boundary is displaced toward the diagonal side of each constant by
sqrt(2) mu_k phi/|sigma'_k| at first order. (New corollary; consistent with
K3046's d-table signs b0:+, c1:-, c2:+, c3:-, c4:+, c5:-, c6:+, c7:-, which
are exactly sign(sigma') for the eight rows.)

## 6. Structure of mu_k: the (k/2 - n) mod 4 dependence and resonance rationals

mu_k depends on (k, n) only through (k mod 8, n mod 4), equivalently through
w = ((k mod 8)/2 - n) mod 4 together with the band parity needed for the
linear part. As a function of s*, mu is piecewise linear with slope
mu' = -sigma_m(2m+1)/4 · sign(fb_m) on each piece; the breakpoints are the
diagonal-resonance rationals

```
s* = (kappa/2 - n + 2 + 4z) / sigma_m(2m+1),   z in Z, denominator in {1,3,5,7}
```

i.e. rationals with denominator 1, 3, 5, 7 in (0,1). The nearest breakpoints
to c_1, c_3, c_4, c_6 are 2/7, 3/7, 4/7, 5/7 respectively.

The band-0 first-order displacement table (d1 for n = 0, kmod8 = 0, 2, 4, 6):

```
family   k=0        k=2        k=4        k=6
b_0    +0.06740   +0.02099   +0.01563   +0.01026
c_1    -0.01777   -0.04289   -0.10355   -0.16421
c_2    +0.04105   +0.01072   +0.06250   +0.09283
c_3    -0.01825   -0.03452   -0.05079   -0.00197
c_4    +0.03452   +0.01825   +0.00197   +0.05079
c_5    -0.01072   -0.04105   -0.09283   -0.06250
c_6    +0.04289   +0.01777   +0.16421   +0.10355
c_7    -0.02099   -0.06740   -0.01026   -0.01563
```

with the exact s* -> 1-s* antisymmetry pairs (b_0, c_7), (c_1, c_6), (c_2, c_5),
(c_3, c_4) (values confirm it row-wise after accounting for the kmod8 flip).

## 7. Verification summary

All checks were run by `scripts/crossover_shift_verify.py` (P0-P6, PN) and
`scripts/form_equivalence_audit.py` (audit A-D) against the published scan
corpora (K3045 kit: 7 t-scan jsonl files; K3044 kit: hi-rays-slim.jsonl; all
sha256-matched to the published manifests), plus the K3039 published
c(kappa)/C_2(kappa,n) tables. Outputs: `outputs/crossover-shift-verification.txt`
and `outputs/form-equivalence-audit.txt`.

- P0 geometric constants: 477/477 records, 5.0e-10.
- P1 Theorem A' (all s*, incl. hi range): 477/477, max rel dev 1.17e-15.
- P2 Theorem F phi^2-cleanliness: 72 checks, 1.67e-8.
- P3/P4 crossover records near all 8 constants: 312 near-constant records,
  adjacency 312/312, leading-order side classification misses 8/312; adding
  d1 phi resolves 4 more; adding d2 phi^2 resolves all remaining (0 misses on
  the asymptotic subset c phi <= 0.15, 300 records: 6 -> 2 -> 0). The five
  K3044-noted shift observations are resolved at first order (c_2@t=1012,
  c_4@t=27, c_5@t=125, c_6@t=668); the two c_1@t=31 boundary records need
  the second order (c phi = 0.29/0.42, near the 2/7 breakpoint).
- P5 flip brackets: 18/18 tight two-sided brackets around the displaced
  crossings (band 0 and 1); one wide bracket (band 1, containing c_4/c_5/c_6)
  reproduces with a documented direction quirk.
- P6 b_0 row vs published c(kappa), C_2(kappa,n): 16/16, 1.78e-15.
- PN numerical d1/d2 (adaptive fit + Richardson): 128/128 cases, d1 2.8e-8,
  d2 2.7e-5 raw / 3.6e-6 normalized.
- Audit A (mu forms vs raw-scan geometric arbiter, by w parity): 384 w-even +
  93 w-odd records, both forms pass (5.33e-13 / 9.67e-14), 0 failures.
- Audit B (two closed forms on the k-even grid): 0/16016 disagreements.
- Audit C: the corpus really contains 93 w-odd records (e.g. (k,t,n) =
  (3584,1140,1), (766,243,1), (566,179,1), (100,31,1)).
- Audit D (shift-law identity with K3046): max |d1 - d_i mu| = 0.0, max
  relative |d2 - delta_2| = 1.16e-15 over 128 (family, kmod8, n) cases.

## 8. Limitations and open ends

- O(phi^3) and beyond are NOT derived here; K3046 carries them to fifth
  order. This session's contribution at third order and up is none.
- At the resonance rationals {1/3, 1/2, 2/3} the diagonal window degenerates
  (two m coincide); distinctness through these points holds by continuity
  but the crossover branch near them deserves care.
- The second-order side classification was verified on 312 near-constant
  records with k <= 8520; boundary-zone records (c_1@t=31 class, near 2/7)
  sit at residual level 1e-4 and were classified correctly only at second
  order.
- d2 can have opposite sign from d1; Theorem U is therefore a statement
  about the O(phi) term only.
- The winner semantics is argmin (verdict-relevant); max-window comparisons
  are a different question and are not covered by the theorems here.
- The mu-form equivalence (Lemma §1) is proved for the k-even domain and
  verified there; odd k is out of scope for both sessions.
- The eleven-by-eleven global search is out of scope; the displaced
  boundaries s_x = c_k + d1 phi + d2 phi^2 are strictly sharper than the
  nominal constants as a pruning heuristic if that lane wants them.
