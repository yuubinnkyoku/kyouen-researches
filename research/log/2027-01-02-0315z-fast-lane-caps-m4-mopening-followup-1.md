# 2027-01-02 0315z fast lane: caps m4 M-opening follow-up 1 (k=81..100, spike slice-locality, two-layer atlas)

Third deliverable of the 0315z fast-lane session (first: the T34-EXACT
third-party xcheck kit, commit 1fc43ddf; second: the M-opening series
k=26..80 log, commit d755d411).  Finite observations ONLY - no
universal claim.  This log resolves the two watch items of the
second deliverable and extends the series to k=100.

## Findings (finite observations)

- **NO window re-entry above k=63 through k=100.**  The top-slice
  openings for k=81..100 are 1065, 5688, 1503, 866, 2143, 1032,
  2986, 1178, 3815, 1274, 4137, 1296, 3733, 1245, 2981, 1143,
  2273, 34632, 1732, 5144 - ALL above 700, so the [200,700]
  window is clean for every k=64..100 (37 consecutive clean
  rows; among k=51..100 only k=62 and k=63 have openings <= 700).
- **NEW SERIES MAXIMUM at k=98: opening 34632** (a=447,
  a0(98)=448) - 1.7x the previous max k=69 (20325).  Found ABOVE
  the 30000 scan cap of the second deliverable (lesson: scan
  caps must grow with k; 40000 used here).  The prefix-monotone
  window invariant (dirty == clamp(701-opening, 0, 501)) extends
  75/75 over k=26..100.
- **SPIKES ARE TOP-SLICE-LOCAL, and the spike ks are local maxima
  in BOTH layers.**  Second-slice (a=a0(k)-2) openings at the
  spike ks are mild local highs - k=39: 255 (neighbors 134/161),
  k=47: 345 (193/214), k=64: 519 (463/415), k=69: 610 (507/432),
  k=73: 649 (518/430), k=98: 1017 (708/657) - while the top slice
  spikes 10-30x above its neighbors.  The irregularity is
  AMPLIFIED in, but not exclusive to, the top slice; the spike
  locations coincide across the two layers (a k-dependent
  driver, amplified by the top slice's proximity to the
  THRESH-FLIP base).
- **THE SECOND-SLICE SERIES IS FAR MORE REGULAR than the top
  slice.**  Second-slice openings run 83..1017 over k=26..100
  with a slow wave-like growth (min 83 at k=29, max 1017 at
  k=98; local peaks at k=47/57/64/69/73/80/82/87/89/91/93/95/97/
  98/100, troughs between), versus the top slice's 173..34632
  with no trend.  The ratio second/top-slice opening ranges from
  0.024 (k=47: 345/14287) to 0.496 (k=79: 382/770): the two
  layers decouple exactly when the top slice spikes.
- **New exact a0(k) values k=81..100** (20 values; continues the
  k=37..80 table of the second deliverable): 81:354, 82:360,
  83:365, 84:370, 85:376, 86:381, 87:387, 88:392, 89:398,
  90:403, 91:409, 92:414, 93:420, 94:425, 95:431, 96:436,
  97:442, 98:448, 99:453, 100:459.  Steps: +5/+6 alternating
  irregularly with +6 dominating above k=85 (consistent with the
  smooth k ln k growth; ln(100)+1 = 5.6).
- **NEXP predictions N = a0(k)-k for k=81..100**: 273, 278,
  282, 286, 291, 295, 300, 304, 309, 313, 318, 322, 327, 331,
  336, 340, 345, 350, 354, 359.

## Two-layer opening atlas k=26..100 (finite observations)

    k    a0   top(a0-1)  second(a0-2)
   26    84       1986        129
   27    88        452        110
   28    92        251         95
   29    96        173         83
   30   101        542        131
   31   105        254        105
   32   110       1214        166
   33   114        326        124
   34   119       1737        190
   35   123        345        134
   36   128       1142        193
   37   132        309        135
   38   137        638        181
   39   142       6833        255   <- spike
   40   146        393        161
   41   151        735        205
   42   156       2836        268
   43   160        366        166
   44   165        530        198
   45   170        854        237
   46   175       1757        285
   47   180      14287        345   <- spike
   48   184        417        193
   49   189        506        214
   50   194        610        236
   51   199        730        257
   52   204        858        277
   53   209        982        295
   54   214       1084        310
   55   219       1146        321
   56   224       1155        328
   57   229       1115        331
   58   234       1039        330
   59   239        944        325
   60   244        843        317
   61   249        748        306
   62   254        661        294   <- window re-entry
   63   259        585        282   <- window re-entry
   64   265       6773        519   <- spike
   65   270       2386        463
   66   275       1418        415
   67   280        995        373
   68   285        760        338
   69   291      20325        610   <- spike
   70   296       2433        507
   71   301       1281        432
   72   306        864        375
   73   312      12879        649   <- spike
   74   317       2036        518
   75   322       1100        430
   76   327        751        367
   77   333       2504        569
   78   338       1179        458
   79   343        770        382
   80   349       2140        571
   81   354       1065        453
   82   360       5688        708
   83   365       1503        531
   84   370        866        424
   85   376       2143        609
   86   381       1032        469
   87   387       2986        680
   88   392       1178        507
   89   398       3815        735
   90   403       1274        535
   91   409       4137        766
   92   414       1296        548
   93   420       3733        770
   94   425       1245        548
   95   431       2981        749
   96   436       1143        536
   97   442       2273        708
   98   448      34632       1017   <- spike, series max
   99   453       1732        657
  100   459       5144        891

All top-slice values k=26..80 reproduce the second deliverable's
table exactly (75/75 internal consistency; the k=26..34 rows
also match the published T-kit READMEs 9/9).  Second-slice
openings all found below the 4000 scan cap.

## Engine cross-check

Same from-scratch integer-range-product engine as the second
deliverable (validated in the t34exact-xcheck kit 1fc43ddf
against the published T34-EXACT engine on a 1,215-point grid +
17 pins + the full M34 drift/window reproduction).  a0(k) by the
exact integer THRESH-FLIP comparison, scanning A upward.

## Open questions (watch items)

- Spike locations now: k=39, 47, 64, 69, 73, 98 (top-slice
  opening > 6000).  The gap 73 -> 98 is the longest spike-free
  run; no modular pattern yet.  Next spike scan: k=101..130
  (scan cap >= 50000).
- Do window re-entries recur above k=100?  The clean run
  k=64..100 is 37 consecutive; the second-slice series suggests
  slow waves - a re-entry needs a top-slice opening < 700, which
  has not occurred since k=63.
- The second-slice series' own wave structure (local peaks
  spaced ~3-8 k apart, growing baseline) has no proposed law;
  a third-slice atlas would show whether the wave moves down the
  slices or is k-global.

11x11 empty board remains UNKNOWN.  Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's prerogative.
check.py/build.py not run (PC unreachable, scheduled task).
