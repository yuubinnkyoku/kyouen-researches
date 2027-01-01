# 2027-01-01 1830z fast lane: caps m4 T22-EXACT (K8474)

Second deliverable of the 1830z fast-lane session (the first was
the T21-EXACT independent-assembly xcheck, commit 3e4a503d; see
log-2027-01-01-1830z-fast-lane-caps-m4-t21exact-xcheck.md).
Extends the t=0 column chain to k = 22.

## Work

1. builder_t22.py: an independent table generator whose FIRST
   job was to re-derive every published T21 table from first
   principles and match the published K8473 verifier exactly
   (VALIDATE_T21_ALL_MATCH, all of Q21C, C21, C21_TAY23,
   EXC2021, P, S, E63, S_TAY63, E_TAY63, D21_a x 41 + shifts,
   B21_COEFF).  This cross-check immediately caught one
   transcription bug in the generator itself (interp_poly
   denominator xs[i+1] instead of xs[i+j]) - the exact failure
   mode the published-table tie exists for.  LESSON: a generator
   that is trusted to produce new tables must first reproduce
   old ones; the tie paid for itself before any new table was
   produced.
2. gen_t22.py -> t22_tables.json: all T22 objects generated and
   pre-checked: a0(22) = 67 exact (THRESH-FLIP 15th consumption),
   N = 45 minimal (E66_TAY66 has 2 negative coefficients on row
   i=21), Q22C (verified a=23..48), C22, C22_TAY24 (all >= 0,
   const > 0, per-coefficient minimal bases {6,12,17,19,21,22,
   23,24}, uniform base 24 = k+2 dominates), EXC2222 (exception
   (23,22), s_min = 21, identity w=0..24), P/S (R22/R21p
   s-decomposition, identity a=6..28), E67/S_TAY67/E_TAY67 (all
   positive at a=67), D22 slices a=23..66 (44 slices, shifts
   23,24->3 / 25,26->2 / 27..44->1 / 45..66->2, all positive),
   B22_COEFF (first bracket containing d_20), M22 drift
   a=22..66 = 1,1,...,72,238 with a=66 NOT closing in-window
   (v=238..700 negative, machine-checked).
3. k=23 peek (NEW DISCOVERY, finite observation): w(23) = 5,
   the FIRST EVER FIVE-row band.  The a=k+5 row is NEGATIVE for
   the first time (d_23(28,1) = -816174030675885199449135399095
   500800000 < 0), ending the four-row streak k=18..22.  Shape:
   a=24 {1,2}, a=25 {1,2}, a=26 {1}, a=27 {1}, a=28 {1} - a NEW
   exception row shape (a=k+5, single negative point).  Matches
   the bandlaws bandwidth law w(k) = floor(3(k-1)/13) + [k in
   {9,18}] (K8437/K8456/bandlaws kit, census continuous
   k <= 723): w(23) = floor(66/13) = 5.  Cross-checked on two
   engines (own kit + published K8473 verifier as module).
   13 peek points pinned into kit G5.
4. assemble_t22.py: assembles verify_t22exact.py from (a) the
   docstring, (b) the engine block + Q21 section reused verbatim
   from the published K8473 verifier (marker-based extraction,
   engine tamper line retargeted t21 -> t22), (c) new Q22/TT/
   G22/small sections from t22_tables.json, (d) fully rewritten
   gates G1-G7 (+tamper, main) for T22 ranges.
5. verify_t22exact.py: 8 gates ALL PASS, 142,813 checks,
   ~51.0 s, deterministic (md5 75740788fa266caafa785442d5226c87,
   re-run identical).  Tamper 10/10 fail-closed (band, q22lead,
   p0lead, tay-e, tay-s, engine-t22, d2223, e67id, b22coeff,
   c22tt).  The docstring's ungated finite observation (T-FACTOR
   t=22 fails for all a in {2..21}) was separately confirmed:
   20/20 rows.
6. Pre-push re-probe: latest main still 3e4a503d (18:51:10Z);
   K8474 free; no t22exact kit exists.  Published as one commit:
   kit (README, scripts/verify_t22exact.py 529,849 B, output json,
   MANIFEST.sha256) + K8474 item + this log.

## Notes

- A local w(k) census (k=14..45) was run during the k=23 peek
  work but is NOT published: it duplicates the bandlaws lane's
  existing census program (and the local loop had a j <= 9 cap
  bug; w(45) = 10 was directly confirmed per the law before
  discarding).  Only the k=23 peek pins went into kit G5.
- The published T21 kit README states the G5X census as
  a in [22,79); the actual T21 gate grid is [22,75) (docstring
  is correct).  Left as-is per the primary-source rule; the
  T22 kit README/docstring/gates all state [23,77) consistently.
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).

## Fix (19:2xZ, same session)

Post-publication self-review caught a grid defect in kit G4:
the s-decomposition identity check ran on a in [67,89) (22
a-points) while P_i has deg_a <= 22, so completeness needs 23
a-points; the gate comment claimed "23x22 complete".  The T21
kit's analogous grid (range(63,85), 22 points for deg_a <= 21)
was correct; the T22 port kept 22 points instead of growing to
23.  No mathematical content is affected (the identity is
algebraically derived and additionally covered by the support
checks and the coefficient-exact E67id gate), but the
completeness claim was inaccurate.  Fixed: G4(4) a in [67,90)
(23x22 complete, now true), G4(5) support a in [90,93); kit
re-run ALL PASS 142,857 checks (+44), md5
72f4813c0584ca58a212a5768c1b53c5, tamper 10/10 fail-closed
re-confirmed, README/K8474-evidence/MANIFEST updated in the
same fix commit.  LESSON for T23+: when porting gate grids,
recompute every "deg+1 points" bound from the new degrees
instead of copying the previous kit's numeric ranges.
