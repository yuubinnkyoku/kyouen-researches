Session 0930z (2026-12-14), fast lane (s0).  Direct continuation of
the 0846z kit's posed next task: the R6 residual schemas DX/Ds
were COMPUTED observations there (census biconditional only);
this kit proves BOTH universally.  THEOREM DX and THEOREM Ds:
explicit monotone grammars, symbolic step lemmas on multivariate
polynomial endpoints (the published pair_push_family.py
machinery), assembly seams as polynomial identities, global
domain implications, exact Faulhaber inc identities, and the
census biconditional re-run over the FULL natural domain (which
is strictly larger than the R6 grid).  l3_dx.py, 60 checks, two
runs byte-identical.

## THEOREM DX (PROVED, universal)

For all integers p >= 2, w >= 1, q >= 0, on the diagonal

    m = 3q + w(p+2) + 3        (published parametrization:
                               A = -(p+1), t = w+q-2,
                               m = 3t - w*A + 9 - 2w)

the word

    (0,0), (0,1)^p, [(1,1), (1,2)^p]^(w-1), (1,1), (1,2),
    [(2,2), (2,3)]^q

is a legal push sequence from W(m) (every step legal, every
intermediate a valid state, every step inc = 2(y-x)+2 >= 4),
ending exactly at

    DX(w,p,q)(m) = [-(p+1), w-p-2] u [w-2, w+q-2] u [w+q+2, 4m]

with total

    inc(DX) = m^2 + G3(w-p-2) - G3(-p-2) + G3(w+q-2)
              - G3(w-3) - G3(w+q+1)
            = m^2 + G3(A+w-1) - G3(A-1) + G3(t) - G3(t+3)
              - G3(w-3)        (identical polynomial; G3 =
    Faulhaber sum of squares).  Every step inc >= 4, so Theorem
    VIS (K2310) applies: r = inc, visible members are exactly
    {inc <= 20m}.

Intermediate forms (symbolic; slot variables m, r=p, d=c or w,
s = loop counter):

    seed   S(s)  = [-(s+1), -(s+1)] | [1, m-2-s] | [m-s, 4m]
                  (s = 0..p-1);  Seed(p) = B_1
    B_c    = [-(p+1), c-p-2] | [c, m-2-p-(c-1)(p+1)]
             | [m-p-(c-1)(p+1), 4m]              (c = 1..w)
    C_c    = [-(p+1), c-p-2] | {c-1} | [c+1, m-3-p-(c-1)(p+1)]
             | [m-1-p-(c-1)(p+1), 4m]             (after (1,1))
    mid(b) = [-(p+1), c-p-2] | {c-b} | [c+1, m-2-p-(c-1)(p+1)-b]
             | [m-p-(c-1)(p+1)-b, 4m]             (b = 1..p)
    G_rho  = [-(p+1), w-p-2] | [w-2, w+rho-3]
             | [w+rho, m-w(p+1)-3-2(rho-1)]
             | [m-w(p+1)-1-2(rho-1), 4m]          (rho = 1..q)

The final (1,2) at c=w splits by q: for q >= 1 it is the m-free
C12mid step at b=1 (domain m >= pw+2w+4, implied by the diagonal
with q >= 1); for q = 0 it is the DIAGONAL step DX/F12q0 (block
[w+1,w+1] vanishes).  Likewise the last (2,3) at rho=q is the
DIAGONAL step DX/P23last (both the middle singleton [w+q+1,w+q+1]
and the moving singleton vanish); P23mid covers rho <= q-1 only.
This q-split is exactly why the diagonal is forced at the two
seam points, and the case analysis is complete (G5 handles q >= 1,
F12q0 handles q = 0; G7's shift rho := q-1-rho' forces rho <= q-1).

## THEOREM Ds (PROVED, universal)

For all t >= 0, m = 3t + 5, the word

    (0,0), (0,1), [(1,1), (1,2)]^t, (1,1)

is legal from W(m), ends exactly at

    Ds(t)(m) = [-2, t-2] u [t, t] u [t+3, 4m]

with total

    inc(Ds) = m^2 + G3(t-2) - G3(t+2) + t^2 + 5
            = 6t^2 + 26t + 24      on the diagonal (exact).

(R6 had t >= 2; t = 0 and t = 1 are included here and check.)

Intermediate forms:

    E_c = [-2, c-2] | [c+1, m-3-2c] | [m-1-2c, 4m]  (c = 0..t)
    (the final (1,1) is the DIAGONAL step Ds/F11: block
    [t+1, t+2] vanishes).

## Proof architecture (l3_dx.py)

- T1 step lemmas (validity + apply-exactness + inc >= 4, on
  affine/polynomial endpoints with the corner-substitution
  Oracle): DX/S0, DX/Smid, DX/C11, DX/C12mid, DX/C12end,
  DX/F12q0, DX/P22, DX/P23mid, DX/P23last; Ds/S0, Ds/Smid,
  Ds/C11, Ds/C12, Ds/F11.  Minimum diagonal inc margin: exactly 4
  at DX/P22 and Ds/F11, 6 elsewhere on the critical path.
- T1b assembly seams: 13 (DX) + 5 (Ds) polynomial EQUALITIES
  chaining every lemma's post to the next lemma's pre (including
  the two diagonal seams via m-substitution and the loop seams
  via s := s+1).  The chain closes: W -> ... -> DX / Ds exactly.
