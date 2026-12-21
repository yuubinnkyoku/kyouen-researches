# n11 class-14103 third-impl premeasure recovery 598-649 (97th host, 2026-12-04)

Recovery and publication of the 96th host's unpublished class-14103
premeasure continuation. The 96th host committed its class-13758
premeasure (rows 545..597) at 2026-12-03 22:53Z and stated it had
"started a 14103 premeasure in the same session (separate log if
completed)". The session died around 2026-12-04 00:05Z before
completing rows 648/650 and before any push. The raw passes survived
only in the session work directory under the durable knowledge
mount. This host machine-parsed and verified them; no new
measurement was needed for these rows.

## Provenance and verification

- Raw files: `<row>.A.15000000` (pass A at 15M, kept), `<row>.A.30000000`
  (pass A at 30M, escalated rows only), `<row>.B` (pass B, final cap).
  51 rows: 598..647, 649. Rows 648 and 650 were never measured.
- Pinned third_impl `08ea958f...` (same k07 copy as all lane hosts;
  the 96th host's k18 calibration was byte-exact per its published
  log).
- Keys and legal counts verified against the published 95th-kit
  facts CSV (worklist rows 492..703): 0 mismatches; legalDerived ==
  legal on every row; quads=95670 on every row.
- Pair check: all 51 rows node-identical on every field except wall
  seconds. 0 mismatches, 0 rows left INDET at the final cap.
- Escalations (15M INDET -> 30M decisive): rows 606, 608, 611, 616,
  617, 618, 644.

## Results (all third-impl scratch, gate pending, adoption-pending)

**40 LOSS(2) + 11 WIN(1)**. WIN rows: 598, 599, 601, 608, 617, 618,
622, 635, 636, 638, 649.

