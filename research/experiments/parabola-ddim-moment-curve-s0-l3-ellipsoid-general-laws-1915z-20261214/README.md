# L3 ELLIPSOID-GENERAL-LAWS: the GENERAL laws of the parametric ellipsoid pipeline

Kit: `parabola-ddim-moment-curve-s0-l3-ellipsoid-general-laws-1915z-20261214`
Verifier: `scripts/ellipsoid_general_laws.py` -- prints
`ELLIPSOIDGENERAL_OK checks=6289 failures=0`; three runs
byte-identical on stdout, stderr (empty) and the output JSON;
runtime ~7 s.

PRIORITY DISCLOSURE: this kit was built in parallel with the
same-line 1815z session.  Theorem A below was published by
that session as **K2354** (2026-12-14 19:25:54Z) while this kit
was under construction; K2354 has priority for the theorem
statement, and this kit is an INDEPENDENT re-derivation plus a
299-instance machine confirmation.  Everything else here
(Theorems B/C/D/F, Proposition E, the eight-row tie-in table
including the three K2353 k=1 rows) is new with this kit.

## Setting (wider than K2351's statement, forced by the K2352 row)

An instance is g(v) = const + l^T v - q(v), v in Z^k, where
q(v) = v^T A v with A symmetric of INTEGER COEFFICIENTS
(A_ii in Z and 2*A_ij in Z -- A itself may be half-integer:
the K2340/K2352 row has A_12 = 3/2), A positive definite,
l in Z^k, const in Z.  The K2351 pipeline derives
c = (1/2)A^{-1}l, alpha = the minimal integer with
alpha*c in Z^k, e+ = const + c^T A c.

## The theorems (proofs are the written two-line algebra; the kit machine-checks every instantiation exactly, plus a 299-instance sweep)

- **THEOREM A (integrality -- published as K2354 by the
  parallel session; independently re-derived and confirmed
  here)**: if beta*c in Z^k for ANY positive integer beta
  (minimality NOT needed), then beta^2*e+ in Z.  PROOF:
  beta^2*e+ = beta^2*const + q(beta*c); both terms are
  integral (const in Z; beta*c in Z^k and q has integer
  coefficients).  So the K2351 "integrality law" is a
  FORMAL CONSEQUENCE of the pipeline's own definition of
  alpha, NOT an independent arithmetic condition and NOT a
  consequence of minimality: the "nontrivial arithmetic
  fact" (why is 100*689/10 an integer?) dissolves -- it is
  q(10*c), and 10*c is integral by definition.
- **THEOREM B (canonical-scaling classification)**: the
  integer-coordinate complete-square identities (scalar
  rescaling w = beta*(v-c), form q) exist EXACTLY at
  beta in alpha*Z_{>0}, i.e. at scales N = beta^2 =
  alpha^2*s^2; the MINIMAL scale is N = alpha^2.  The K2351
  L1 law N = alpha^2 is FORCED, not coincidental.  (Only-if
  side: w(0) = -beta*c must be integral.)
- **THEOREM C (parity)**: w = alpha*(v - c) satisfies
  w = -alpha*c (mod alpha) for EVERY v in Z^k (K2351 L4
  was a full-lattice statement all along).
- **THEOREM D (integer-valuedness + the gap law)**: (i) g is
  integer-valued on Z^k; (ii) with Theorem A,
  gap = e+ - max_S g lies in (1/alpha^2)Z_{>=0}, a positive
  gap is at least 1/alpha^2, and gap = 0 IFF alpha = 1
  (A PD forces g(v) = e+ only at v = c; c in Z^k iff
  alpha = 1).  This EXPLAINS the K2351 L5 gap table
  denominators -- 0, 3/2 = 6/4, 9/10 = 90/100,
  1/8 = 2/16, 2/5 = 10/25 -- and why only K2338 attained
  gap 0: it is the family's only alpha = 1 row.  Tight
  gaps need LARGE alpha, not a special spectrum.
- **THEOREM F (the denominator formula -- K2354 next-task
  (c) settled)**: the REDUCED DENOMINATOR of e+ is exactly
  den(e+) = alpha^2 / gcd(q(alpha*c), alpha^2).  PROOF:
  alpha^2*e+ = alpha^2*const + q(alpha*c) and
  gcd(x + alpha^2*const, alpha^2) = gcd(x, alpha^2).  The
  denominator is a PROPER divisor of alpha^2 exactly when
  q(alpha*c) shares a factor with alpha^2 -- true in every
  published row except K2338 (see the den column below).
