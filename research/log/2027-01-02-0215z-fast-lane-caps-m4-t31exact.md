# 0215z fast lane: Theorem T31-EXACT kit + K8486 + log

Session resume per the 0145z fast-lane handoff (K8485 published
at commit cb12cd7c): next deliverable was T31-EXACT with
a0(31)=105 pre-confirmed by exact integer check.  Executed as
planned, with one structural surprise found by the builder
precheck and independently published by the sibling 0200z run.

## Deliverable

Theorem T31-EXACT (universal, hand proof + deterministic kit):

    d_31(0)|(a,v) = 0  <=>  0 <= v <= (a-32)//31   (a >= 32, v >= 0)

strictly positive outside the band for a >= 38, with exactly six
exception rows a=32..37 (w(31)=6, FIFTH consecutive six-row band,
K8481 k=31 peek forecast confirmed universally).  NEW STRUCTURE:
the band's internal shape changes at k=31 - a=32 (k+1) carries
THREE negative points (v in {1,2,3}), the FIRST EVER
three-negative row of the t=0 column, and a=35 (k+4) is the
FIRST EVER two-negative k+4 row, making a=32..35 the FIRST EVER
four-row depth-2 block (wave law depth2(31) = floor(192/47) = 4,
the 3 -> 4 step lands exactly at k=31).  a=36, 37 single-negative
(v=1), a=38 (k+7) clean.  With K8409..K8485, the t=0 column is
now exactly resolved for ALL k <= 31.

## Coordination with the sibling 0200z run (same hourly task)

The parallel 0200z instance of this lane published, between
02:05Z and 02:14Z: the T30-EXACT third-party xcheck (182d6077),
the simultaneous-publish race reconcile (b5459aa4), the depth-3
wave census (9a006ad3, finite observations k=5..90, count law
depth3(k) = max(0, floor((2k-29)/33)) with onset 31), and the
k=51..56 census peeks (25147c54).  This session's builder
precheck INDEPENDENTLY found the a=32 three-negative row before
reading those commits; the depth-3 census log had already
published the exact value d_31(32,3) =
-7097906435645478145134348130006027499102609080320000000, which
matches this kit's engine computation exactly (two independent
engines, same literal).  The kit therefore pins it as an
EXTERNAL published pin (plus an internal two-path check), and
the theorem upgrades the census's finite observation at k=31 to
a universal fact.  No overlap: the 0200z run published finite
observations only; T31-EXACT is the universal closure.  The
0200z depth-3 log's kit-implication note ("G5 pin sets for T31+
kits should include d_k(k+1,3)") is implemented here.

## Key facts (all machine-confirmed by the kit)

- a0(31) = 105, THRESH-FLIP 24th predictive consumption; bases
  8/10/.../101/105 = a0(5..31), 27 consecutive hits; A=104
  fails cond2.
- N = 74 = a0(31)-31 is the FIRST all-nonneg pass of the E_N
  G-certificate scan (base 103, N=55..74, all 31 rows): the
  N=a0(k)-k minimality pattern CONTINUES at k=31.  The failure
  staircase shifts by one: count(i) = 33-i (N=55: rows 17..30
  carry 16,15,...,3 negatives, 133 total over 14 rows).
- B31 (BRACKET-DECOMP 25th consumption) is the FIRST bracket
  containing d_29; d_29 re-tie domain a >= 36 per K8484's
  a=30..35 exception rows.  The B30 list published in K8485 is
  reproduced from the closed formula b_j = (k-j-1)C(k,k-j).
- S-side convention 3rd consumption: mult power = divisor
  30 = k-1 (not deg(Q_30) = 29); at k=31 the power 30 also
  equals deg(Q_31) = 30, so both G-decomposition sides have
  s-degree 30 (31 coefficients).  The 32x31 bivariate grid
  passed with ZERO mismatches on the first run.
- TT-POS-T31: C31_i certificates at base 33 = k+2; exception
  (32,31) closed at s_min = 30; T-FACTOR t=31 deg 30, lead
  3*31^31*(a-5), 29/29 below-band family mismatch rows.
