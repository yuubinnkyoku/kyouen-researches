Session start: main at 304bfc16 (parabola n=37/78/86/87 records,
01:40z).  Scope: K2364 next-task (c) + K2365 next-tasks (a)(b) --
universal classification of the witness-lambda admissible band for
metallic 2-tie families; fast lane; no branch/PR, direct main; 11x11
lane untouched; user's computer unreachable (scheduled task).

## Main results (all machine-verified, 3 runs byte-identical)

Kit: research/experiments/parabola-ddim-moment-curve-s0-l5-metallic-
lambda-band-0144z-20261215/ (verifier metallic_lambda_band.py, stdlib
only, no floats: Fraction + Q(sqrt(D)), exact surd floors, exact
integer quadratic-root windows; selftests against independent brute
force; 77,159 checks, 0 failures, ~21 s/run, stderr empty).

1. **BAND-FWD (hand proof; identities + finite instances
   machine-checked)**: the exact-2-tie lambda band of the forward
   pair {t1, t1+d} is (-(T2+tau)/2, (T2-tau)/2), always non-empty
   (width T2). Lower edge = origin (universal E-argument), upper
   edge = the coordinate point 2*t1 = (2,0). At the edges: 3-ties
   {t1,t2,origin} and {t1,t2,2t1}. K2364 next-task (c) settled for
   the forward side; K2365 next-task (b) settled (lambda_0
   optimality is now exact: lambda_0 sits margin/2 above the lower
   edge, never above the upper edge).

2. **BAND-BWD-EMPTY (hand proof; K2365 next-task (a) settled)**:
   the backward pair {t1-d, t1} has band ((tau-T2)/2, (T2-tau)/2),
   which is EMPTY for every metallic (c, n) because tau > T2
   universally (reduced form (1-alpha) - alpha^{4n}(1+alpha) > 0,
   machine-checked at n in {2,4,10,30,60} plus a 360-instance
   direct grid with 0 < tau < d^2 and T2 < 4(d^2-tau)). No lambda
   on either side yields an exact 2-tie: the 11 K2365 backward
   probe failures are instances of a universal impossibility, not
   lambda_0-specific.

3. **ORIGIN-EDGE + LAM0-MARGIN LAW (hand proof, all three
   families)**: in every family the lower edge is T_- = -q1.q2/2
   (the origin always binds it), and with margin = q1.q2 -
   (d^2+16)/4: lambda_0 - T_- = margin/2 and T_+ >= phi_+(2) =
   1/(2 d^2) - d^2/8 > lambda_0 always. Hence the lambda_0-witness
   succeeds iff margin > 0, in every family; METAL-2TIE's dichotomy
   is exactly band membership. All 17 pinned K2365 origin margins
   and R^2 values reproduce byte-equal; the 11 backward probes are
   all reflected-side (lambda = -lambda_0), consistent with their
   bands; no K2365 erratum needed.

4. **MIRROR-BAND (hand proof for the lower edge, non-emptiness and
   margin positivity; upper edge computed per instance)**: the
   odd-n mirror pair {conv_n - conv_{n-1}, conv_n} has band with
   lower edge (tau'-T2')/2 (origin, universal), non-empty
   (4 d'^2 (T2'-tau') + 4 > d'^4 machine-checked per instance),
   and margin' > 0 for ALL c >= 2, odd n >= 3 (E(n) >= B(alpha) >
   0, exact Z[sqrt(D)] checks for c in 2..40, crude rational bound
   for c > 40). So the natural-orientation lambda_0 IS a valid
   witness: NEW exact 2-tie families on the odd side, e.g. (2,3):
   band (-99/2, -7/2) owns lambda_0 = -45/8; (3,3): band
   (-829/2, -23/2) owns -125/8. c=1 mirror = forward relabel
   (Fibonacci identity, machine-checked). (1,1) and (1,3) fail on
   both sides (margin < 0) yet their bands are non-empty (midpoint
   witnesses exist) -- EXISTENCE-ALL: every forward and mirror
   pair admits exact 2-ties at the band midpoint lambda* = -tau/2
   (forward) / (tau'-T2')/2-to-T_+ midpoint (mirror); only the
   backward family is universally witness-free.

5. **Computed cross-verification (part C)**: 350 brute-force
   witness-disk enumerations over 33 instances at lambda in
   {midpoint, lambda_0, -lambda_0, T_-, T_+, T_- +/- 1/64,
   T_+ +/- 1/64, 0, +/-1}: expected verdicts fully asserted
   wherever the enumeration completes (EXACT_2TIE 101, TIE_UPPER
   33, TIE_LOWER 33, VIOLATES_* 183); 22 large reflected-side
   scans exceed the row budget and fall back to direct O(1)
   violator checks (marked complete: false in band-log.json).
   Empirical note: at the lower edge of the EMPTY backward band,
   additional tie points with phi(p) = T_- can occur (e.g. bwd
   (1,2), lambda = 1/2: 4-tie {(1,0),(1,-1), origin, (3,-1)});
   the theorem's claim (>= 3 ties, hence not a 2-tie) is unaffected.

6. **Status**: K2366 published by this session (hand components +
   machine verification). BANDMETAL_OK checks = 77159 failures =
   0, 3 runs byte-identical (logs and JSON sha256-identical),
   ~21 s/run, stderr empty, float-free. Three development bugs
   disclosed and fixed before publication: (i) the Q(sqrt(D))
   rational enclosure returned the two-conjugate interval, making
   the cap-scan lower bound 5 orders too loose (152k wasted
   iterations per scan; fixed with sign-aware tight enclosures),
   (ii) a wrong bracket assertion in the floor_sqrt_expr selftest
   (correct floor inequalities are r <= x < r+1), (iii) an
   over-strong expected tie set at the empty-band lower edge
   (extra ties are possible and allowed; the scan was correct).
   11x11 empty board UNKNOWN (unchanged); verdicts not consumed;
   check.py/build.py not run (no repo checkout, fast-lane
   convention, disclosed); no PC access (scheduled task run).
   Next tasks: (a) closed form for the mirror upper edge T_+
   (currently scanned per instance), (b) remaining K2365 (c) scope
   (non-consecutive convergent pairs), (c) generalization range of
   the T_- = -q1.q2/2 and LAM0-MARGIN laws beyond metallic alpha,
   (d) 11x11 long-lane implementation of the F(a,b) certificate
   (unchanged from K2364; the band-edge O(1) membership test
   added by this session has the same implementation value).
   Long-lane connection: the band edges give an O(1) pruning
   certificate for arbitrary candidate pairs and witness positions
   in (a,b) coordinates, same domain-independence class as the
   K2364 theorem-A certificate.

7. **Cross-references**: session log 0144z (this file); K2366 /
   K2365 / K2364 / K2363 / K2362; kit parabola-ddim-moment-curve-
   s0-l5-metallic-lambda-band-0144z-20261215 (MANIFEST-sha256,
   band-log.json).