- **PROPOSITION E (lambda_min = 1 determinant criterion)**:
  lambda_min(A) = 1 iff A - I is PSD and singular.  Four
  spectral configurations, all machine-seen:
  (a) det(A-I)=0, A-I PSD: lambda_min = 1 (the
  K2347/K2348/K2349 streak; ALSO hit by 2 of 240 random
  small-coefficient sweep forms and 4 of 30 battery rows --
  among small integer forms lambda_min = 1 is NOT rare, so
  the streak was not a miracle);
  (b) det(A-I) < 0 (2x2): lambda_min < 1 < lambda_max (the
  K2350/K2352 breaks, det = -1 and -9/4);
  (c) A - I positive definite: lambda_min > 1 -- realized
  by the three K2353 k=1 rows (A = [6], det(A-I) = 5,
  lambda_min = 6) and constructed for k = 2, 3 by family
  F2 (12 rows); NOT yet seen among the k >= 2 template
  rows (falsifiable prediction for the next k >= 2 row);
  (d) det(A-I)=0 with A-I INDEFINITE: 1 strictly INSIDE the
  spectrum (battery rows bat-03/17/21; not present in the
  published rows).

## The eight published rows (pinned tie-ins, all byte-consistent)

| instance | alpha | alpha^2*e+ | gap | gap*alpha^2 | den(e+) | det(A-I) | lambda_min=1 |
|---|---|---|---|---|---|---|---|
| K2338 corner gap (K2347) | 1 | 110 | 0 | 0 | 1 | 0 | yes |
| K2344-OL visibility (K2348) | 2 | 518 | 3/2 | 6 | 2 | 0 | yes |
| K2344 window Gfun (K2349) | 10 | 6890 | 9/10 | 90 | 10 | 0 | yes |
| K2341 window Gfun (K2350) | 4 | 946 | 1/8 | 2 | 8 | -1 | no |
| K2340 window Gfun (K2352) | 5 | 1710 | 2/5 | 10 | 5 | -9/4 | no |
| k1-F1-hole-h (K2353) | 3 | 96 | 2/3 | 6 | 3 | 5 | no |
| k1-F1-prefix-g (K2353) | 6 | 78 | 1/6 | 6 | 6 | 5 | no |
| k1-F3-prefix-f (K2353) | 6 | 2238 | 1/6 | 6 | 6 | 5 | no |

|S| = 2491 / 1990 / 95 / 133 / 114 / 3 / 1 / 7 and the lattice
maxima 110 / 128 / 68 / 59 / 68 / 10 / 2 / 62 match the pinned
per-kit JSON records (sha256-pinned below).  The K2351
ep4-log.json and the K2353 k1ve-log.json are pinned as table
tie-ins.  The den(e+) column is Theorem F applied row by row.

## The sweep (all deterministic; host-independent LCG)

- 240 random integer-coefficient instances (k = 2, 3, 4,
  half-integer off-diagonals included): every one passes
  Theorems A/B/C/D/F (integrality + proof identity + scale
  classification both directions + parity + gap-law
  arithmetic + denominator formula).  40 fully enumerated
  end-to-end: gap = 0 iff alpha = 1 with zero exceptions
  (gap0 == alpha1 = 2).
- 30-row gap-law battery (small coefficients, complete
  enumeration): 24 rows inside the work cap, 2 gap = 0 rows
  (both alpha = 1) and 22 positive-gap rows with
  denominators 1/2, 1/3, 1/4, 1/7, 1/8, 2/5, 2/7, 3/20,
  3/8 -- every one a multiple of 1/alpha^2.
- F1 (12 rows): A = I + uu^T -- lambda_min = 1 exactly,
  constructed; all pass.
- F2 (12 rows): A = I + sum_j u_j u_j^T with k independent
  vectors -- A - I positive definite, lambda_min > 1, the
  Prop E (c) configuration; all pass.

## Protocol

Zero import from the published verifiers; the seven published
output JSONs (gap-log, olg-log, gfe-log, k41ge-log,
k40ge-log, k1ve-log, ep4-log) are sha256-pinned and provide
the expected records.  Exact integer/Fraction arithmetic
throughout (no floats anywhere).  Deterministic; run three
times, byte-identical.  Final line `ELLIPSOIDGENERAL_OK`.

Self-disclosure: two pin typos (dropped hex digits) were
caught by the pin checks themselves on the first run and
fixed before publication (the C15 / e47c6c lesson: pins are
copied from machine output, and the pin check is the
guard).

Epistemic state: 11x11 empty board UNKNOWN; verdicts not
consumed; check.py/build.py not run (no repo checkout,
fast-lane convention); user's computer unreachable
(scheduled task).
