# 2027-01-02 0315z fast lane: caps m4 M-opening follow-up 2 (k=101..200, probe+bisect method, wave regime, new series max 236505 at k=200)

Fourth deliverable of the 0315z fast-lane session (first: T34-EXACT
third-party xcheck kit, commit 1fc43ddf; second: M-opening series
k=26..80 log, commit d755d411; third: follow-up 1 k=81..100 +
two-layer atlas, commit f7bdecf4).  Finite observations ONLY - no
universal claim.  Resolves the follow-up-1 watch items (next spike
scan k=101..130; re-entry recurrence; second-slice wave law) and
extends the two-layer atlas to k=200.

## Headline findings (finite observations)

- **NEW SERIES MAXIMUM opening 236505 at k=200** (a=1057,
  a0(200)=1058).  Sign bracket: + at v=200000, - at v=300000;
  first negative located at v=236505 by the probe+bisect method
  (validated below, independently re-derived with a second probe
  grid).  1.47x k=109's 160433, 6.8x k=98's 34632 (the maximum
  known at the end of follow-up 1).
- **k=109 MEGA-OPENING 160433 - the first opening to escape a fixed
  scan cap.**  The initial k=101..130 sweep (cap 80000) returned
  "not found" at k=109; a FULL LINEAR SCAN from v=4 to 400000 found
  the first negative at v=160433 (signs: + at 160431, 160432; -
  from 160433 through 160436; + at 1e5, - at 2e5).  This is an
  exact first-negative value (no bisection assumption).  Lesson
  (repeat of follow-up 1): fixed caps fail at exactly the most
  interesting ks; motivated the method below.
- **PROBE+BISECT OPENING FINDER (new method, validated).**  Log-
  spaced sign probes, then bisection between the last + and first
  - probe.  Rests on the prefix property (negatives contiguous
  from the opening over the probed range).  Validation:
  reproduces ALL 105 known top-slice openings k=26..130 (from full
  linear scans, incl. the 160433 deep scan) and ALL 105 known
  second-slice openings, exactly, in 1.5s total (~200x faster
  than the original linear scans).  Independent re-derivation
  with a second, differently-placed 19-point probe grid
  reproduced 13 selected openings incl. every mega/spike k
  (98, 109, 116, 132, 149, 166, 174, 180, 185, 189, 193, 197,
  200): 13/13 exact.  Caveats: (i) a positive gap below the first
  negative probe would make bisection return a later boundary -
  no gap was found anywhere it was checked (see contiguity
  below), but the check is finite; (ii) the first validation run
  reported one "mismatch" at (k=101, second slice) which was a
  TRANSCRIPTION ERROR in my validation harness (I miscopied 587
  from neighbor k=106; the true linear-scan value is 601).  After
  correction: 105/105.  Lesson: validation harnesses need
  copy-free data feeds (read results, never retype them).
- **WAVE REGIME above k~131 (structural change in the top slice).**
  k=133..149: smooth exponential climb 1672 -> 22878 (ratio
  ~x1.18/k); k=149..165: smooth descent 22878 -> 2365 (~x0.87/k);
  then an accelerating spike train at k = 166, 174, 180, 185,
  189, 193, 197, 200 (spacings 8, 6, 5, 4, 4, 4, 3; magnitudes
  70467, 25227, 18559, 16765, 39517, 41549, 19025, 236505) with
  smooth exponential decays between spikes (~x0.72-0.74/k, e.g.
  167:15555 -> 173:2486, 175:9416 -> 179:2590).  Below k~131 the
  top slice was irregular with isolated spikes; the wave regime
  is new.  A fold/branch-switching interpretation (the opening
  series as the k-projection of a smooth negative-region boundary
  in (k, v) space, spikes = branch jumps) is plausible but
  UNPROVEN.
- **SECOND SLICE MIRRORS THE WAVES for k=131..200** (regime change
  from k<=100, where the layers decoupled at spikes, ratio down to
  0.024): sec(k) climbs 1308 -> 1752 (k=131..149), descends to
  1133 (k=165), and spikes at the SAME ks as the top slice (166:
  2139, 174: 2153, 180: 2177, 185: 2222, 189: 2475, 193: 2550,
  197: 2436, 200: 2821).  Every top-slice local maximum checked
  (12 isolated spikes k<=130 + 8 wave spikes + the k=149/150
  crest) is also a second-slice local maximum: the spike-
  coincidence pattern now holds at every spike checked, and in
  the wave regime the top/second ratio varies smoothly ~5-13x.
