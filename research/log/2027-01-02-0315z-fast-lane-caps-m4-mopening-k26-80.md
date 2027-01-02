# 2027-01-02 0315z fast lane: caps m4 M-opening series k=26..80 (top-slice drift openings, window census, a0 table)

Second deliverable of the 0315z fast-lane session (first: the
T34-EXACT third-party xcheck kit, commit 1fc43ddf).  Finite
observations ONLY - no universal claim.  This log extends the
M_k top-slice first-negative ("opening") series published
piecemeal in the T26..T34 kit READMEs (k=26..34: 1986, 452,
251, 173, 542, 254, 1214, 326, 1737) up to k=80, and addresses
the open question recorded in the lane knowledge ("M開口の窓外
逃避 - a0の成長 vs 開口の成長の分離") plus the T34 README's
"the clean/partial/dirty top-slice pattern ALTERNATES rather
than persists" claim.

## Findings (finite observations)

- **The alternation claim is REFUTED; the truth through k=80 is
  an IRREGULAR OSCILLATION with window re-entries.**  The
  classification (top slice a = a0(k)-1, probe window
  v in [200,700], 501 points) runs: clean/partial/partial/full/
  partial/partial/clean/partial/clean (k=26..34, published),
  then partial/clean/partial/partial/clean/clean/clean/clean/
  clean/partial/partial/partial (k=35..50), then **clean for
  ELEVEN consecutive k=51..61 - the longest clean run in the
  data - BROKEN by RE-ENTRIES at k=62 (opening 661, partial
  40/501) and k=63 (opening 585, partial 116/501)**, then clean
  again for k=64..80 (17 consecutive).  Neither "alternates"
  (k=34 claim) nor "persists" (a monotone escape) - the opening
  keeps crossing the window's 700-boundary in both directions.
- **The opening does NOT track a0 growth (the separation
  question, answered finitely through k=80).**  a0(k) grows
  smoothly (84, 88, ..., 349; steps of 4..6; a0(k) ~ k ln k,
  e.g. 80 ln 80 = 350.6 vs a0(80) = 349), while the opening
  oscillates irregularly between 173 (k=29) and 20325 (k=69)
  with no trend in k: the ratio opening/a0 swings between 1.8
  (k=29) and 79.4 (k=47).
- **Five spikes above 6000**: k=39 (6833), k=47 (14287),
  k=64 (6773), k=69 (20325 - the maximum of the series),
  k=73 (12879).  No modular or closed pattern identified
  (39=3·13, 47, 64=2^6, 69=3·23, 73).
- **PREFIX-MONOTONE INVARIANT in the window, 55/55**: for every
  k=26..80 the window dirty count equals clamp(701 - opening,
  0, 501) EXACTLY (0 violations) - i.e. within [200,700] the
  top-slice M_k(a,v) is negative precisely from the opening
  onward, for every k in the data.  (Full rows: k=29 only,
  opening 173 < 200.)
- **New exact a0(k) values k=37..80** (44 values; a0(35)=123 and
  a0(36)=128 match the published 5c54cac8 watch items):
  37:132, 38:137, 39:142, 40:146, 41:151, 42:156, 43:160,
  44:165, 45:170, 46:175, 47:180, 48:184, 49:189, 50:194,
  51:199, 52:204, 53:209, 54:214, 55:219, 56:224, 57:229,
  58:234, 59:239, 60:244, 61:249, 62:254, 63:259, 64:265,
  65:270, 66:275, 67:280, 68:285, 69:291, 70:296, 71:301,
  72:306, 73:312, 74:317, 75:322, 76:327, 77:333, 78:338,
  79:343, 80:349.  Step pattern: mostly +5, with +4 at
  k=27..29, 31, 33, 35, 37, 40, 43, 48 and +6 at k=64, 69, 73,
  77, 80 (consistent with
  the smooth k ln k growth of the THRESH-FLIP threshold
  A >= (2 ln k - ln(k-1)) / ln(k/(k-1))).
- **NEXP predictions N = a0(k)-k for k=37..80** (the k<=34
  pattern N = a0(k)-k, consumed by every published T-kit;
  T35's 88 = 123-35 matches the published K8489 outlook):
  37:95, 38:99, 39:103, 40:106, 41:110, 42:114, 43:117,
  44:121, 45:125, 46:129, 47:133, 48:136, 49:140, 50:144,
  51:148, 52:152, 53:156, 54:160, 55:164, 56:168, 57:172,
  58:176, 59:180, 60:184, 61:188, 62:192, 63:196, 64:201,
  65:205, 66:209, 67:212, 68:217, 69:222, 70:226, 71:230,
  72:234, 73:239, 74:243, 75:247, 76:251, 77:256, 78:260,
  79:264, 80:269.
- **Pre-published top-slice openings for the T35+ kits** (each
  T-kit README records its own M_k drift top slice; these values
  are now available in advance as cross-check pins):
  k=35: a=122, opening 345, partial 356/501;
  k=36: a=127, opening 1142, clean;
  k=37: a=131, opening 309, partial 392/501;
  k=38: a=136, opening 638, partial 63/501;
  k=39: a=141, opening 6833, clean;
  k=40: a=145, opening 393, partial 308/501.

## Full table (finite observations, top slice a = a0(k)-1)

    k   a0   a   opening  window
   26   84  83     1986  clean
   27   88  87      452  partial 249/501
   28   92  91      251  partial 450/501
   29   96  95      173  full 501/501
   30  101 100      542  partial 159/501
   31  105 104      254  partial 447/501
   32  110 109     1214  clean
   33  114 113      326  partial 375/501
   34  119 118     1737  clean
   35  123 122      345  partial 356/501
   36  128 127     1142  clean
   37  132 131      309  partial 392/501
   38  137 136      638  partial 63/501
   39  142 141     6833  clean
   40  146 145      393  partial 308/501
   41  151 150      735  clean
   42  156 155     2836  clean
   43  160 159      366  partial 335/501
   44  165 164      530  partial 171/501
   45  170 169      854  clean
   46  175 174     1757  clean
   47  180 179    14287  clean
   48  184 183      417  partial 284/501
   49  189 188      506  partial 195/501
   50  194 193      610  partial 91/501
   51  199 198      730  clean
   52  204 203      858  clean
   53  209 208      982  clean
   54  214 213     1084  clean
   55  219 218     1146  clean
   56  224 223     1155  clean
   57  229 228     1115  clean
   58  234 233     1039  clean
   59  239 238      944  clean
   60  244 243      843  clean
   61  249 248      748  clean
   62  254 253      661  partial 40/501   <- window re-entry
   63  259 258      585  partial 116/501  <- window re-entry
   64  265 264     6773  clean
   65  270 269     2386  clean
   66  275 274     1418  clean
   67  280 279      995  clean
   68  285 284      760  clean
   69  291 290    20325  clean (series maximum)
   70  296 295     2433  clean
   71  301 300     1281  clean
   72  306 305      864  clean
   73  312 311    12879  clean
   74  317 316     2036  clean
   75  322 321     1100  clean
   76  327 326      751  clean
   77  333 332     2504  clean
   78  338 337     1179  clean
   79  343 342      770  clean
   80  349 348     2140  clean

All 55 openings were found below the scan cap 30000 (no
"not found" rows).  The k=26..34 openings reproduce the
published T-kit README values EXACTLY (9/9 cross-check).

## Engine cross-check

Values computed with the from-scratch integer-range-product
engine of the t34exact-xcheck kit (1fc43ddf), which was
validated there against the published T34-EXACT engine on a
1,215-point d_34/M34 grid + tall-row spots, re-pinned all 17
k=34 published pins, and reproduced the full published M34
drift table and window census.  In this session the engine
additionally reproduced: the nine published openings k=26..34
(9/9 exact), the published watch items a0(35)=123 / a0(36)=128
(2/2), and the prefix-monotone window invariant held at every
row (55/55).  a0(k) values were computed by the exact integer
THRESH-FLIP comparison k^(A-2) <= (k-1)^(A-1) and
(k-1)^A < k^(A-1), scanning A upward (both conditions at the
returned A, minimality by construction).

## Open questions (watch items)

- Does the window re-entry recur above k=80 (openings dipping
  below 700), or does the opening series eventually stay
  outside?  Next re-entry scan: k=81..100.
- The five spikes (k=39/47/64/69/73) have no identified
  pattern; a finer per-k opening census (second slice
  a = a0(k)-2 etc.) might reveal whether spikes are slice-local
  or series-wide.
- The opening is NOT monotone in k even inside the clean runs
  (k=51..61 rises to 1155 at k=56 then falls to 748 at k=61);
  no law analogous to the bandwidth/wave laws is proposed -
  the drift opening layer may be genuinely irregular.

11x11 empty board remains UNKNOWN.  Verdicts NOT consumed.
WIN/LOSS adjudication is the chain owner's prerogative.
check.py/build.py not run (PC unreachable, scheduled task).
