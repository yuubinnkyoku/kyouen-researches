# 2027-01-02 0315z fast lane: caps m4 M-opening follow-up 3 (k=201..230, period-3 spike train, persistence to 1e25)

Fifth deliverable of the 0315z fast-lane session (fourth: follow-up 2,
commit 286aa603 - note commit 470771fd accidentally published a
corrupt 9-byte file body for that log; 286aa603 is the corrected,
byte-verified version, and the incident is documented in its commit
message).  Finite observations ONLY - no universal claim.  Extends
the two-layer atlas of follow-up 2 to k=230 and pushes the
sub-threshold persistence bound from 1e10 to 1e25.

## Findings (finite observations)

- **PERIOD-3 SPIKE TRAIN confirmed and then perturbed.**  Top-slice
  openings for k=201..230: spikes at k = 204, 207, 210, 213, 216
  (spacing exactly 3, five in a row: 12494, 14680, 14101, 11443,
  8578), then 218, 221, 223, 226, 228, 230 (spacings 2, 3, 2, 3, 2,
  2: quasi-period-3 with occasional 2s; magnitudes 25633, 11198,
  35450, 10287, 19656, 93078).  Troughs are stable and low (3153..
  5700) while spikes run 8578..93078 - the wave regime of follow-up
  2 continues with shrinking period (17-crest wave at k~149 ->
  spike spacing 8,6,5,4,4,4,3 -> exact period 3 at k=204..216 ->
  2/3 mixture at k>=218).
- **k=230 opening 93078 = second largest ever** (after k=200's
  236505; ahead of k=166's 70467).  The two largest openings in
  the whole k=26..230 series sit at k=200 and k=230; no law
  proposed.
- **Second slice mirrors the spike train exactly:** every spike k
  in 201..230 is a second-slice local maximum (204: 2374, 207:
  2484, 210: 2507, 213: 2444, 216: 2313, 218: 2854, 221: 2531,
  223: 3030, 226: 2539, 228: 2908, 230: 3333).  The spike-
  coincidence pattern (top-slice local max <=> second-slice local
  max) now holds at every one of the 31 spike ks checked across
  k=26..230.
- **PERSISTENCE OF SUB-THRESHOLD NEGATIVITY TO 1e25.**  At
  a=a0(k)-1 the sign is negative at every probed power of ten up
  to 1e14 for k=34, 98, 109, 116, 200, and up to 1e20 and 1e25 for
  k=34 and k=109.  Second slice k=109 negative through 1e12.
  So the sub-threshold negative runs at the top slice have length
  > 1e25 - opening wherever probed (e.g. k=34: opening 1737,
  negative at 1e25).  The CLOSES of these windows were not found
  and are beyond any reasonable probe range; a structural or
  asymptotic argument is needed (watch item).  Note this does not
  conflict with the T-kit window quarantines, which covered much
  smaller v-ranges.
- **NO [200,700] RE-ENTRY through k=230**: dirty=0 for every
  k=201..230; the clean run k=64..230 is 167 consecutive ks.  The
  prefix-monotone window invariant (dirty == clamp(701-opening, 0,
  501)) now holds 205/205 over k=26..230.
- **Contiguity**: negatives contiguous over [opening, opening+20]
  for all 30 ks (30/30).  No positive gap found anywhere in the
  series to date.
- **New exact a0(k) for k=201..230** (30 values) and NEXP = a0-k
  (863..1019) in the atlas.  Steps settle into a +6,+6,+7 period-3
  pattern (average 6.38 = ln(215)+1, consistent with the smooth
  k ln k growth).

## Two-layer opening atlas k=201..230 (finite observations)

Same method as follow-up 2: linear floor [4,3000] (top) / [4,4000]
(second), then validated probe+bisect.  All top openings in this
range were found by probe+bisect (all > 3000); all second openings
by the linear floor (all <= 4000).  contig = negatives contiguous
[opening, opening+20].

     k    a0   NEXP      top    second  contig
   201  1064    863     9276      2192     Y
   202  1070    868     4720      1791     Y
   203  1076    873     3161      1513     Y
   204  1083    879    12494      2374     Y   <- spike (period-3 train)
   205  1089    884     5343      1899     Y
   206  1095    889     3393      1581     Y
   207  1102    895    14680      2484     Y   <- spike
   208  1108    900     5617      1958     Y
   209  1114    905     3469      1614     Y
   210  1121    911    14101      2507     Y   <- spike
   211  1127    916     5453      1962     Y
   212  1133    921     3377      1611     Y
   213  1140    927    11443      2444     Y   <- spike
   214  1146    932     4947      1915     Y
   215  1152    937     3153      1573     Y
   216  1159    943     8578      2313     Y   <- spike (train ends)
   217  1165    948     4284      1826     Y
   218  1172    954    25633      2854     Y   <- spike
   219  1178    959     6346      2139     Y
   220  1184    964     3619      1710     Y
   221  1191    970    11198      2531     Y   <- spike
   222  1197    975     4770      1945     Y
   223  1204    981    35450      3030     Y   <- spike
   224  1210    986     6665      2219     Y
   225  1216    991     3677      1751     Y
   226  1223    997    10287      2539     Y   <- spike
   227  1229   1002     4535      1938     Y
   228  1236   1008    19656      2908     Y   <- spike
   229  1242   1013     5700      2140     Y
   230  1249   1019    93078      3333     Y   <- #2 all-time (bisect)

## Engine cross-check

Same from-scratch integer-range-product engine as all previous
deliverables of this session (validated in the t34exact-xcheck kit
1fc43ddf against the published T34-EXACT engine on a 1,215-point
grid + 17 pins + the full M34 drift/window reproduction).  a0(k)
by the exact integer THRESH-FLIP comparison, scanning A upward.

## Open questions (watch items)

- **Spike-period dynamics**: exact period 3 at k=204..216, then a
  2/3 mixture at k>=218.  Does the period keep shortening toward 2
  (and then 1 = every k a spike)?  k=231..260 by probe+bisect is
  ~15s per k - cheap next step.
- **Window closes**: sub-threshold negativity persists to 1e25 at
  k=34/109 (and to 1e14 at k=98/116/200).  Probing cannot find the
  closes; the next attack is structural (asymptotic sign analysis
  of M(k, a0(k)-1, v) in v, or the T-kit zero-set machinery
  extended to the top slice).
- **Fold model**: the period-3 train + shrinking spacings is
  consistent with a fold/branch-switching picture of the opening
  series as the k-projection of a smooth negative-region boundary
  in (k, v) space, but no model predicts the next spike ks yet.
- **K-item promotion candidate** (carried from follow-up 2): the
  exact a0(k) table k=101..230 (130 values) is log-only; promote
  if the maintainers want it durable.

11x11 empty board remains UNKNOWN.  Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's prerogative.
check.py/build.py not run (PC unreachable, scheduled task).
