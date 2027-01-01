# 2027-01-01 1830z fast lane: caps m4 T23-EXACT (K8475)

Third deliverable of the 1830z fast-lane session (the first was
the T21-EXACT independent-assembly xcheck, commit 3e4a503d; the
second the T22-EXACT kit + G4 grid fix, commits 59fc260d /
70516780; see log-2027-01-01-1830z-fast-lane-caps-m4-t22exact.md).
Extends the t=0 column chain to k = 23, the FIRST EVER FIVE-row
exception band.

## Work

1. builder_t23.py: an independent table generator whose FIRST
   job was to re-derive every published T22 table from first
   principles and match the published K8474 verifier exactly
   (VALIDATE_T22_ALL_MATCH, all of Q22C, C22, C22_TAY24,
   EXC2222, P, S, E67, S_TAY67, E_TAY67, D22_a x 44 + shifts,
   B22_COEFF).  The published verifier was re-fetched from main
   after a mid-session sandbox reset and blob-SHA-verified
   (ab781b02) before use.
2. gen_t23.py -> t23_tables.json: all T23 objects generated and
   pre-checked: a0(23) = 71 exact (THRESH-FLIP 16th consumption),
   N = 48 minimal (E70_TAY70 has 2 negative coefficients on row
   i=22), Q23C (23 v-coefficient polynomials in a, verified
   a=24..49, v=0..22),
   C23, C23_TAY25 (all >= 0, const > 0, per-coefficient minimal
   bases {6,12,18,20,21,22,23,24,25}, uniform base 25 = k+2
   dominates), EXC2323 (exception (24,23), s_min = 22, identity
   w=0..24), P/S (R23/R22p s-decomposition, identity a=6..29),
   E71/S_TAY71/E_TAY71 (all positive at a=71), D23 slices
   a=24..70 (47 slices, shifts 24,25->3 / 26,27,28->2 /
   29..46->1 / 47..69->2 / 70->3, all positive - a=70 is the
   FIRST EVER band-2 slice below the base), B23_COEFF (first
   bracket containing d_21), M23 drift a=23..70 =
   1,1,...,73,212 with a=70 NOT closing in-window (v=212..700
   negative, machine-checked).
3. k=24 peek (NEW DISCOVERY, finite observation): w(24) = 5
   again, and the a=k+3 row has TWO negative points for the
   FIRST time (d_24(27,2) = -1050481181935116028318766301335456
   317440000 < 0) - the depth-2 row count reaches THREE for the
   first time.  Shape: a=25 {1,2}, a=26 {1,2}, a=27 {1,2},
   a=28 {1}, a=29 {1}, a=30 clean - a NEW exception row shape
   (a=k+3 with two negative points).  Matches BOTH bandlaws laws:
   bandwidth w(24) = floor(69/13) = 5 AND {1,2} wave law
   depth2(24) = floor((7*24-25)/47) = floor(143/47) = 3
   (K8437/K8456/bandlaws kit, depth2 law valid k in [11,110],
   phase transition at k=111).  Also d_24(29,1) < 0: the a=k+5
   row is negative for the second time.  13 peek points pinned
   into kit G5.  T24-EXACT will need FIVE exception rows with
   the new a=k+3 two-negative shape.
4. assemble_t23.py: assembles verify_t23exact.py from (a) the
   docstring, (b) the engine block + Q22 section reused verbatim
   from the published K8474 verifier (marker-based extraction,
   engine tamper line retargeted t22 -> t23), (c) new Q23/TT/
   G23/small sections from t23_tables.json, (d) fully rewritten
   gates G1-G7 (+tamper, main) for T23 ranges.  ALL gate grids
   were recomputed from the new degrees (deg_a <= 23 -> 24
   a-points: G4(4) range(71,95), G3(1) range(6,30), G1 Q23 grid
   range(6,30)) instead of copying the T22 numeric ranges, per
   the K8474 G4-fix lesson.
5. verify_t23exact.py: 8 gates ALL PASS, 154,115 checks,
   ~60 s, deterministic (md5 2cbb705e18ae1d02861fe4a0e3b8725b,
   re-run identical; the run was reproduced bit-identically
   after the sandbox reset, re-fetch and regeneration).  Tamper
   10/10 fail-closed (band, q23lead, p0lead, tay-e, tay-s,
   engine-t23, d2324, e71id, b23coeff, c23tt).  The docstring's
   ungated finite observation (T-FACTOR t=23 fails for all a in
   {2..22}) was separately confirmed: 21/21 rows.
6. Mid-session incident: the sandbox environment was reset
   (~19:20Z) and all local files were lost; the full pipeline
   (fetch published K8474 verifier from main -> builder_t23 ->
   gen_t23 -> assemble_t23) was rebuilt from scratch and
   reproduced identical results (same 154,115 checks, same md5),
   which doubles as an independent reproducibility check of the
   whole generation chain.
7. Pre-push re-probe: latest main cdef06dc (19:20:36Z, 1830z
   long-term lane battery ck11); K8475 free; no t23exact kit
   exists.  Published as one commit: kit (README,
   scripts/verify_t23exact.py 625,368 B, output json,
   MANIFEST.sha256) + K8475 item + this log.

## Notes

- The T22 kit's G4-fix lesson (recompute deg+1 point bounds
  from the new degree, do not copy previous kit ranges) was
  applied to every grid in this kit; the handoff note's
  "range(71,94)" for G4(4) was itself off by one (23 points
  for deg_a <= 23 needs 24); the assembled kit uses
  range(71,95) and G4(5) support range(95,98).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).
