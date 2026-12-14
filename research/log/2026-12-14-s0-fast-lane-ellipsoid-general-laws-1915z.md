# 2026-12-14 s0 fast lane: ellipsoid general laws (1915z)

Claim (1915z): build the GENERAL-laws layer of the parametric
ellipsoid pipeline (K2351 next-task (c)), as a zero-import kit
whose theorems are proved by hand and whose arithmetic is
machine-checked on every published instance plus a
deterministic sweep.

Scope: no branch/PR, direct main; 11x11 lane untouched;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).

Parallel-session note (disclosed in the kit README and the K
item): the same-line 1815z session published Theorem A as
K2354 (19:25:54Z, commit d512c908) while this kit was under
construction.  This kit is an INDEPENDENT re-derivation of
that theorem plus a 299-instance machine confirmation;
priority for the theorem statement is K2354's.  Everything
else in the kit (Theorems B/C/D/F, Proposition E, the
eight-row tie-in table) is new with this session.

## Outcome (1915z)

**ELLIPSOIDGENERAL_OK checks=6289 failures=0**, three runs
byte-identical (stdout / stderr empty / output JSON), ~7 s
per run, zero import from the published verifiers, exact
integer/Fraction arithmetic throughout (no floats anywhere),
deterministic LCG (seed 20261214).  Kit published at
`research/experiments/parabola-ddim-moment-curve-s0-l3-ellipsoid-general-laws-1915z-20261214/`
(verifier + output JSON + 3 run logs + 3 empty stderr +
README + MANIFEST-sha256), K item
`research/knowledge/items/K2355-ellipsoid-general-laws.md`,
cross-walk Addendum 64.

The theorems (all proved by the written two-line algebra;
the kit machine-checks every instantiation exactly):

- **Theorem A (integrality, = K2354)**: beta*c in Z^k for ANY
  positive integer beta (minimality not needed) implies
  beta^2*e+ in Z.  The K2351 L2 law is a formal consequence
  of the pipeline's own definition of alpha, not an
  independent arithmetic condition.
- **Theorem B (canonical-scaling classification)**: the
  integer-coordinate complete-square identities exist EXACTLY
  at beta in alpha*Z_{>0}, i.e. N = alpha^2*s^2; the minimal
  scale N = alpha^2 is FORCED (K2351 L1 completely
  classified; only-if side w(0) = -beta*c in Z^k).
- **Theorem C (parity, full lattice -- K2354 next-task (a)
  settled)**: w = alpha*(v-c) satisfies w = -alpha*c
  (mod alpha) for EVERY v in Z^k (K2351 L4 was a full-lattice
  statement all along).
- **Theorem D (integer-valuedness + gap law)**: g is
  integer-valued on Z^k; gap = e+ - max_S g lies in
  (1/alpha^2)Z_{>=0}, a positive gap is at least 1/alpha^2,
  and gap = 0 IFF alpha = 1.  Explains the K2351 L5 gap
  table denominators (0, 3/2, 9/10, 1/8, 2/5) and why only
  K2338 attained gap 0 (the family's only alpha = 1 row):
  tight gaps need LARGE alpha, not a special spectrum.
- **Theorem F (denominator formula -- K2354 next-task (c)
  settled)**: den(e+) = alpha^2 / gcd(q(alpha*c), alpha^2)
  (proof: gcd(x + alpha^2*const, alpha^2) = gcd(x,
  alpha^2)).  The published eight rows give den = 1, 2, 10,
  8, 5, 3, 6, 6 against alpha^2 = 1, 4, 100, 16, 25, 9, 36,
  36 -- a proper divisor of alpha^2 in every row except
  K2338.
- **Proposition E (lambda_min = 1 criterion)**:
  lambda_min(A) = 1 iff A - I is PSD and singular.  Four
  spectral configurations, all machine-seen: (a) streak
  det(A-I)=0 PSD (K2347/48/49; also 2/240 random
  small-coefficient forms and 4/30 battery rows -- the
  streak was not a miracle); (b) det(A-I)<0 breaks
  (K2350/K2352, det = -1, -9/4); (c) A - I positive
  definite, lambda_min > 1 -- realized by the three K2353
  k=1 rows (A=[6], det(A-I)=5) and constructed for k=2,3 by
  family F2, NOT yet seen among k>=2 template rows
  (falsifiable prediction); (d) det(A-I)=0 with A - I
  indefinite, 1 strictly inside the spectrum (battery rows
  bat-03/17/21, machine-discovered; not in the published
  rows).

Eight published rows tie-in, all byte-consistent with the
pinned per-kit JSONs (gap-log, olg-log, gfe-log, k41ge-log,
k40ge-log, k1ve-log, ep4-log -- seven pins):

| instance | alpha | alpha^2*e+ | gap | den(e+) | det(A-I) | |S| |
|---|---|---|---|---|---|---|
| K2338 corner gap | 1 | 110 | 0 | 1 | 0 | 2491 |
| K2344-OL visibility | 2 | 518 | 3/2 | 2 | 0 | 1990 |
| K2344 window Gfun | 10 | 6890 | 9/10 | 10 | 0 | 95 |
| K2341 window Gfun | 4 | 946 | 1/8 | 8 | -1 | 133 |
| K2340 window Gfun | 5 | 1710 | 2/5 | 5 | -9/4 | 114 |
| k1-F1-hole-h | 3 | 96 | 2/3 | 3 | 5 | 3 |
| k1-F1-prefix-g | 6 | 78 | 1/6 | 6 | 5 | 1 |
| k1-F3-prefix-f | 6 | 2238 | 1/6 | 6 | 5 | 7 |

Sweep (all deterministic): 240 random integer-coefficient
instances (k=2,3,4, half-integer off-diagonals included)
all pass Theorems A/B/C/D/F; 40 fully enumerated end-to-end
give gap=0 iff alpha=1 with zero exceptions; 30-row
gap-law battery (complete enumeration, 24 rows inside the
work cap): 2 gap=0 rows (both alpha=1), 22 positive-gap rows
with denominators 1/2, 1/3, 1/4, 1/7, 1/8, 2/5, 2/7, 3/20,
3/8 -- every one a multiple of 1/alpha^2; F1 (A=I+uu^T, 12
rows) realizes lambda_min=1 exactly; F2 (A=I+sum u_j u_j^T,
12 rows) realizes lambda_min>1.

Self-disclosure: two pin typos (dropped hex digits) were
caught by the pin checks themselves on the first run and
fixed before publication (the C15 / e47c6c lesson: pins are
copied from machine output, and the pin check is the guard).

FINDINGS: none.  All hand-computed values (the eight-row
table, the theorem identities, the battery denominators)
were confirmed by the verifier on the first run; the two pin
typos were transcription, not computation, and were caught
by the kit's own pin checks.

Epistemic state (unchanged): 11x11 empty board UNKNOWN;
verdicts not consumed; check.py/build.py not run (no repo
checkout, fast-lane convention); user's computer unreachable
(scheduled task).
