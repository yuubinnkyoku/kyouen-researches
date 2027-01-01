# 2027-01-01 1830z fast lane: caps m4 T26-EXACT (K8478)

Sixth deliverable of the 1830z fast-lane session (first: T21-EXACT
independent-assembly xcheck, commit 3e4a503d; second: T22-EXACT kit +
G4 grid fix, commits 59fc260d / 70516780; third: T23-EXACT kit,
commit 248b6885; fourth: T24-EXACT kit, commit 4d578c41; fifth:
T25-EXACT kit, commit 57c249bd; see
log-2027-01-01-1830z-fast-lane-caps-m4-t25exact.md).  Extends the
t=0 column chain to k = 26, the FOURTH EVER FIVE-row exception
band, proves the a=k+3 two-negative row shape for the THIRD time,
and - via the k=27/k=28 census peeks - records the first two
SIX-row bands ever seen (finite observations, T27 candidates).

## Work

1. builder_t26.py: an independent table generator whose FIRST job
   was to re-derive every published T25 table from first principles
   and match the published K8477 verifier exactly
   (VALIDATE_T25_ALL_MATCH, all of Q25C, C25, C25_TAY27, EXC2525,
   P, S, E79, S_TAY79, E_TAY79, D25_a x 53 + shifts, B25_COEFF).
   One transcription bug found and fixed on the way: the
   interp_poly divided-difference denominator must be
   xs[i+j] - xs[i], NOT xs[i+1] - xs[i] (the first run produced
   plausible-looking but wrong tables; the byte-compare against
   the published K8477 tables caught it immediately - the
   validation-first strategy pays for itself again).
2. THRESHOLD CORRECTION (machine over hand-off): the session
   hand-off estimate for the out-regime base was a0(26) = 83.
   The exact rational check (26/25)^(A-1) <= 26 < (26/25)^A in
   the builder gives a0(26) = 84 - the hand-off was WRONG, and
   the float formula floor(ln 26 / ln(26/25)) + 1 = 84 agrees.
   N = 58 (not 57); minimality machine-checked (at base 83 the
   E83_i Taylor certificate has 2 negative entries, both on row
   i=25).  Recorded explicitly in the docstring, README and
   K8478 item.
3. gen_t26.py -> t26_tables.json: all T26 objects generated and
   pre-checked: Q26C (26 v-coefficient polynomials in a, verified
   a=27..52, v=0..25; Q-LEAD 3*26^26*(a-5) confirmed), C26,
   C26_TAY28 (all >= 0, const > 0, per-coefficient minimal bases
   {6,13,19,22,23,24,25,26,27,28}, uniform base 28 = k+2
   dominates), EXC2626 (exception (27,26), s_min = 25, identity
   w=0..27), P/S (R26/R25p s-decomposition, identity a=6..32),
   E84/S_TAY84/E_TAY84 (all positive at a=84), D26 slices
   a=27..83 (57 slices, shifts 27,28,29->3 / 30,31->2 /
   32..52->1 / 53..78->2 / 79..83->3, all positive - a=79..83
   are the FIRST EVER FIVE band-2 slices below the base; k=25
   had three, k=24 two, k=23 one), B26_COEFF (first bracket
   containing d_24), M26 drift a=26..83 = 1,1,...,129,1986 with
   a=83 opening LATE (first negative at v=1986; the v=200..700
   probe window is ENTIRELY CLEAN - the OPPOSITE of k=25's a=78,
   which was negative across the whole window; recorded as a new
   qualitative observation).
4. k=27 peek pins (the six-row band discovery of this session,
   finite observation): w(27) = 6 - the FIRST EVER SIX-row band;
   a=28 {1,2}, a=29 {1,2}, a=30 {1,2}, a=31 {1}, a=32 {1},
   a=33 {1} - the a=k+6 row NEGATIVE for the FIRST TIME EVER
   (a=k+6 was clean for every k <= 26).  All 15 exact values
   (discovered post-T25 in the 1830z session continuation,
   recorded in the fast-lane KNOWLEDGE.md) verified against the
   fresh engine and pinned into kit G5.  Matches BOTH bandlaws
   laws: bandwidth w(27) = floor(78/13) = 6 AND {1,2} wave law
   depth2(27) = floor(164/47) = 3.
