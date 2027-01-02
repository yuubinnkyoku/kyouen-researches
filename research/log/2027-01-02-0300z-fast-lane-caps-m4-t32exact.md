# 0300z fast lane: Theorem T32-EXACT kit + K8487 + log + T31-kit
T32-outlook erratum

Session resume per the 0215z fast-lane handoff (T31-EXACT
published at commit aa5206ca).  Two deliverables this run: (1)
the T31-kit erratum for its T32 outlook (band-2 slice count
was published as TWELVE a=98..109; correct is THIRTEEN
a=97..109, since band_32(97) = (97-33)//32 = 2), published at
commit c6440a81 following the 78b6f481 precedent; (2) the
T32-EXACT universal closure itself, which machine-confirms the
corrected forecast exactly (13 band-2 slices a=97..109).

## Deliverable

Theorem T32-EXACT (universal, hand proof + deterministic kit):

    d_32(0)|(a,v) = 0  <=>  0 <= v <= (a-33)//32   (a >= 33, v >= 0)

strictly positive outside the band for a >= 40, with exactly
seven exception rows a=33..39.  w(32) = 7, the FIRST EVER
seven-row exception band (bandwidth law floor(93/13) = 7, the
five-band six-row era k=27..31 ends; K8481 k=32 peek forecast
confirmed universally).  NEW STRUCTURE: a=39 (k+7) is the FIRST
EVER a=k+7 exception row - the single-negative tail now has
THREE consecutive rows a=k+5..k+7 (k=31 had two), which is
what pushes the band to seven rows.  The band's interior shape
otherwise REPEATS k=31's new shape: a=33 (k+1) carries THREE
negative points (v in {1,2,3}), the SECOND EVER
three-negative row - the depth-3 layer is now a confirmed
REPEATING structure, and d_32(33,3) = -27641269109854975782586
092064328543027778666127933440000000 is the SECOND EVER
depth-3 value (repo-wide search: not previously published;
new kit pin, two-path verified in G5, sign re-derived by the
G6 off=4 shift certificate, consistent with the depth-3 wave
law depth3(32) = floor(35/33) = 1).  a=34..36 two-negative
(a=k+4 two-negative the SECOND EVER, a=33..36 the SECOND EVER
four-row depth-2 block, wave law depth2(32) = floor(199/47)
= 4), a=37..39 single, a=40 (k+8) clean.  With K8409..K8486,
the t=0 column is now exactly resolved for ALL k <= 32.  This
session's finite outlook scan shows k=33 repeats the same
shape, so the k=31 shape is the STABLE shape at w=7.

## Key facts (all machine-confirmed by the kit)

- a0(32) = 110, THRESH-FLIP 25th predictive consumption; bases
  8/10/.../101/105/110 = a0(5..32), 28 consecutive hits; A=109
  fails cond2.  Concurrently confirmed by the 0130z long-term
  lane kit (commit 5c54cac8).
- N = 78 = a0(32)-32 is the FIRST all-nonneg pass of the E_N
  G-certificate scan (base 108, N=55..78, all 32 rows): the
  N=a0(k)-k minimality pattern CONTINUES at k=32.  The failure
  staircase deepens by one row: count(i) = 34-i (N=55: rows
  16..31 carry 18,17,...,3 negatives, 168 total over 16 rows).
  NEW: N=77 AND N=76 both fail ONLY on the top row i=31 (3
  negatives each) - two consecutive N values failing on the
  same single row, a degenerate shape k=31 did not have
  (k=31 went straight into the staircase).
- B32 (BRACKET-DECOMP 26th consumption) is the FIRST bracket
  containing d_30; d_30 re-tie domain a >= 37 per K8485's
  a=31..36 exception rows.  The B31 list published in K8486 is
  reproduced from the closed formula b_j = (k-j-1) C(k, k-j).
- PAIR-31-32: 31(32v-m) - 32(31v-m) = m >= 0.  G32-POS:
  E110_i = 32^78 P_i - 32 31^78 S_i with all-nonneg Newton AND
  Taylor certificates at a=110; exp bound equality at a=110.
- S-side convention 4th consumption: mult power 31 = divisor
  31 = k-1 = deg(Q_32); both sides s-degree 31 (32 integer
  coefficients each); the 33x32 bivariate identity grid had
  zero mismatches on the first run.
- TT-POS-T32: C32_i certificates at base 34 = k+2; the a=33
  exception closed at s_min = 31.  T-FACTOR t=32: deg 31,
  lead 3*32^32*(a-5), a >= 32; the Q32 family does not extend
  below a=t (30/30 mismatch rows a=2..31).
- Slices: 77 total a=33..109; off=4 at a=33 (second off=4
  slice), off=3 at a=34..36, off=2 at a=37..39, off=1 at
  a=40..64, off=2 at a=65..96 (band=1), off=3 at a=97..109
  (band=2, THIRTEEN slices - exactly the erratum-corrected
  count, confirming c6440a81).  Regime (ii) first nonempty at
  a=63.
- M32 qualitative: top slice a=109 opens at v=1214 (drift
  series k=26..32: 1986, 452, 251, 173, 542, 254, 1214 -
  second reversal, second-largest opening after k=26's
  one-off).  The [200,700] window is fully dirty for a=33..108
  (76 rows, 501/501 each) but a=109 is CLEAN in the window
  (0/501) - in the k=26..32 series the top-slice opening moves
  beyond the scan window for the first time.  a >= 110 clean
  by the G32-POS chain.
- T33 outlook (exact integer checks run this session):
  a0(33) = 114 (A=113 fails cond2), NEXP expected 81 =
  a0(33)-33 (matches the long-term lane table), band-2 slices
  below base 114 will be a=100..113 (band_33 = (a-34)//33,
  FOURTEEN slices), w(33) = 7 with the same interior shape
  (finite scan: 3-neg at 34, 2-neg 35..37, single 38..40,
  clean 41), regime (ii) first nonempty at a=65, and
  a0(34)=119 / a0(35)=123 / a0(36)=128 as watch items.

## Erratum c6440a81 (first deliverable of this run)

The T31 kit's T32 outlook (published in aa5206ca) claimed
TWELVE band-2 slices a=98..109 below base 110.  band_32(a) =
(a-33)//32 gives band(32,97) = 2, so the correct count is
THIRTEEN, a=97..109.  Theorem T31-EXACT itself was unaffected
(its own band-2 slices a=94..104, ELEVEN, are correct and
re-verified in this session's T32 kit independently).  Fixed
in three files (experiment README, log, K8486 title) with
MANIFEST re-pinned, following the 78b6f481 precedent (T29 kit
T30-outlook erratum).

## Verification

- verify_t32exact.py: 8 gates, 63,128 checks, ALL PASS in
  ~54 s; stdlib only; byte-identical rerun; output md5
  f9f4792066765f9f03bb3edb8690cf8d.
- Tamper battery 10/10 detected (band, q32lead, engine, a0,
  nexp, excpin1 = the new d32(33,3) pin, excpin2 = a peek pin,
  r31p = S-side convention power, bcoeff, pair).
- Builder precheck (precheck32.py, not part of the published
  kit): 25 structural facts ALL PASS before kit assembly.
- Machine-splice lesson re-confirmed: the FIRST G5 run caught
  two hand-typing slips in the spliced k=27/k=28 peek literals
  (d_28(33,2), d_28(36,1), one digit each); both were then
  machine-spliced from the published T31 kit source and the
  corrected table passes.  The only newly typed literal in the
  kit is the d_32(33,3) pin value (two-path verified).
  Hand-typing long pin tables is now established as
  always-slip; machine-splicing is the standard.

11x11 empty board remains UNKNOWN; no verdicts consumed.
