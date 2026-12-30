# caps-qstar-row17-20-20261230 — threshold row j=17..20 + cross(19..22) (fast lane)

Extends K8062 (Theorem W* machinery), K8142 (q*_15, cross(17)),
K8144 (q*_16, cross(18), generalized additive constants). Third kit of
the 2026-12-30 1100z fast-lane session. Run in the upgraded sandbox
(sympy 1.14, Python 3.12); one-shot gate run 2026-12-30, ALL GATES
PASS (see `output/row17_20_verification.json`).

## Results (all proved for w=3, all integers)

**Theorem A (rung (j+2,1) vs Phi(3), j = 17..20).** Rung (j+2,1) =
profile (t-j-2, t-1, t) exceeds Phi(3) iff q >= q*_j:

| j  | t*_j = q*_j - 1 | q*_j |
|----|------------------|--------|
| 17 | 4849731          | 4849732 |
| 18 | 10223691         | 10223692 |
| 19 | 21495892         | 21495893 |
| 20 | 45088862         | 45088863 |

Threshold row (j=1..20): 10, 28, 73, 179, 421, 967, 2186, 4878, 10770,
23574, 51227, 110625, 237607, 507949, 1081396, 2293820, 4849732,
10223692, 21495893, 45088863 (last 4 new; j<=16 published).

**Theorem B (cross(jk), jk = 19..22).** tc(jk) = t*_{jk-2} - 2^(jk-1),
cross(jk) = q*_{jk-2} - 2^(jk-1):

| jk | tc(jk) | cross(jk) |
|----|----------|-----------|
| 19 | 4587587  | 4587588 |
| 20 | 9699403  | 9699404 |
| 21 | 20447316 | 20447317 |
| 22 | 42991710 | 42991711 |

Cross row (jk=4..22): 20, 57, 147, 357, 839, 1930, 4366, 9746, 21526,
47131, 102433, 221223, 475181, 1015860, 2162748, 4587588, 9699404,
20447317, 42991711 (last 4 new; jk<=18 published).

**Corollary (w=3 winner map, blocks 17..20).** On block
j = [q*_{j-1}, q*_j) the ladder side B(j+2,1) wins below Phi(3) on
[q*_{j-1}, cross(j+2)) and the main diagonal B(2,2) wins on
[cross(j+2), q*_j). w=3 below-Phi(3) winner map now explicit for all
q <= 45088862.