- Shift certs: off=4 for a=32 (FIRST EVER off=4 slice, closing
  the three-negative row), off=3 a=33..35, off=2 a=36..37,
  off=1 a=38..62, off=2 a=63..93, off=3 a=94..104
  (scan-confirmed); band-2 slices below base 105: a=94..104,
  ELEVEN (vs ten at k=30); 73 slices total.
- regime (ii) first nonempty at a=61.

## M31 qualitative findings (finite observation, new)

- The top slice a=104 opens at v=254: the k=30 opening reversal
  (173 -> 542) was a ONE-OFF SPIKE; k=31 falls back to 254
  (below k=30, still above k=29's 173) while a0 keeps growing
  (84, 88, 92, 96, 101, 105).
- The [200,700] probe window is fully dirty (501/501 negatives)
  on a=32..103 - 72 rows, up from k=30's 69 - and a=104 is
  partial with 447/501 (negatives start exactly at v=254).
- M31 first-negative drift over a in [32,104]: 1 (x19), 2 (x12),
  3 (x8), 4 (x5), 5 (x4), 6 (x3), 7 (x3), 8 (x2), then 9, 10,
  11 (x2), 12, 14, 15, 17, 19, 22, 25, 30, 37, 48, 66, 105, 254.

## T32 outlook (exact integer checks run in this session)

- a0(32) = 110 (A=109 fails cond2, A=110 holds both) -
  concurrently published as a dedicated confirmation kit by the
  0130z long-term lane (commit 5c54cac8, which also records
  a0(33)=114 / a0(34)=119 / a0(35)=123 / a0(36)=128 as watch
  items); this session's exact integer checks agree.
- NEXP expected 78 = a0(32)-32 (matching the long-term lane's
  NEXP prediction); band-2 slices below base 110:
  a=97..109, THIRTEEN (band_32 = (a-33)//32; erratum
  2027-01-02: originally published as 98..109/TWELVE, off by
  one - band(32,97) = (97-33)//32 = 2, so 97 is a band-2
  slice).
- w(32) = 7 per the bandwidth law floor(93/13) = 7 - the
  six-row era ends at k=31.  Outlook scan (finite): k=32..34
  shape is 3-neg at k+1, 2-neg at k+2..k+4, single-negative at
  k+5..k+7, clean at k+8.  The T32 kit will need the off=4
  slice type again plus a new off structure for the k+5..k+7
  single-negative block (three consecutive single rows).

## Method notes

- Builder precheck FIRST (all structural facts verified before
  kit assembly: T-FACTOR degree/lead, family degrees,
  certificates, bivariate grid, E_N first pass, exception
  shape, regime (ii), NumL census); then the kit re-verifies
  everything from first principles.  The precheck found the
  three-negative a=32 row (the K8481 peek pinned only v in
  {1,2}), which changed the exception conditions, the off plan
  (a=32 needs off=4), and the docstring before any kit run -
  and thereby prevented a wrong-shape kit.
- Machine-splice lesson applied: PEEK_PINS and docstring
  exception values machine-spliced from the published T30 kit;
  the depth-3 pin literal taken from the published census log;
  first kit run: zero slips, ALL PASS.
- Engine tamper hook extended to t==31 as required by the
  handoff; tamper battery 10/10 with single-line patterns
  (including the new excpin2 = depth-3 pin digit and r30p =
  the S-side convention mult-power slip 30 -> 29, which the
  bivariate grid catches at a=105 s=0).

## Verification

Kit: research/experiments/caps-m4row-t31exact-20270102/
(scripts/verify_t31exact.py, output/t31_verification.json,
README.md, MANIFEST.sha256).  stdlib only, deterministic,
fail-closed; 8 gates ALL PASS: 60,858 checks in ~48 s; rerun
byte-identical, output md5 d9e4b6a7b6ca7373f02228c221dc5b53.
Tamper battery 10/10 detected (band, q31lead, engine, a0, nexp,
excpin1, excpin2, r30p, bcoeff, pair - single-line patterns
only).

K-item: research/knowledge/items/K8486-caps-m4row-t31exact.md
(K8486 checked free on latest main by code search before push).

11x11 empty board UNKNOWN. Verdicts NOT consumed. WIN/LOSS
adjudication is the chain owner's prerogative. check.py/build.py
not run (PC unreachable, scheduled task).
