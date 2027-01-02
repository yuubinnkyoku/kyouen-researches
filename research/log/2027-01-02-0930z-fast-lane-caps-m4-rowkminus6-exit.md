# 2027-01-02 0930z fast lane (second deliverable): caps m4 row k-6 exit law + family law j=9 (K8520 proved, K8521 computed) - t6 closed form, B0inc6 spike 738 at k=14, exit==N6* 49/49, count-8 dips at five different depths {37,40,50,59,60}, six-row staircase, j=9 out-of-sample confirmation, general no-tie lemma

Second deliverable of this fast-lane execution (after K8518/K8519,
commit 0df8eb0b).  Riding the same engine bridge, this closes the
row k-6 stage-2 kit and confirms the family law's j=9 prediction.

## Headline results

1. **H1 t6 closed form**:
   t_{k-6,6} = 4(k-6)(k-1)^{k-1}/(k^{k-5} D6(k)),
   D6 = 4k^5+k^4+k^3+k^2+k+1, base-free, verified k = 9..60 at
   three bases per k (the j=6 member of the K8519 family law,
   independently re-verified).
2. **H2 B0inc6 chain table**: t_0 < ... < t_6 from B0inc6(k)
   upward, k = 14..60.  SPIKE at k=14: B0inc6(14) = 738 (the
   chain heals STEP BY STEP from the top as B grows: `-----+`
   at B=20, `----++` at B=200, `--++++` at B=500, complete at
   738 - found only after extending the search past B=300;
   the first discovery scan to B=300 reported "no chain base").
   Then 154, 93, 70, 59, 53, 49, minimum PLATEAU 47 at
   k=21..24, rising to 108 at k=60.  k = 9..13: t_6 < t_5 at
   every recorded base (the j=6 reversal window).
3. **H3 dominance shift-law extension**: t_j > t_{j-1} from
   k = 14 (j=6), 17 (j=7), 19 (j=8), 21 (j=9) - the j=8 and
   j=9 windows are NEW.  Shift-law table j=3..9:
   6, 9, 12, 14, 17, 19, 21 (steps +3, +3, +2, +3, +2, +2).
4. **H4 no-tie D4''' (hand)**: k^{N+k-6} D6(k) = 4(k-6)(k-1)^{N+k-1}
   has no integer solutions: gcd forces k^{N+k-6} | 4(k-6), but
   k^{N+k-6} >= k^2 > 4(k-6) since k^2-4k+24 > 0.
5. **H5 exit law (hand under the chain)**: row k-6 fails exactly
   on N < N6*(k) = min{N: k^{N+k-6} D6(k) > 4(k-6)(k-1)^{N+k-1}}.
   Canonical bases: exit == N6* for ALL k = 12..60 (49/49;
   k=19..60 theorem instances; k=12..18 model facts - k=12..16
   full-band jump past the row max t_0, k=17,18 row max t_6 but
   canonical < B0inc6).  k = 9, 10, 11: exit = N6*+1.
6. **H6 count-8 census**: dips only at N6*-1: k=37 (89, count 5),
   40 (100, 2), 50 (138, 4), 59 (174, 1), 60 (178, 6) - FIVE
   dips at FIVE DIFFERENT depths (row k-5 had only 3 and 4),
   with k=59,60 CONSECUTIVE.  Band membership machine-verified:
   5 ⟺ (t_1,t_2), 4 ⟺ (t_2,t_3), 2 ⟺ (t_4,t_5), 1 ⟺ (t_5,t_6),
   6 ⟺ (t_0,t_1).
7. **H7 segments + six-row staircase**: on [N6*, N5*) the
   failing set is {k-1:3, k-2:4, k-3:5, k-4:6, k-5:7} with the
   ONLY exceptions the PUBLISHED K8518 row k-5 dip points
   k = 31, 35, 44, 51, 59 (they land inside the new segment;
   no new exceptions).  Staircase N6* <= N5* <= N4* <= N3 <=
   N2 <= NEXP at every k = 9..60; the step t_6 < t_5 is
   hand-proved for all k >= 2 (Delta_6 > 0, K8519 component 5).
8. **H8 family law j=9 (K8521)**: the c_9=11, e_9=2 prediction
   of K8519 is CONFIRMED out-of-sample on the full slot domain
   k = 10..60 (three bases per k, first fit at k=10).
   Delta_9 = 5(k-7)D9 - 11k(k-9)D8 EQUALS the staircase-gap
   family form 54k^8+18(k^7+...+k^2)+29k-80 (exact identity),
   positive k = 10..200, hand-positive all k >= 2.  So the
   deepest NINE rows' top thresholds form a strict staircase
   for every k >= 10, given the formula.
9. **General no-tie lemma (hand, new)**: for ANY family row
   (1 <= j <= k-1, k >= 3, N >= 1) with c_j <= j+2, the tie
   equation has no solutions: Euclid gives
   k^{N+k-j} <= c_j(k-j) <= (j+2)(k-j) <= (k+2)^2/4 < k^2 <=
   k^{N+k-j}.  This generalizes D4' (j=4), D4'' (j=5) and
   D4''' (j=6) in one stroke; conditional on the family
   formula (unconditional for j <= 5 where the forms are
   published).
10. **H9 published-data cross-check**: the published k58/59/60
    prelim ANATOMY row k-6 exits equal N6* at all three k
    (170, 175, 179), 3/3.

## Verification

Kit `caps-m4row-rowkminus6-exit-20270102`: P0 (blob-pinned T35
engine) + X1 extended-Newton bridge (96 points) + G1..G8 + H9,
186,978 checks ALL PASS, ~37 s, byte-identical rerun, tamper
6/6.  Report in output/rowkminus6_exit_report.json,
MANIFEST.sha256 alongside.

## Workflow note

Discovery first, freeze second: a scratch scan (not a repo
artifact) produced the B0inc6 table, the dip census, the
segment exceptions and the j=9 confirmation; the kit then
re-derives everything with frozen expectations (fail-closed).
The k=14 spike (738) was found only after the discovery scan's
search window was extended past B=300 - a reminder that "no
chain base" claims are always relative to the searched range.

## Not claimed

- B0inc6(k) closed form beyond the table; base-free hand proof
  of the dominance windows; count-8 domain threshold B6(k)
  (sextic single-crossing, open).
- Exit law outside the chain domain (k=9..11 canonical exits
  are model facts; k=12..18 too, canonical < B0inc6).
- Family law beyond k = 60 or j >= 10 (c_10 = 6, e_10 = 1 is
  the next prediction, unverified).
- 11x11 status UNKNOWN; verdicts not consumed.  check.py /
  build.py not run (PC unreachable this session).

## Next candidates (fast lane)

- j=10 family verification (c_10=6, e_10=1) on the slot domain
  k = 11..60; row k-7 exit law (t7 closed form from the family,
  B0inc7 chain, count-9 census).
- Dominance shift-law hand derivation from the family forms
  (the window boundaries 6,9,12,14,17,19,21 vs the Delta_j /
  D_j polynomials).
- xcheck lanes for K8501/K8503/K8505/K8506/K8507.

## Session context

0930z fast-lane run, second deliverable.  HEAD at push time
re-checked; K8520/K8521 confirmed free on latest main before
push.
