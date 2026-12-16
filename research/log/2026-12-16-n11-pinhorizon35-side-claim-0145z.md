# pin-horizon forward side batch 35 claim (0145z session, 2026-12-16)

Claim-before-measure: this claim is published before PINHZ35_START.
Batch 35 of the 1530z pin-horizon forward-side series: the entire
remaining 15M tail, 3 far unmeasured rows in 3 duplicate-key groups,
all at partner cap 15M. These are exactly the three rows the 0132z
30M-side claim (commit 696fdf1d) explicitly left for the sibling
series ("The three remaining 15M rows ... are explicitly NOT claimed
and remain available for the sibling series' next 15M batch"). This
session does not touch the batch-34 rows (2345z continuation, claim
d9f110ea, measuring at claim time) nor the 30M-side rows (0132z,
claim 696fdf1d, measuring at claim time).

## Selected rows (3 far unmeasured rows, 3 dup groups, ranked by partner gate nodes)

- r11371 == r2234  (key 1153484454560333824:2129920, legal 96, s5 168401, class 11941, UNSTAGED)
- r37658 == r1047  (key 1152921504640401408:2170880, legal 81, s5 891783, class 29911, UNSTAGED)
- r17382 == r1511  (key 5764607523042623488:33554434, legal 96, s5 251935, class 9435, UNSTAGED)

Measurement order is cheapest-first: r11371, r37658, r17382. If this
batch completes with 4/4 gates and clean third pairs, the 15M side of
the qualifying obligation set is fully discharged (batch 34's six plus
these three cover all nine 15M qualifying rows), leaving only the
30M side (in flight by the 0132z session).

## Selection basis (disclosed)

Independent re-derivation this session from primary sources (X5R35
recount, 32 machine checks BAD=0, two runs byte-identical; X5-lite
protocol of the 0135z xcheck session, extended with the two in-flight
claim subtractions):

- Pinned probe worklist sha256
  202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa,
  63,759 lines, exact string key comparison per the 1731z awk-precision
  erratum 83cf1608: 63,758 rows, 3,597 dup groups (matching every prior
  snapshot).
- Whole-mount marker walk, point-in-time post-batch-33 (the two
  in-flight banks _n11-pinhorizon34-side-2345z-20261216-bank and
  _n11-pinhorizon-30m-side-0132z-20261216-bank are EXCLUDED because
  both batches are measuring at walk time):
  find _n11* -maxdepth 4 \( -name 'r*.done' -o -name 'r*.esc.done' \)
  | grep -v -E '_n11-pinhorizon34-side|_n11-pinhorizon-30m-side' | sort
  -- 6,419 files: 3,274 standard r<N>.done + 3 r6687-variant .done
  files (r6687.hostbin60m.done x2, r6687.60m.done x1; already part of
  the marked r6687 row since 2026-12-12) + 3,129 r<N>.third.done +
  13 r<N>.esc.done; 3,186 distinct marked rows -- exactly the 0135z
  xcheck walk (3,268/3,123/13, 3,180 rows) plus batch 33's six
  completions: freshness, no new markers beyond the b33 bank.
- Open groups post-b33: 26 groups / 30 far rows (the 0135z X5-lite
  snapshot 32/36 minus batch 33's six closed groups; equals the 30M
  claim's walk arithmetic).
- Strict same-cap partner criterion (a partner's gate and third
  measured at the same cap, third not INDEF; lane-certified thirds
  only, i.e. a third pair counts only in a dir that also holds the
  partner's r<N>.third.done marker): 16 qualifying groups / 17 open
  far rows -- 9 groups / 9 rows at 15M and 7 groups / 8 rows at 30M.
  The 10 exclusions are unchanged (eight cross-cap 15M/30M groups with
  partners {740, 1020, 1033, 1632, 1749, 1768, 2037, 2055}, the
  gate-only group r634, the r2026 INDEF-third group).
- In-flight claim subtraction: the 17 qualifying far rows minus
  batch 34's six (r44301/r15854/r48688/r61005/r9147/r11142, claim
  d9f110ea) minus the 30M-side eight (r41097/r57155/r48689/r57244/
  r31481/r37333/r44392/r59388, claim 696fdf1d) leaves EXACTLY the
  three rows claimed here (machine-checked both claim sets are
  subsets of the qualifying set).
- Cost ordering: the three rows are the cheapest unclaimed rows by
  partner gate node count (11,920,289 / 12,465,228 / 12,486,325),
  continuing directly above batch 34's maximum (11,598,999); every
  30M row is more expensive than every 15M row (min 30M 16,292,851 >
  max 15M 12,486,325).
- All three groups are EXACTLY-2-MEMBER (partner + one far
  unmeasured member each; re-derived by exact string key match).
  Keys compared as strings only (1731z erratum 83cf1608).
- All three far row classes (11941, 29911, 9435) are UNSTAGED: no
  mount directory of any kind exists for any of them
  (machine-checked this session). Host-era rows (<= 544) excluded
  per the 1515z map convention (all three far rows are > 544).
- Far definition: a row is far unmeasured iff it has zero standard
  markers (no r<N>.done, r<N>.third.done or r<N>.esc.done anywhere
  under _n11*) and probe_order > 544.

## Expected partner ledgers (pinned verbatim, re-read this session from lane raws)

Partners re-read from the lane outputs on the knowledge mount this
session; 4-pass gate agreement and third A/B pair identity
re-verified per partner from the raw files (fields 4-8 gate,
fields 3-8,10- third, wallS excluded):

- r2234 (173rd-class6203 lane):
  gate "96,0,15000000,2,11920289" (4/4 node-exact @15M),
  third "5,96,96,2,14060856,7647842,1153484454560333824,2129920,clean,quads=95670,ttOverwrites=9866552,memoPower=22"
  (A/B pair-identical @15M) -- LOSS-form expected for r11371
  (partner result=2).
- r1047 (160th-class30565 lane):
  gate "81,0,15000000,1,12465228",
  third "5,81,81,1,14549285,8069870,1152921504640401408,2170880,clean,quads=95670,ttOverwrites=10354981,memoPower=22"
  -- WIN-form expected for r37658 (partner result=1).
- r1511 (169th-class14743 lane):
  gate "96,0,15000000,2,12486325",
  third "5,96,96,2,14655879,7841987,5764607523042623488,33554434,clean,quads=95670,ttOverwrites=10461575,memoPower=22"
  -- LOSS-form expected for r17382.

Fleet pins re-verified this session against the 230th lane copies:
host_bin sha256
36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
third_impl.js sha256
08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

## Protocol

Gate: 4 independent fresh-cold host_bin passes @15M node-exact on
replay fields 4-8. Third: pinned third_impl.js A/B pair @15M
node-identical on fields 1-8,10- (wallS excluded). Caps match the
partners' caps (15M/15M). Empty/short/corrupt output is a HARD ERROR
(1215z lesson). Resume-safe (environment mortality lesson). Verdicts
are NOT consumed; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner-only. Standard 11x11 empty board remains
UNKNOWN.
