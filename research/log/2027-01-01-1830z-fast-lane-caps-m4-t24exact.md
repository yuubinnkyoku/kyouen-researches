# 2027-01-01 1830z fast lane: caps m4 T24-EXACT (K8476)

Fourth deliverable of the 1830z fast-lane session (first: T21-EXACT
independent-assembly xcheck, commit 3e4a503d; second: T22-EXACT kit +
G4 grid fix, commits 59fc260d / 70516780; third: T23-EXACT kit,
commit 248b6885; see log-2027-01-01-1830z-fast-lane-caps-m4-t23exact.md).
Extends the t=0 column chain to k = 24, the SECOND EVER FIVE-row
exception band, and proves the NEW a=k+3 two-negative row shape
universally for the first time.

## Work

1. builder_t24.py: an independent table generator whose FIRST job
   was to re-derive every published T23 table from first principles
   and match the published K8475 verifier exactly
   (VALIDATE_T23_ALL_MATCH, all of Q23C, C23, C23_TAY25, EXC2323,
   P, S, E71, S_TAY71, E_TAY71, D23_a x 47 + shifts, B23_COEFF).
   A transcription bug in interp_poly (denominator xs[i+1] instead
   of the correct xs[i+j]) was caught IMMEDIATELY by this
   validation gate (same bug class as the T22 lesson) and fixed
   before any T24 object was generated.
2. gen_t24.py -> t24_tables.json: all T24 objects generated and
   pre-checked: a0(24) = 75 exact (THRESH-FLIP 17th consumption),
   N = 51 minimal (E74_TAY74 has 2 negative coefficients on row
   i=23), Q24C (24 v-coefficient polynomials in a, verified
   a=25..51, v=0..23), C24, C24_TAY26 (all >= 0, const > 0,
   per-coefficient minimal bases {6,12,18,20,22,23,24,25,26},
   uniform base 26 = k+2 dominates), EXC2524 (exception (25,24),
   s_min = 23, identity w=0..25), P/S (R24/R23p s-decomposition,
   identity a=6..30), E75/S_TAY75/E_TAY75 (all positive at a=75),
   D24 slices a=25..74 (50 slices, shifts 25,26,27->3 /
   28,29->2 / 30..48->1 / 49..72->2 / 73,74->3, all positive -
   a=73 and a=74 are the FIRST EVER TWO band-2 slices below the
   base; k=23 had exactly one), B24_COEFF (first bracket
   containing d_22), M24 drift a=24..74 =
   1,1,...,71,181 with a=74 NOT closing in-window (v=181..700
   negative, machine-checked).
3. k=25 peek (NEW DISCOVERY, finite observation): w(25) = 5
   again - the THIRD five-row band; the depth-2 block a=k+1..a=k+3
   all have TWO negative points (a=k+3 two-negative for the
   SECOND time), a=k+4 single negative, a=k+5 negative for the
   THIRD time, a=k+6 clean.  Shape: a=26 {1,2}, a=27 {1,2},
   a=28 {1,2}, a=29 {1}, a=30 {1}, a=31 clean - the SAME row
   shape as k=24.  Matches BOTH bandlaws laws: bandwidth
   w(25) = floor(72/13) = 5 AND {1,2} wave law
   depth2(25) = floor((7*25-25)/47) = floor(150/47) = 3
   (K8437/K8456/bandlaws kit, depth2 law valid k in [11,110],
   phase transition at k=111).  13 peek points pinned into kit
   G5.  T25-EXACT will need FIVE exception rows with the same
   shape as k=24.
4. assemble_t24.py: assembles verify_t24exact.py from (a) the
   docstring, (b) the engine block + Q23 section reused verbatim
   from the published K8475 verifier (marker-based extraction,
   engine tamper line retargeted t23 -> t24), (c) new Q24/TT/
   G24/small sections from t24_tables.json, (d) fully rewritten
   gates G1-G7 (+tamper, main) for T24 ranges.  ALL gate grids
   were recomputed from the new degrees (deg_a <= 24 -> 25
   a-points: G1 Q24 grid range(6,31), G3 range(6,31), G4(4)
   range(75,100), G4(5) range(100,103), G4(10) range(75,100)
   s in 0..23, G4(13) range(27,78), G2 range(25,77), G5X
   range(25,79)) instead of copying the T23 numeric ranges, per
   the K8474 G4-fix lesson.
5. verify_t24exact.py: 8 gates ALL PASS, 166,000 checks, ~68 s,
   deterministic (md5 ae3249925c05e68b27da3dfbed648834, re-run
   identical).  Tamper 10/10 fail-closed (band, q24lead, p0lead,
   tay-e, tay-s, engine-t24, d2425, e75id, b24coeff, c24tt).
   The docstring's ungated finite observation (T-FACTOR t=24
   fails for all a in {2..23}) was separately confirmed: 22/22
   rows; T-FACTOR t=24 holds for all a >= 24 (machine-complete
   in G1, including the t=a borderline a=24).
6. Pre-push re-probe of latest main before this commit; K8476
   free; no t24exact kit exists.  Published as one commit: kit
   (README, scripts/verify_t24exact.py 731,198 B, output json,
   MANIFEST.sha256) + K8476 item + this log.

## Notes

- The builder validation gate (VALIDATE_T23_ALL_MATCH) caught a
  live transcription bug (interp_poly denominator) before it
  could contaminate any T24 object - the second time this
  bug class was caught by the first-principles re-derivation
  gate (T22 was the first).  Lineage recorded in the kit README.
- The k=24 G5 census pins and the k=25 peek pins are finite
  observations, clearly separated from the universal theorem.
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).