**Structural new facts.**
- **All-jk identity theorem (G1b, new).** The generalized additive
  constants of K8144 hold for ALL (t, jk): num_jk =
  A*P/Q - (jk+3) and Delta_jk = A*P/Q - (jk-3),
  A = C(2t-2,t-2), verified symbolically in (t, jk) via gamma
  algebra — the full raw_S compositions of both families simplify
  to 0 with symbolic jk (L5's Piecewise selects the 0 branch on
  t >= 2, and the domain is t >= jk+1 >= 3). The closed-form raw_S
  is tied to the engine implementation by the G1 integer samples.
  This promotes the K8144 constants (jk=17,18 evidence + this
  kit's jk=19..22) to an all-jk identity theorem, closing the
  "全 jk 代数証明" candidate listed in the K8144 session log.
- K8080 product form for P_jk verified symbolically at jk=19..22,
  including odd n = 17, 21 (first odd-n confirmations; extends the
  product-form evidence band; all-jk statement still open).
- Offset cross(jk) = q*_{jk-2} - 2^(jk-1) now verified for jk = 5..22
  (all checked cases). All-jk statement remains open: K8089 Theorem R
  reduces jk >= 61 to explicit asymptotics; the remaining unproven
  band is 23 <= jk <= 60.
- eps_jk (2^-30 rational bisection): eps_19 = 0.032450, eps_20 =
  0.030502, eps_21 = 0.028774, eps_22 = 0.027230. The monotone
  decrease of eps_jk (K8089 data, jk=4..18) continues through jk=22;
  frac(r_c)+eps < 1 confirmed at jk=19..22.

## Method and proof structure

Identity constants: num = A*P/Q - (jk+3), Delta = A*P/Q - (jk-3);
P monic of degree floor(jk/2)+1; Q_jk = 2^ceil(n/2) (t-1)
prod_{i=1}^{n/2} (2t-2i-1), n = jk-2, LC(Q) = 2^(ceil(n/2)+n/2).
Engine convention (raw_S, B = floor(raw_S/|D|)) as in K8062;
dichotomy: B >= Phi+1 iff num >= 2, B <= Phi-1 iff num <= -1;
for the cross family |Delta| >= 2 on both sides.

Proof per (jk, family), all steps machine-checked (fail-closed gates):
- **G1 identity (symbolic, NEW).** 6 Pascal-type quotient identities
  per jk via gamma-form simplification: L1 C(2t-1,t) = A(2t-1)/(t-1),
  L2 C(2t-1,t-1) = A(2t-1)/(t-1), L3 C(2t-2,t) = A,
  L4 C(2t-2,t-1) = A t/(t-1), L5 C(2t-jk,t) = A ff(t-2,n)/ff(2t-2,n),
  L6 C(2t-jk,t-1) = A t ff(t-1,n)/((t-1) ff(2t-2,n)), each
  `simplify(rewrite(gamma)) == 0` => engine = A*P/Q - c identically
  for all t in the domain. Plus 20 engine integer samples per
  (jk, family) as regression, table checks (monic, degree, LC(Q),
  closed-form Q), published NUM_P_16/CROSS_P_18 regression (K8144),
  and product-form checks.
- **G1b all-jk identity (NEW).** With symbolic jk (n = jk-2
  symbolic), the two full raw_S compositions
  A*R_num - (jk+3) - (raw_S(jk,1) - 2*Phi3) and
  A*R_cross - (jk-3) - (raw_S(jk,1) - raw_S(2,2)) simplify to 0,
  proving num_jk = A*P/Q - (jk+3) and Delta_jk = A*P/Q - (jk-3)
  as identities of the engine definition for EVERY jk (L5's
  piecewise branch t >= 2 covers the domain t >= jk+1 >= 3).
- **G2 Sturm.** P_j has exactly one real root on [jk, oo), inside the
  declared unit interval; P(jk) < 0; monic => P >= 1 at integers
  right of the root, P <= -1 left of it. Regression isolation at the
  published jk=17,18 roots.
- **G3 monotonicity.** N_j := 2t(2t-1)Q - (t-1)(t+1)Q(t+1) is
  root-free positive on [t*,oo) (num) / [tc,oo) (cross) =>
  A(t)/Q(t) strictly increasing past the decisive point (A(t+1)/A(t)
  = 2t(2t-1)/((t-1)(t+1))).
- **G4 magnitude (interval arithmetic).** A(t*)/Q(t*) >= jk+5 and
  A(tc)/Q(tc) >= jk-1 via the all-integer log2 bounds
  log2 A >= 2(t-1)-3-ceil(bl2(t-1)/2) (from C(2m,m) >= 4^m/(2 sqrt m),
  induction step (2m+1)^2-4m(m+1) = 1 verified symbolically, and
  (t-1)/t >= 1/2) and log2 Q <= ceil(n/2)+n/2+(n/2+1) bl2(t). Worst
  margin across the 8 decisive points: ~9.17e6 bits (needed ~5).
- **G5 dichotomy.** Below root: num <= -A/Q - (jk+3) <= -1,
  Delta <= -A/Q - (jk-3) <= -2, automatic. Above root: num >=
  A/Q - (jk+3) >= 2 by G3+G4; same for Delta.

This assembly is complete without any engine evaluation at the
decisive points: the only engine appearances are the raw_S definition
(exact) and the G1 symbolic identity.

## Not run / scope limits (disclosures)

- Engine direct bigint threshold checks at the decisive points are
  NOT run: infeasible in this environment (A(t*_20) = C(2t-2,t-2)-type
  values at t ~ 4.5e7 have ~2.7e7 digits). Replaced by the G1
  symbolic identity + G2/G3/G4/G5 assembly, which is logically
  complete (each step is a machine-checked proof).
- check.py / build.py were not run (no PC access in this session;
  the kit verifier is self-contained: `python
  scripts/verify_row17_20.py` re-derives everything and rewrites
  output/row17_20_verification.json).
- Scope: w=3 only; rows j=17..20 and cross jk=19..22 only. NOT
  claimed: all-jk offset theorem (band 23..60 still open, jk>=61
  reduced by K8089 Theorem R), q*_21+, winner map beyond
  q = 45088862, product form as an all-jk theorem.

## Files

- `scripts/verify_row17_20.py` — self-contained G1-G8 verifier
  (declared values baked in; fails closed).
- `output/row17_20_verification.json` — gate report (fresh run).
- `MANIFEST.sha256` — checksums of the above plus this README.