- **PERSISTENCE of sub-threshold negativity to v=1e10.**  At
  a=a0(k)-1 the negative run persists to v=1e10 for k=34, 98,
  109, 116 (sign - at 1e5..1e10, all four; k=109 + at 1e5 then -
  1e6..1e10, consistent with opening 160433).  Second slice k=109
  negative through 1e8.  So wherever probed, the sub-threshold
  negative sets are windows of length > 1e10 - opening; their
  CLOSES are unknown (the T34-EXACT kit's window quarantine
  covered a much smaller v-range - no conflict, new information).
- **CONTIGUITY (prefix property) checks passed everywhere probed:**
  second slices k=26..130 contiguous over [opening, 4000] (105/105);
  top slice k=101 contiguous over [1343, 1943]; top+second
  k=131..200 contiguous over [opening, opening+20] (70/70).  No
  positive gap inside a negative run was found anywhere.
- **NO [200,700] RE-ENTRY through k=200.**  dirty=0 for every
  k=101..200; the clean run k=64..200 is 137 consecutive ks.  The
  prefix-monotone window invariant (dirty == clamp(701-opening, 0,
  501)) now holds 175/175 over k=26..200.
- **New exact a0(k) for k=101..200** (100 values; extends the
  k=37..100 tables of the previous deliverables) and NEXP = a0-k,
  in the atlas below.  Steps +5/+6 below k~166, +6/+7 above
  (ln(200)+1 = 6.6, consistent with the smooth k ln k growth).

## Two-layer opening atlas k=101..200 (finite observations)

Top = first negative of M(k, a0(k)-1, v); second = first negative
of M(k, a0(k)-2, v).  Method: k=101..130 linear scan (cap 80000
top / 4000 second; k=109 top by full linear scan to 400000);
k=131..200 hybrid: linear floor [4,3000] (top) / [4,4000] (second),
then validated probe+bisect to 1e9.  Top openings <= 3000 in
k=131..200 (k=133,134,135,136,137,163,164,165,172,173) and all
second openings are linear-verified; all other top openings rest
on the validated bisection.  contig = negatives contiguous
[opening, opening+20].

     k    a0   NEXP      top    second  contig
   101   464    363     1343       601     Y
   102   470    368     2583       775     Y
   103   476    373    20209      1066     Y   <- spike
   104   481    377     1655       673     Y
   105   487    382     3464       866     Y
   106   492    386     1186       587     Y
   107   498    391     1825       718     Y
   108   504    396     3713       908     Y
   109   510    401   160433      1212     Y   <- mega (linear)
   110   515    405     1772       726     Y
   111   521    410     3144       894     Y
   112   527    415    11675      1144     Y   <- spike
   113   532    419     1554       701     Y
   114   538    424     2349       835     Y
   115   544    429     4537      1019     Y
   116   550    434    36955      1287     Y   <- spike
   117   555    438     1711       752     Y
   118   561    443     2480       879     Y
   119   567    448     4297      1044     Y
   120   573    453    13781      1270     Y   <- spike
   121   578    457     1593       747     Y
   122   584    462     2093       848     Y
   123   590    467     2968       972     Y
   124   596    472     4876      1125     Y
   125   602    477    12213      1321     Y   <- spike
   126   607    481     1579       766     Y
   127   613    486     1930       847     Y
   128   619    491     2435       938     Y
   129   625    496     3218      1044     Y
   130   631    501     4586      1166     Y
   131   637    506     7561      1308     Y
   132   643    511    18823      1475     Y
   133   648    515     1672       820     Y   <- wave climb starts
   134   654    520     1906       878     Y
   135   660    525     2187       939     Y
   136   666    530     2527      1003     Y
   137   672    535     2942      1070     Y
   138   678    540     3454      1139     Y
   139   684    545     4092      1210     Y
   140   690    550     4895      1281     Y
   141   696    555     5913      1353     Y
   142   702    560     7214      1422     Y
   143   708    565     8875      1489     Y
   144   714    570    10977      1552     Y
   145   720    575    13559      1609     Y
   146   726    580    16534      1659     Y
   147   732    585    19555      1700     Y
   148   738    590    21934      1731     Y
   149   744    595    22878      1752     Y   <- wave crest
   150   750    600    22042      1762     Y
   151   756    605    19824      1761     Y
   152   762    610    17000      1750     Y
   153   768    615    14206      1729     Y
   154   774    620    11759      1699     Y
   155   780    625     9739      1661     Y
   156   786    630     8117      1618     Y
   157   792    635     6826      1570     Y
   158   798    640     5798      1518     Y
   159   804    645     4973      1463     Y
   160   810    650     4307      1407     Y
   161   816    655     3763      1351     Y
   162   822    660     3315      1295     Y
   163   828    665     2942      1240     Y
   164   834    670     2630      1186     Y
   165   840    675     2365      1133     Y   <- wave trough
   166   847    681    70467      2139     Y   <- wave spike
   167   853    686    15555      1945     Y
   168   859    691     8601      1777     Y
   169   865    696     5880      1631     Y
   170   871    701     4432      1503     Y
   171   877    706     3535      1390     Y
   172   883    711     2926      1290     Y
   173   889    716     2486      1201     Y
   174   896    722    25227      2153     Y   <- wave spike
   175   902    727     9416      1894     Y
   176   908    732     5742      1686     Y
   177   914    737     4107      1516     Y
   178   920    742     3183      1375     Y
   179   926    747     2590      1256     Y
   180   933    753    18559      2177     Y   <- wave spike
   181   939    758     7638      1874     Y
   182   945    763     4783      1642     Y
   183   951    768     3468      1458     Y
   184   957    773     2713      1310     Y
   185   964    779    16765      2222     Y   <- wave spike
   186   970    784     6925      1879     Y
   187   976    789     4346      1625     Y
   188   982    794     3158      1429     Y
   189   989    800    39517      2475     Y   <- wave spike
   190   995    805     8631      2031     Y
   191  1001    810     4827      1720     Y
   192  1007    815     3341      1490     Y
   193  1014    821    41549      2550     Y   <- wave spike
   194  1020    826     8354      2059     Y
   195  1026    831     4630      1725     Y
   196  1032    836     3196      1482     Y
   197  1039    842    19025      2436     Y   <- wave spike
   198  1045    847     6550      1966     Y
   199  1051    852     3947      1647     Y
   200  1058    858   236505      2821     Y   <- SERIES MAX (bisect)