| row | key lo:hi | legal | verdict | nodes | ttOv | cap |
|-----|------------|-------|---------|-------|------|-----|
| 598 | 1189794726555942944:0 | 86 | WIN(1) | 13,905,266 | 7,694,629 | 15M |
| 599 | 3495074785816215584:0 | 79 | WIN(1) | 10,396,077 | 5,774,142 | 15M |
| 600 | 1189232051480428576:0 | 91 | LOSS(2) | 4,851,089 | 2,763,143 | 15M |
| 601 | 5800917795029909536:0 | 80 | WIN(1) | 7,378,819 | 4,066,264 | 15M |
| 602 | 1189231776602587168:0 | 87 | LOSS(2) | 8,382,509 | 4,567,485 | 15M |
| 603 | 1189231776602521632:1 | 87 | LOSS(2) | 5,202,274 | 2,923,435 | 15M |
| 604 | 1189231776602522656:0 | 88 | LOSS(2) | 10,981,979 | 6,066,699 | 15M |
| 605 | 1189231776602521634:0 | 92 | LOSS(2) | 3,798,444 | 2,144,355 | 15M |
| 606 | 1189231776602522144:0 | 98 | LOSS(2) | 17,085,569 | 8,897,421 | 30M |
| 607 | 1189231776602521636:0 | 89 | LOSS(2) | 3,785,898 | 2,144,968 | 15M |
| 608 | 1189231776602521640:0 | 95 | WIN(1) | 28,316,904 | 14,589,039 | 30M |
| 609 | 1189231776602521760:0 | 97 | LOSS(2) | 6,780,970 | 3,694,419 | 15M |
| 610 | 1189231776602521648:0 | 89 | LOSS(2) | 7,447,525 | 4,032,510 | 15M |
| 611 | 1189231776602521696:0 | 93 | LOSS(2) | 20,139,304 | 10,636,906 | 30M |
| 612 | 1189231776604618784:0 | 98 | LOSS(2) | 6,446,495 | 3,522,197 | 15M |
| 613 | 1189231776602525728:0 | 86 | LOSS(2) | 2,052,695 | 1,176,321 | 15M |
| 614 | 1189231776602529824:0 | 89 | LOSS(2) | 4,698,405 | 2,626,028 | 15M |
| 615 | 1189231776603045920:0 | 91 | LOSS(2) | 4,612,745 | 2,578,270 | 15M |
| 616 | 1189231776602538016:0 | 93 | LOSS(2) | 17,520,496 | 9,417,743 | 30M |
| 617 | 1189231776602783776:0 | 89 | WIN(1) | 18,610,085 | 10,020,203 | 30M |
| 618 | 1189231776602652704:0 | 90 | WIN(1) | 16,663,175 | 8,753,269 | 30M |
| 619 | 1189231780897488928:0 | 99 | LOSS(2) | 3,510,365 | 2,004,486 | 15M |
| 620 | 1189231778750005280:0 | 88 | LOSS(2) | 4,641,783 | 2,650,578 | 15M |
| 621 | 1189231777676263456:0 | 90 | LOSS(2) | 4,126,945 | 2,372,362 | 15M |
| 622 | 1189231776636076064:0 | 87 | WIN(1) | 13,492,795 | 7,396,117 | 15M |
| 623 | 1189231777139392544:0 | 90 | LOSS(2) | 3,846,389 | 2,181,656 | 15M |
| 624 | 1189231776669630496:0 | 87 | LOSS(2) | 2,110,389 | 1,205,932 | 15M |
| 625 | 1189240572695543840:0 | 99 | LOSS(2) | 6,317,095 | 3,554,767 | 15M |
| 626 | 1189236174649032736:0 | 98 | LOSS(2) | 7,749,117 | 4,138,694 | 15M |
| 627 | 1189233975625777184:0 | 92 | LOSS(2) | 4,842,834 | 2,697,425 | 15M |
| 628 | 1189231845321998368:0 | 82 | LOSS(2) | 2,511,005 | 1,460,277 | 15M |
| 629 | 1189232876114149408:0 | 91 | LOSS(2) | 5,964,297 | 3,220,658 | 15M |
| 630 | 1189231914041475104:0 | 84 | LOSS(2) | 7,554,500 | 4,239,015 | 15M |
| 631 | 1207246175112003616:0 | 95 | LOSS(2) | 10,475,381 | 5,577,680 | 15M |
| 632 | 1193735376229892128:0 | 93 | LOSS(2) | 2,519,626 | 1,423,428 | 15M |
| 633 | 1191483576416206880:0 | 90 | LOSS(2) | 6,231,823 | 3,507,728 | 15M |
| 634 | 1190357676509364256:0 | 94 | LOSS(2) | 8,342,021 | 4,474,273 | 15M |
| 635 | 1189231776602521632:2 | 78 | WIN(1) | 5,365,966 | 3,020,463 | 15M |
| 636 | 1154047404513689632:66 | 92 | WIN(1) | 8,543,646 | 4,590,879 | 15M |
| 637 | 1154047404513689632:34 | 90 | LOSS(2) | 5,886,940 | 3,266,971 | 15M |
| 638 | 1154047404513689632:70368744177666 | 84 | WIN(1) | 8,858,144 | 5,006,568 | 15M |
| 639 | 1154047404513689632:6 | 98 | LOSS(2) | 13,211,144 | 7,070,449 | 15M |
| 640 | 1154047404513689632:10 | 99 | LOSS(2) | 4,807,611 | 2,633,762 | 15M |
| 641 | 1154047404513689632:65538 | 94 | LOSS(2) | 4,902,270 | 2,703,818 | 15M |
| 642 | 1154047404513689632:32770 | 99 | LOSS(2) | 4,757,422 | 2,653,027 | 15M |
| 643 | 1154047404513689632:16386 | 96 | LOSS(2) | 6,401,532 | 3,441,679 | 15M |
| 644 | 1154047404513689632:8194 | 100 | LOSS(2) | 17,463,843 | 9,016,719 | 30M |
| 645 | 1154047404513689632:18 | 92 | LOSS(2) | 4,589,571 | 2,608,751 | 15M |
| 646 | 1154047404513689632:67108866 | 94 | LOSS(2) | 3,627,942 | 2,037,862 | 15M |
| 647 | 1154047404513689632:33554434 | 89 | LOSS(2) | 11,823,689 | 6,295,822 | 15M |
| 649 | 1154047404513689632:68719476738 | 94 | WIN(1) | 4,916,116 | 2,583,636 | 15M |

Row 608 is the largest third measurement in the lane so far
(28.3M nodes at 30M).

## Duplicate-key note

Row 628 `1189231845321998368:0` is the cross-class duplicate of
13758's row 580. This recovered pair (2,511,005 / 1,460,277 /
ttOverwrites 9,397) is node-identical to the 93rd-host published
pair, the 96th-host 13758 premeasure row 580, and the 95th host's
recovered gate+third measurement of row 580 (gate LOSS(2) 2,208,019
4/4 @15M, published in this session's main log). Three hosts, four
independent measurements, one key, one verdict.

## Handover

- Gate priority for 14103: the 11 WIN candidates (598, 599, 601,
  608 @30M, 617 @30M, 618 @30M, 622, 635, 636, 638, 649), then the
  LOSS rows in probe order (606/611/616/644 also need 30M gate
  budgets). Row 628 needs no new measurement.
- Premeasure completion: rows 648 (`1154047404513689632:16777218`,
  legal 100) and 650 (`1154047404513689632:34359738370`, legal 100).
- class 16513 (rows 651..703) has no measurement at all yet.

Standard disclosure: check.py/build.py not run (no full repo
checkout in the measurement sandbox, per convention). Standard
11x11 empty board UNKNOWN; no verdict consumed; all rows
adoption-pending scratch; WIN-row adjudication belongs to the
chain owner; nodes/wall_s are bookkeeping.