5. k=28 peek (NEW, computed in this kit for the first time with
   exact values, finite observation): w(28) = 6 - the SECOND EVER
   SIX-row band, same shape (a=29 {1,2}, a=30 {1,2}, a=31 {1,2},
   a=32 {1}, a=33 {1}, a=34 {1} - a=k+6 NEGATIVE for the SECOND
   time), a=35 (k+7) clean.  16 exact values pinned into kit G5.
   Matches bandwidth w(28) = floor(81/13) = 6 and wave law
   depth2(28) = floor(171/47) = 3.  T27-EXACT will need SIX
   exception rows a=28..33 - the FIRST kit needing a six-row
   exception band (the a=k+6 exception row's p(w+2) all-positive
   certificate is the new component).
6. assemble_t26.py: assembles verify_t26exact.py from (a) the
   engine + Q25 section of the published K8477 verifier verbatim
   (only the engine tamper line retargeted t=25 -> t=26), (b) the
   new Q26 section, TT-POS-T26 objects, G26-POS objects, D26
   smalls, and (c) the 8-gate harness with all grids recomputed
   from the new degrees (deg_a <= 26 -> 27-point a-grids) per the
   K8474 G4-fix lesson.  1,010,682 bytes.
7. Verification: 8 gates ALL PASS - 199,936 checks, ~93 s
   (G1-REG 20861, G2-BAND 3168, G3-TTPOS 6296, G4-OUT 129711,
   G5-CENSUS 836, G5X-EXT 9060, G6-SMALL 7638, G7-DKX 22366),
   deterministic (md5 733d1b27acc0f0ecb1114ac952ad2675, re-run
   identical).  Tamper 10/10 fail-closed (band, q26lead, p0lead,
   tay-e, tay-s, engine-t26, d2627, e84id, b26coeff, c26tt).
   The docstring's ungated finite observation (T-FACTOR t=26
   fails for all a in {2..25}) was separately confirmed: 24/24
   rows; T-FACTOR t=26 holds for all a >= 26 (machine-complete
   in G1, including the t=a borderline a=26).
8. Pre-push re-probe of latest main before this commit; K8478
   free; no t26exact kit exists.  Published as one commit: kit
   (README, scripts/verify_t26exact.py 1,010,682 B, output json,
   MANIFEST.sha256) + K8478 item + this log.

## Notes

- The k=27/k=28 census pins are clearly separated from the
  universal theorem (finite observations, no universal claim).
- The a0(26)=83 hand-off error is a good example of why the
  builder's machine confirmation step exists: the exact rational
  threshold check overrode the session estimate before any table
  was generated with a wrong base.
- 11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
  adjudication is the chain owner's prerogative.
- check.py/build.py not run (PC unreachable, scheduled task).

## Post-publication fix (2027-01-01, 2130z lane)

The G4(4) s-decomposition grid in scripts/verify_t26exact.py
was one a-point short of the completeness its comment claimed
(a in [84,110) = 26 points for deg_a <= 26; now [84,111) =
27x26 complete as claimed; support [110,113) unchanged).
Post-publication self-review catch during the T27-EXACT build
(the T27 kit's corresponding grid was recomputed from the new
degrees and exposed the off-by-one), same kind as the K8474
G4 fix (commit 70516780), no mathematical content affected
(the a=110 identity was already covered by the [110,113)
support checks at 5 s-points each, and the identity is
algebraic).  Kit re-run ALL PASS 199,988 checks (+52), md5
2a7f9215fa85a01c806694aa5a372c4b, tamper 10/10 fail-closed
re-confirmed.  11x11 empty board UNKNOWN. Verdicts NOT
consumed.
