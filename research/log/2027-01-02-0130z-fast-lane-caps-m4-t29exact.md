# 2027-01-02 01:30Z fast lane (caps m4): Theorem T29-EXACT published (K8484)

Second deliverable of the 0100z fast-lane session (K8483/T28-EXACT was
the first). Kit `caps-m4row-t29exact-20270102`, K-item K8484.

## What was done

T29-EXACT, closing the t=0 column at k = 29 (k <= 29 now exactly
resolved):

    d_29(0)|(a,v) = 0  <=>  0 <= v <= (a-30)//29;
    strictly positive outside for a >= 36; six exception rows
    a=30..35 (a=30..32 two-negative v in {1,2}, a=33..35 single
    v=1), a=36 clean. w(29) = 6, THIRD consecutive six-row band,
    exactly the K8481 k=29 peek forecast. depth2(29)=3 (wave law),
    w(29)=6 (bandwidth law) both agree.

Machine-confirmed structural facts:

- a0(29) = 96 (A=95 fails cond2), THRESH-FLIP 22nd consumption.
- N = 67 = a0(29)-29 exactly minimal for the E_N certificate
  (base 94 scan; N=66 fails only row 28 with 3 negatives, N=65
  rows {27,28}, N=64 rows {26,27,28}, N=55 rows 19..28 with 73
  negatives). Minimality pattern N=a0(k)-k CONTINUES at k=29.
- B29 = 406 d_27 + 7308 d_26 + ... + 783 d_1 (first bracket
  containing d_27; re-tie a >= 34 per K8481's exception rows);
  b_j formula verified against the K8483-published B28 list.
- regime (ii) first nonempty at a=57; band-2 slices below base:
  a=88..95, EIGHT (vs seven at k=28); 66 small-a slices.
- M29 drift: top slice a=95 opens at v=173 (shrink trend
  1986 -> 452 -> 251 -> 173 while a0 grows 84 -> 88 -> 92 -> 96);
  [200,700] window fully negative for a=60..95 (36 rows, 501/501).

## Two process lessons recorded in the K-item

1. S-side convention fixed: R_{k-1}'(s) = (k-1)^(k-1)(s+1)
   Q_{k-1}(a,(a-(k-1)+s)/(k-1)); the subst_lin mult power is the
   divisor k-1 (=28 here), NOT deg(Q_{k-1}). The deg-based builder
   draft produced a fully-mismatched bivariate grid (87/87);
   the corrected form gives 0 mismatches. General form now
   recorded for the whole kit family.
2. The hand-copied PEEK_PINS table initially carried FOUR
   single-digit transcription slips; the first G5 run caught all
   four via the published pins, and the table was machine-spliced
   from the published T28 kit. (Also one scan harness pattern
   bug produced a false "tamper not detected" that was re-run
   correctly: r28p tamper IS detected at G4; battery 10/10.)

## Verification

scripts/verify_t29exact.py: fresh from-first-principles kit, no
literal object tables, 8 gates ALL PASS, 56,426 checks ~49 s,
byte-identical rerun (output md5 e638745d827973dc66ce5baecb6b4eff),
tamper battery 10/10 (band G2, q29lead G1, engine G1, a0 G1,
nexp G4, excpin1 G5, excpin2 G5, r28p G4, bcoeff G4, pair G4).

## Handoff / next

- T30-EXACT is next: a0(30)=101 (exact-confirmed in the K8483
  session; machine-confirm in the T30 kit), expected NEXP=71
  (pattern), band-2 slices below base 101 predicted a=88..100
  (thirteen), six-row band predicted to continue to k=31
  (T31: first FOUR-row depth-2 block; T32: first SEVEN-row band
  per the K8481 forecast).
- a0(31)/a0(32) still unconfirmed integers (needed before
  T31/T32).
- The M29 opening shrink (173) makes the M30 window probe a
  watch item; if the trend continues the negative region may
  start below v=200 at k=30, extending the dirty-window rows.

11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
adjudication is the chain owner's prerogative. check.py/build.py
not run (PC unreachable, scheduled task).

## Erratum (0145z, same session)

The T30 outlook line above said "band-2 slices below base 101
predicted a=88..100 (thirteen)".  That is wrong: band_30(88..90)
= 1, so the band-2 rows below base 101 are exactly a=91..100
(TEN slices).  Corrected in this kit's README and the K8484 item
in the same erratum commit.
