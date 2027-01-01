# 2027-01-01 1830z fast lane: caps m4 T25-EXACT (K8477)

Fifth deliverable of the 1830z fast-lane session (first: T21-EXACT
independent-assembly xcheck, commit 3e4a503d; second: T22-EXACT kit +
G4 grid fix, commits 59fc260d / 70516780; third: T23-EXACT kit,
commit 248b6885; fourth: T24-EXACT kit, commit 4d578c41; see
log-2027-01-01-1830z-fast-lane-caps-m4-t24exact.md).  Extends the
t=0 column chain to k = 25, the THIRD EVER FIVE-row exception band,
and proves the a=k+3 two-negative row shape for the SECOND time.

## Work

1. builder_t25.py: an independent table generator whose FIRST job
   was to re-derive every published T24 table from first principles
   and match the published K8476 verifier exactly
   (VALIDATE_T24_ALL_MATCH, all of Q24C, C24, C24_TAY26, EXC2424,
   P, S, E75, S_TAY75, E_TAY75, D24_a x 50 + shifts, B24_COEFF).
   Clean pass on the first run (no transcription bug this time -
   the interp_poly denominator fix from the T24 session held).
2. gen_t25.py -> t25_tables.json: all T25 objects generated and
   pre-checked: a0(25) = 79 exact (THRESH-FLIP 18th consumption),
   N = 54 minimal (E78_TAY78 has 2 negative coefficients on row
   i=24), Q25C (25 v-coefficient polynomials in a, verified
   a=26..51, v=0..24; Q-LEAD 3*25^25*(a-5) confirmed), C25, C25_TAY27
   (all >= 0, const > 0, per-coefficient minimal bases
   {6,12,19,21,23,24,25,26,27}, uniform base 27 = k+2 dominates),
   EXC2525 (exception (26,25), s_min = 24, identity w=0..26), P/S
   (R25/R24p s-decomposition, identity a=6..31), E79/S_TAY79/
   E_TAY79 (all positive at a=79), D25 slices a=26..78 (53 slices,
   shifts 26,27,28->3 / 29,30->2 / 31..50->1 / 51..75->2 /
   76,77,78->3, all positive - a=76,77,78 are the FIRST EVER THREE
   band-2 slices below the base; k=24 had two, k=23 one), B25_COEFF
   (first bracket containing d_23), M25 drift a=25..78 =
   1,1,...,69,153 with a=78 NOT closing in-window (v=200..700
   negative - the ENTIRE probed window, machine-checked).
3. T24 counting erratum (found while writing the T25 docstring):
   the published T24 docstring sections (4)/(vii) label k=24's
   a=27 as "the SECOND EVER a=k+3 two-negative row"; a=27 is in
   fact the FIRST EVER (the K8475 kit log correctly says "for the
   FIRST time" - no k < 24 has a depth-2 a=k+3 row, per the
   bandlaws depth2 law).  The SECOND EVER is k=25's a=28, PROVED
   here.  The K8476 item title had the same mislabel; it is
   corrected in the follow-up erratum commit of this session
   (d26e19fb, earlier, fixed only the EXC2424 table name).  No mathematical content of T24-EXACT is
   affected - only the ordinal label.  The erratum is recorded
   explicitly in the T25 docstring, README and K8477 item.
4. k=26 peek (NEW DISCOVERY, finite observation): w(26) = 5
   again - the FOURTH five-row band, same row shape as k=24 and
   k=25; the depth-2 block a=k+1..a=k+3 all have TWO negative
   points (a=k+3 two-negative for the THIRD time), a=k+4 single
   negative, a=k+5 negative for the FOURTH time, a=k+6 clean.
   Shape: a=27 {1,2}, a=28 {1,2}, a=29 {1,2}, a=30 {1}, a=31 {1},
   a=32 clean.  Matches BOTH bandlaws laws: bandwidth
   w(26) = floor(75/13) = 5 AND {1,2} wave law
   depth2(26) = floor((7*26-25)/47) = floor(157/47) = 3
   (K8437/K8456/bandlaws kit, depth2 law valid k in [11,110],
   phase transition at k=111).  13 peek points pinned into kit
   G5.  T26-EXACT will need FIVE exception rows with the same
   shape as k=24/k=25.
5. assemble_t25.py: assembles verify_t25exact.py from (a) the
   docstring, (b) the engine block + Q23/Q24 sections reused
   verbatim from the published K8476 verifier (marker-based
   extraction, engine tamper line retargeted t24 -> t25), (c) new
   Q25/TT/G25/small sections from t25_tables.json, (d) fully
   rewritten gates G1-G7 (+tamper, main) for T25 ranges.  ALL gate
   grids were recomputed from the new degrees (deg_a <= 25 -> 26
   a-points: G1 Q25 grid range(6,32), G3 range(6,32), G4(4)
   range(79,105), G4(5) support range(105,108), G4(10) range(79,105)
   s in 0..24, G4(13) range(29,82), G2 range(26,81), G5X
   range(26,83)) instead of copying the T24 numeric ranges, per
   the K8474 G4-fix lesson.
6. verify_t25exact.py: 8 gates ALL PASS, 177,225 checks, ~79 s,
   deterministic (md5 1af4992899e797153947bad94decd0b3, re-run
   identical).  Tamper 10/10 fail-closed (band, q25lead, p0lead,
   tay-e, tay-s, engine-t25, d2526, e79id, b25coeff, c25tt).
   The docstring's ungated finite observation (T-FACTOR t=25
   fails for all a in {2..24}) was separately confirmed: 23/23
   rows; T-FACTOR t=25 holds for all a >= 25 (machine-complete
   in G1, including the t=a borderline a=25).
7. Pre-push re-probe of latest main before this commit; K8477
   free; no t25exact kit exists.  Published as one commit: kit
   (README, scripts/verify_t25exact.py 850,281 B, output json,
   MANIFEST.sha256) + K8477 item + this log.

## Notes

- The k=26 census pins and the T24 counting erratum are clearly
  separated from the universal theorem (finite observation /
  label erratum, no mathematical content affected).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).