All k=26..100 rows reproduce the follow-up-1 atlas exactly; the
k=101..130 rows come from this session's linear scans; k=131..148
were computed twice (timed-out first pass + rerun) with identical
results (internal consistency 18/18).

## Method note: probe+bisect opening finder

1. Linear floor scan [4, L] (L=3000 top / 4000 second) - catches
   all low openings exactly.
2. Log-spaced probes (3e3, 1e4, 3e4, 1e5, ... 1e9) until the
   first negative probe; record the bracket (+p_lo, -p_hi).
3. Bisection to the boundary; return hi (first negative, GIVEN
   the prefix property on [p_lo, p_hi]).
Validation: 105/105 top + 105/105 second exact vs linear scans;
13/13 independent re-derivation with a different probe grid;
contiguity spot checks 70/70 over k=131..200 and 105/105 second
slices over [opening, 4000].  Recommended as the default for all
future opening scans in this family; keep the linear floor and
record brackets.  Failure mode (unobserved): a positive gap inside
[p_lo, p_hi] would relocate the boundary; the dirty-window
invariant and all contiguity checks bound this risk empirically,
not provenly.

## Engine cross-check

Same from-scratch integer-range-product engine as the previous
deliverables (validated in the t34exact-xcheck kit 1fc43ddf
against the published T34-EXACT engine on a 1,215-point grid +
17 pins + the full M34 drift/window reproduction).  a0(k) by the
exact integer THRESH-FLIP comparison, scanning A upward.

## Open questions (watch items)

- **k>200 extension is now cheap** (~0.1-1s per k by probe+bisect
  vs minutes by linear scan).  Expect the wave regime to continue;
  watch whether the spike spacing keeps shrinking (8, 6, 5, 4, 4,
  4, 3, ...) and whether another mega appears near k~200-260.
- **Where do sub-threshold windows CLOSE?**  Negativity at
  a=a0(k)-1 persists to 1e10 wherever probed (k=34, 98, 109,
  116).  The closes are the missing half of the window structure;
  sign probes at 1e11..1e14 are cheap and would extend the
  persistence bound or find the closes.
- **Quantify the wave law.**  Climb ratio ~x1.18/k, descent
  ~x0.87/k (k=133..165 wave); inter-spike decays ~x0.72-0.74/k.
  Is the accelerating spike train (spacing 8->3) the sampling of
  a smooth fold in (k, v) space?  A branch-switching model would
  predict the next spike ks; testable at k=201..230.
- **Layer-correlation regime change:** decoupled for k<=100
  (ratio down to 0.024 at spikes), strongly correlated for
  k=131..200 (smooth 5-13x).  Where and why does it switch?
- **K-item promotion candidate:** the exact a0(k) table k=101..200
  (100 values, two-engine-validated engine, exact integer
  threshold) is log-only here; promote to a knowledge item if
  the maintainers want it durable (K number to be taken fresh at
  push time per the first-come convention).

11x11 empty board remains UNKNOWN.  Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's prerogative.
check.py/build.py not run (PC unreachable, scheduled task).
