# 2027-01-02 0100z fast lane: Theorem T28-EXACT (caps m4, t=0 column k=28)

Deliverable: `caps-m4row-t28exact-20270102` kit + K8483 + this log.
Theorem T28-EXACT proved and machine-verified; the t=0 column is now
exactly resolved for all k <= 28. This closes the k=28 forecast that
the K8478 k=28 peek pinned in advance (w(28) = 6, second ever
six-row band, same shape as k=27; a=k+6 negative row proven for the
second time ever).

## What was done

1. Resumed from the previous session's working state (builder phase
   results: engine, polynomial machinery, C28/P28/S28/E92
   certificates, 63 slice certificates, census + drift scans). The
   planned deliverable was the assembled T28-EXACT verification kit.
2. Wrote `scripts/verify_t28exact.py` from first principles
   (914 lines, stdlib only, no literal object tables, every object
   recomputed at run time). Debug loop fixed:
   - a0(28) minimality check inequality direction (the condition-1
     form of the a0 definition is itself the minimality argument),
   - G4 s-decomposition: the G28-POS object R28 needs the 27-den
     substitution (not 28), and the bivariate grid must compare
     polynomial VALUES (pval) per s, not coefficient indices,
   - S28/E92 and G6 slice sign conditions: several certificates
     carry an exactly-zero TOP Newton entry (deg_a 27 / deg a-1);
     the correct condition is all-nonneg with const > 0, not
     all-positive.
3. ALL PASS: 8 gates, 54,350 checks, ~43 s, rerun md5-identical
   (65d6ec29989f4649f0e4e1170e4a7b4d). Tamper battery 10/10
   detected (band, q28lead, engine, a0, nexp, excpin1, excpin2,
   r27p, bcoeff, pair).

## Two record corrections made BEFORE publication (main finding of
this session's debug loop)

- **E_N minimality: the k <= 27 pattern N = a0(k) - k CONTINUES at
  k = 28 (N = 64 exactly minimal)**. The handoff working note
  recorded "E_N first passes at N = 62, the minimality pattern
  collapses" - that was a transcription artifact. Two independent
  computations (family-interpolated and direct) agree: N = 63 fails
  only on row i = 27 (3 negative Newton entries), N = 62 on rows
  {26: 4, 27: 3}, N = 55 on rows 20..27 (52 negatives). The full
  failure table is gated in G4 and dumped to the output json. The
  false "collapse" claim was NOT published; the kit README carries
  the correction note.
- **Pin table hygiene**: 2 of 96 reconstructed pin literals were
  wrong/un sourced: (28,36,2) was a transcription slip (fixed to the
  engine value, 94/96 of the rest matching established engine
  equivalence), and (27,35,2) was never a published pin (the K8478
  k=27 peek is 15 points: a=28..34 v in {1,2} + a=35 v=1; removed).
  Final battery: 95 published pins, all matching.

## Structural results recorded (beyond the theorem itself)

- a0(28) = 92 confirmed (21st THRESH-FLIP consumption; A = 91
  fails). N = 64 minimal (E_N scan, see above).
- B28 is the first bracket containing d_26; the d_26 re-tie needs
  a >= 32 (K8478's a=27..31 exception rows). Closed formula
  b_j = (k-j-1) C(k,k-j) reproduces the published B27 list.
- Band-2 slices below the base: a=85..91, SEVEN simultaneous
  (5 at k=26, 6 at k=27). 63 small-a slices total; regime (ii)
  first nonempty at a = 55.
- M28 drift: 1x17, 2x10, 3x7, 4x5, 5x3, 6x3, 7x2, then
  8, 9, 10, 10, 11, 13, 14, 16, 19, 22, 26, 32, 41, 58, 95, 251
  (a=29..91). The [200,700] window is negative at EVERY point for
  a=80..90 (501/501; "fully dirty", stronger than M27's "dirty")
  and from v=251 for a=91. **Top-slice opening v continues to
  shrink: 1986 (k=26) -> 452 (k=27) -> 251 (k=28) while a0 grows
  84 -> 88 -> 92.** Watch: whether the T29 window shrinks further.
- T-FACTOR t=28: valid for a >= 28; Q28 coefficient family fails
  26/26 rows for a in {2..27} (the t27-style observation).
- T29/T30 outlook (exact integer checks run this session, to be
  machine-confirmed by those kits): a0(29) = 96 (A=95 fails cond2),
  a0(30) = 101 (A=100 fails cond2).

## Process notes

- K8482 was taken by another lane (lattice angular progression,
  commit 3d5df1be) during this session; the T28-EXACT item is
  K8483. Numbering re-checked immediately before push.
- Design departure disclosed in the README and K item: this kit is
  NOT a verbatim extension of verify_t27exact.py (1.16 MB, could
  not be fetched in this environment); it is a from-first-principles
  implementation with run-time object recomputation and a 95-pin
  published-value battery instead of literal tables. This removes
  the builder->verifier transcription surface entirely; the cost is
  a leaner check count (54,350 vs 220,363 at t27).
- check.py/build.py not run (PC unreachable, scheduled task).
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.

## Next candidates (fast lane)

1. T29-EXACT (six-row shape a=30..35 per the K8481 k=29 peek;
   a0(29)=96, N=67; expect the same structure; the M29 opening
   trend is the interesting new finite observation to collect).
2. Re-pin the k=33..38 / k=39..44 / k=45..50 peek logs' values
   (published by the 2130z session) as an engine-equivalence
   battery for the next kit's G5 (cheap, strengthens cross-lane
   ties).
3. E_N minimality scan at k=29..32 ahead of the kits (cheap once
   the families exist; the N = a0(k) - k prediction gives N=67 at
   k=29 and N=71 at k=30 from this session's exact a0 checks;
   a0(31)/a0(32) still need their exact integer checks first).
