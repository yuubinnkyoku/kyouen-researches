# 2027-01-01 2130z fast lane: caps m4 T27-EXACT (K8481)

First deliverable of the 2130z fast-lane session.  Extends the
t=0 column chain to k = 27, the FIRST EVER SIX-row exception
band (w(27) = 6, exactly as the K8478 k=27 peek pinned in
advance), proves the a=k+6 negative exception row universally
for the FIRST TIME EVER (a=33; a=k+6 was clean for every
k <= 26), and - via the NEW k=29..32 census peeks - records the
five-consecutive six-row run k=27..31, the FIRST EVER FOUR-row
depth-2 block at k=31, and the FIRST EVER SEVEN-row band w(32)=7
(finite observations, T28..T32 candidates).

## Work

1. builder_t27.py: an independent table generator whose FIRST
   job was to re-derive every published T26 table from first
   principles and match the published K8478 verifier exactly
   (VALIDATE_T26_ALL_MATCH, all of Q5C..Q26C, C26, C26_TAY28,
   EXC2626, P, S, E84, S_TAY84, E_TAY84, D26_a x 57 + shifts,
   B26_COEFF, plus the k=27/k=28 peek pins 15+16 points).
   Representation lesson re-confirmed: K8478's table rows are
   zero-padded for Q14C..Q26C and trimmed for Q5C..Q13C, so
   byte-compare needs two-sided trailing-zero normalization.
2. THRESHOLD machine confirmation: the exact rational check
   (27/26)^(A-1) <= 27 < (27/26)^A gives a0(27) = 88 (TWENTIETH
   predictive consumption of K8422 THRESH-FLIP; bases
   8/10/.../84/88 = a0(5..27)); N = 61, minimality
   machine-checked (at base 87 the E87_i Taylor certificate
   has 2 negative entries, both on row i = 26).
3. All T27 objects generated and pre-checked: Q27C (27
   v-coefficient polynomials in a; Q-LEAD 3*27^27*(a-5)
   confirmed), C27, C27_TAY29 (all >= 0, const > 0,
   per-coefficient minimal bases {6,13,20,22,24,25,26,27,28,29},
   uniform base 29 = k+2 dominates), EXC2728 (exception (28,27),
   s_min = 26), P27/S27 (R27/R26p s-decomposition), E88/S_TAY88/
   E_TAY88 (all positive at a=88), D27 slices a=28..87 (60
   slices, shifts 28,29,30->3 / 31,32,33->2 / 34..54->1 /
   55..81->2 / 82..87->3, all positive - a=82..87 are the FIRST
   EVER SIX band-2 slices below the base; k=26 had five, k=25
   three, k=24 two, k=23 one), B27_COEFF (first bracket
   containing d_25, re-tie a >= 31 per K8477's a=26..30
   exception rows), M27 drift a=27..87 = 1,1,...,62,110,452 with
   the [200,700] probe window DIRTY for every a in [80,87] -
   the OPPOSITE of M26's clean window (a=83 opened late at
   v=1986); M27 returns to the t20..t25 qualitative behavior.
4. k=29..32 peek pins (NEW, computed in this kit for the first
   time with exact values, finite observations): w(29) = 6
   (THIRD EVER six-row band, a=k+6 NEG third time), w(30) = 6
   (FOURTH, a=k+6 NEG fourth time), w(31) = 6 (FIFTH, and the
   depth-2 block grows to FOUR rows a=32..35 for the FIRST
   TIME), w(32) = 7 (THE FIRST EVER SEVEN-row band, a=33..39,
   the a=k+7 row negative for the FIRST TIME).  16 exact values
   each, pinned into kit G5.  All four match BOTH bandlaws
   laws: bandwidth w(k) = floor(3(k-1)/13) gives 6, 6, 6, 7
   and the {1,2} wave law depth2(k) = floor((7k-25)/47) gives
   3, 3, 4, 4.  T28-EXACT will need SIX exception rows a=29..34
   (same shape); T31-EXACT will be the first kit needing a
   FOUR-row depth-2 block; T32-EXACT the first needing a
   SEVEN-row exception band.
5. assemble.py: assembles verify_t27exact.py from (a) the
   engine + Q2..Q26 sections of the published K8478 verifier
   verbatim (blob SHA cbcee4b9...), (b) the new Q27 section,
   TT-POS-T27 objects, G27-POS objects, D27 smalls, and (c) the
   8-gate harness with all grids recomputed from the new degrees
   (deg_a <= 27 -> 28-point a-grids) per the K8474 G4-fix
   lesson.  1,160,994 bytes.
6. TAMPER-HOOK INCIDENT (caught by the kit's own battery,
   fixed before publication): the K8478 verbatim engine's
   tamper hook only covers t == 26 ("engine-t26"), so the
   first assembled verifier left the engine-t27 tamper
   UNDETECTED (9/10 fail-closed).  The hook was extended to
   t == 27 in the assembly and the full battery re-run: 10/10
   fail-closed.  Recorded in the kit README provenance note.
7. K8478 G4(4) GRID DEFECT discovered (verification gap, NO
   mathematical impact, same kind as the K8474 G4 fix commit
   70516780): the published K8478 kit's G4(4) grid uses
   range(84,110) = 26 points for the s^0 row whose true deg_a
   is 26 (27 coefficients), so its "27x26 complete" claim is
   one point short of complete.  The T27 kit's corresponding
   grid uses 28 points (range(88,116)).  Erratum noted in the
   kit README; a repair commit for the K8478 kit is queued as
   a separate deliverable.
8. Verification: 8 gates ALL PASS - 220,363 checks, ~77 s
   (G1-REG 21475, G2-BAND 3465, G3-TTPOS 6435, G4-OUT 147536,
   G5-CENSUS 887, G5X-EXT 9060, G6-SMALL 8340, G7-DKX 23165),
   deterministic (md5 3894ece249f4295a00954bc31c77541b, re-run
   identical).  Tamper 10/10 fail-closed (band, q27lead,
   p0lead, tay-e, tay-s, engine-t27, d2728, e88id, b27coeff,
   c27tt).  The docstring's ungated finite observation
   (T-FACTOR t=27 fails for all a in {2..26}) was separately
   confirmed: 25/25 rows; T-FACTOR t=27 holds for all a >= 27
   (machine-complete in G1, including the t=a borderline
   a=27).
9. Pre-push re-probe of latest main before this commit (head
   fcca1627, 21:54:58Z); K8481 free; no t27exact kit exists;
   K8479/K8480 taken by the 2030z lane.  Published as one
   commit: kit (README, scripts/verify_t27exact.py 1,160,994 B,
   output json, MANIFEST.sha256) + K8481 item + this log.

## Notes

- The k=29..32 census pins are clearly separated from the
  universal theorem (finite observations, no universal claim).
- The engine-t27 tamper incident is the second time the
  tamper battery caught a real assembly gap before
  publication (the first was the K8478 builder's interp_poly
  Newton-denominator bug caught by VALIDATE_T25_ALL_MATCH).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).
