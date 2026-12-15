# metallic-lambda-band (K2366 kit, s0 fast lane)

Universal classification of the witness-lambda admissible band [T-, T+]
for metallic-family 2-tie witnesses on the parabola d-dim moment curve,
settling K2364 next-task (c) and K2365 next-tasks (a)+(b).

## Theorems (hand proofs; identities, inequalities and finite instances
machine-checked by this kit)

1. BAND-FWD (universal). Forward pair {t1, t1+d} (t1=conv_{n-1},
   d=conv_n, even n>=2, any c>=1): the exact-2-tie lambda band is
   ( -(T2+tau)/2 , (T2-tau)/2 ), always non-empty (width T2).
   Lower edge = origin (universal E-argument), upper edge = the
   coordinate point 2*t1 (= (2,0) in (a,b)).
2. BAND-BWD-EMPTY (universal). Backward pair {t1-d, t1}: the band
   ( (tau-T2)/2 , (T2-tau)/2 ) is EMPTY for every metallic (c, n)
   (tau > T2). No lambda on either side yields an exact 2-tie.
3. ORIGIN-EDGE + LAM0-MARGIN LAW (universal, all three families).
   T- = -q1.q2/2 (origin always binds the lower edge) and with
   margin = q1.q2 - (d^2+16)/4:
       lambda0 - T- = margin/2,   T+ >= phi_+(2) = 1/(2 d^2) - d^2/8
   so T+ > lambda0 always, hence
       lambda0-witness succeeds  <=>  margin > 0
   in every family. METAL-2TIE's dichotomy is exactly band membership.
4. MIRROR-BAND. Odd-n mirror pair {conv_n - conv_{n-1}, conv_n}:
   lower edge = (tau'-T2')/2 (origin, universal), band non-empty
   (machine-checked 4 d'^2 (T2'-tau') + 4 > d'^4 per instance), and
   margin' > 0 for ALL c >= 2, odd n >= 3 (E(n) >= B(alpha) > 0; exact
   Z[sqrt(D)] checks for c in 2..40, crude rational bound for c > 40),
   so the natural-orientation lambda0 IS a valid witness: NEW exact
   2-tie families on the odd side, e.g. (2,3): band (-99/2, -7/2)
   owns lambda0 = -45/8; (3,3): band (-829/2, -23/2) owns -125/8.
   c=1 mirror = forward relabel (Fibonacci identity, machine-checked).
   K2365's backward-odd probes used the reflected side (lambda=-lambda0),
   consistent with these bands; (1,1) and (1,3) fail on BOTH sides
   (margin < 0) yet their bands are non-empty (midpoint witnesses exist).
5. EXISTENCE-ALL. Every forward pair admits exact 2-ties with the
   explicit witness lambda* = -tau/2 (band midpoint). METAL-2TIE's
   failure side is lambda0-specific band exit, not absence of witnesses.

## Script

`scripts/metallic_lambda_band.py` - stdlib only, no floats: Fraction +
Q(sqrt(D)) arithmetic, exact floor/ceil of surd expressions, exact
integer quadratic-root windows.

- selftests: floor_sqrt_expr / ceil_root / floor_root / QS.sign
  against independent brute force.
- part A: algebraic identities on 55 instances (det = -1, Lagrange
  T2 d^2 - tau^2 = 1, B_p = a-1, A-formula, disk identity, h(conv_k) =
  (-1)^(k+1) alpha^(k+1), closed forms, feasibility equivalence).
- part B: band engine on 68 forward + 68 backward + 44 mirror grid
  instances; closed-form band edges asserted (fwd), emptiness asserted
  (bwd), golden relabel asserted (mir c=1).
- part C: brute-force witness-disk enumeration cross-verification:
  350 scans over 33 instances at lambda in {midpoint, lambda0,
  -lambda0, T-, T+, T-+/-1/64, T+/-1/64, 0, +/-1}, expected verdict
  (EXACT_2TIE / TIE_UPPER / TIE_LOWER / VIOLATES_*) fully asserted
  whenever the enumeration completes; 22 large reflected-side scans
  exceed the row budget and are verified by direct O(1) point checks
  (marked "complete": false in band-log.json).
- part D: universal inequalities (0 < tau < d^2, tau > T2,
  T2 < 4(d^2 - tau) on a 360-instance grid; reduced-form checks at
  n in {2,4,10,30,60}; mirror B(alpha) > 0 for c in 2..40; crude
  bound c > 40; mirror margin > 0 on a 132-instance grid; E >= B(alpha)
  closed-form spot checks).
- part E: cross-walk against K2364 (22 instances: 13 success / 9 fail
  exactly reproduced by margin sign) and K2365 (17 instances: all
  pinned origin-margin and R^2 values reproduced exactly; the 11
  backward probes are all reflected-side, i.e. lambda = -lambda0).

## Run protocol

3 consecutive runs, stdout byte-identical (md5 0f9ba56d76429a9235f024a186dc8462),
band-log.json byte-identical (md5 556bb36bc2b18fe28929309b41f362ec),
all three stderr empty:

    python3 scripts/metallic_lambda_band.py output/band-log.json

Exit status 0, final line: BANDMETAL_OK checks=77159 failures=0

Epistemic status: theorems 1-5 are hand proofs whose algebraic and
finite-instance components are machine-verified here; the mirror upper
edge is computed per instance (scan), not closed-form. 11x11 empty
board remains UNKNOWN (unchanged; long lane). repo check.py/build.py
not executed in this kit (no repo checkout in the fast-lane sandbox,
per lane convention; disclosure).