- T2 global implications: DX/G0-G7, Ds/G0-G3 -- the diagonal
  m = dia(w,p,q) implies every per-step domain for every loop
  iteration (counter shifts to the nonnegative orthant; the pair
  shifts rho := q-rho' and rho := q-1-rho' use the free m slot,
  STK convention).
- T3 inc identities: norm(DX) - norm(W) and norm(Ds) - norm(W)
  as exact polynomial identities in (m,p,w,q) / (m,t), both
  published forms verified identical; diagonal inc >= 4.
- T5 census biconditional over the FULL natural domain
  (p >= 2, w >= 1, q >= 0, t >= 0; m in [1,110], cap 20m):
  DX 5,016 points, 0 failures; Ds 36 points, 0 failures.
  (R6's grid was w <= 8, A >= -12: 1,881 + 34.  The natural
  domain is strictly larger and still biconditional-clean.)
- T6 residue coverage: DX covers 28/67 of the L3 uncovered
  residue, Ds 6/67, disjoint, total 34/67 -- matching R6's
  computed 28+6.  L3 total coverage is now 140/173; remaining 33
  = 16 sporadic (m <= 4) + 17 unclassified (11 Type A singles +
  6 Type B), all confirmed NOT of DX/Ds shape.
- T4 concrete replay: 108 DX + 14 Ds points (grid + all census
  members), 0 bad.
- T7 large replay beyond the census window: 14 DX points up to
  m = 1,122 (e.g. w=200,p=2,q=5; w=2,p=200,q=5; w=13,p=61,q=100)
  + 4 Ds points up to m = 1,004, replay + closed-form inc exact,
  0 bad.  (Universality is carried by the symbolic proof; T7 is
  the independent numerical cross-check far outside the BFS
  window.)

## Machine checks

l3_dx.py: 60 checks.  Two runs byte-identical (dx-run1.log ==
dx-run2.log); writes output/dx-log.json (full check log, member
counts, per-w residue coverage).  Reproduce: python3
scripts/l3_dx.py (prints DXDS_OK checks=60).

Pins: q20_extract.py (de8329e2...), pair_push_family.py
(f2cee9c7...), anchor_ladders.py (1ade95ab...),
family_visibility.py (7dd6ffac...), l3_cover.py (b007d23e...),
l3_stk.py (b963b526...), l3_resid.py (c09e250a...) -- all
byte-exact against the published 0846z kit MANIFEST.

## Residue schemas for the 17 unclassified (COMPUTED, l3_dxe.py)

All 17 previously unclassified residue states (11 Type A + 6
Type B) fit FOUR parametric schemas, each verified by the census
biconditional over COMPLETE parameter domains (m in [1,110],
cap 20m; l3_dxe.py, 10 checks, two runs byte-identical):

    DZ(w,p,q), q in {0,1}:
        [-(p+1), w-p-2] u {w-1} u [w+q+1, 4m],
        m = 3q + w(p+2) - 1
        (DX's shape with b2 one to the right, gap E=3)
        366 valid, 23 visible, 0 failures; residue: 4
    TB1(w,p), w >= 4:
        [-(p+1), w-p-3] u [w, 4m-1] u {4m+1},
        m = 3(w+p+1) - 10
        630 valid, 4 visible, 0 failures; residue: 4
    TB2(B), B >= 0:
        [-1, B] u [B+3, 4m-1] u {4m+2},
        m = 2B + 2
        55 valid, 4 visible, 0 failures; residue: 2
    G4(A,w,t,E), E in {5,6}, w >= 2 or A >= -4:
        [A, A+w-1] u [w+2-E, t] u [t+E, 4m],
        m = 4t - 2A + w + 5E - 17
        4301 valid, 9 visible, 0 failures; residue: 7

Falsification record (the domain restrictions are FORCED, same
failure mode as the F1b erratum): DXE without q <= 1 has 62
biconditional failures, all with q >= 2 (q=2:20, 3:16, 4:12,
5:8, 6:4, 7:2); TB1 without w >= 4 has 3 failures, all w <= 3;
G4 outside its domain (w=1 with A <= -5) has 10 failures, all
in that degenerate column; G4 with E in {3,4} has 62 failures
(those columns belong to the DX/DX3 diagonals), E in {7,8} has
1.  Each of the 17 states has a UNIQUE fit (R7).

STATUS: computed observation.  NO universal claim.  Grammars +
symbolic proofs (the K2318 template) are the posed next task;
the zero-failure biconditional over complete domains is the
evidence that the four schemas are real constructions.  With
this, the 67-state residue is fully accounted for: 34 DX/Ds
(proved), 17 schema-fitted (computed), 16 sporadic (m <= 4).

## Epistemic status

THEOREM DX and THEOREM Ds (forms, grammars, reachability,
intermediate forms, inc identities, VIS consumption): PROVED
universal (symbolic, exact arithmetic; Fractions throughout).
The R6 "computed observation" status of DX/Ds is thereby
upgraded to theorem.  Coverage 140/173 and the residue structure:
COMPUTED on [1,110] (cap 20m).  The DZ/TB1/TB2/G4 residue
schemas: COMPUTED (census biconditional over complete domains,
zero failures; no universal claim); the 17 unclassified residue
states are thereby schema-fitted.  16 sporadics (m <= 4): OPEN.
The 11x11 empty board: UNKNOWN,
untouched.  Verdicts: not consumed.  check.py/build.py not run
(no repo checkout, fast-lane convention, disclosed); user's
computer unreachable (scheduled task).
