# n11 238th host: class-16008 segment 1616-1670 battery complete (55 rows: 12 WIN, 43 LOSS, 0 INDEF; two-implementation agreement 55/55; 0 cross-segment dupkey anchors; 11 forward-dup sources all first measurements)

Experiment date: 2026-12-08 (lane staged by the 171st prep session;
first productive generation 2026-12-08 08:48:42Z; queue complete
19:32:09Z LANE16008_DONE; assemble, consolidate and this publication
by the 2026-12-08 ~18:52Z long-term-lane session, which reclaimed the
orphaned lane at 18:58:38Z (claim
research/log/2026-12-08-n11-lane-reclaim-16008-1900z.md, commit
efc0417a, published BEFORE the relaunch) after the prior driver died
~17:56Z mid r1664 15M pp3. Host ordinal re-checked against main
immediately before push (237th = r5919 third-60M battery kit; no
238th+ existed at push time).

**Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and every closure class are
UNKNOWN at all times. No verdict is consumed by this experiment; all
rows remain adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss
distance.**

## Segment and result

- Probe worklist rows 1616..1670, 55 rows, all serving_class 16008
  (worklist sha256-pinned copy `202992f5434aeeaa...`, byte-identical
  to all prior lanes' copies; boundary rows 1615=15453 /
  1671=5535). Legal 79..99.
- Gate battery: 4 independent fresh-cold passes @15M per row
  (node-exact on replay fields 4-8, wall_s excluded); 4/4 INDET
  escalates to a decisive 30M battery (6 rows escalated: r1621,
  r1624, r1625, r1642, r1654, r1657). Third: pinned third_impl.js
  A/B pair at the resolving cap, node-identical (wall_s excluded).
  k18cal chain pins verified at every launch: gate
  `88,0,15000000,2,2794769` x2, third prefix
  `third,k18cal,5,88,88,2,3206199,1825665`.
- **55/55 rows measured: 12 WIN [1618, 1621, 1624, 1632, 1635,
  1646, 1653, 1659, 1660, 1664, 1666, 1669], 43 LOSS, 0 INDET.
  Assembler BAD=0.**
- **Two-implementation agreement 55/55 (gate vs third). Zero
  unresolved rows, zero open gaps for this segment.** With the
  231st (23966), 228th (14743) and 229th (11641) precedents, this
  is another full-class segment with every row measured on both
  implementations.
- WIN detail (gate nodes / cap): r1618 @10,222,240 15M; r1621
  @20,329,998 30M; r1624 @23,826,166 30M; r1632 @14,248,170 15M;
  r1635 @13,730,164 15M; r1646 @3,933,301 15M; r1653 @13,903,982
  15M; r1659 @8,155,727 15M; r1660 @6,011,699 15M; r1664
  @7,611,903 15M; r1666 @3,463,676 15M; r1669 @5,508,262 15M.
  Gate node totals: sum 416,507,095, max decisive 23,826,166
  (r1624); third node totals: sum 486,417,326, max 28,491,061.

## Duplicate keys: 0 cross anchors, 11 forward sources (all first measurements)

Intra-segment duplicates: 0 (55 unique keys). Cross vs rows
1..1615: 0 (string-compared; staging awk + assembler
re-derivation agree). No reproduction obligation arises from
earlier segments.

Forward duplicates (later worklist rows sharing this segment's
keys, so this segment anchors future cross-checks): 11 segment
rows — r1623=r21098; r1632=r8793; r1641=r16820; r1646=r16510;
r1647=r43320; r1654=r41097 AND r1654=r57155 (double partner);
r1663=r8855; r1666=r21289; r1668=r21162; r1669=r8558;
r1670=r15161 (awk re-derivation at reclaim 19:00Z, identical to
the 13:49Z claim set). **None of the 12 partner rows is measured
in any lane output on the knowledge mount (machine-checked at
closeout)** — every duplicate is a first measurement; no
node-exact reproduction was required and none failed. Note for
future lanes: **r1669 is a WIN row**, so partner r8558 carries a
WIN-keyed forward obligation when measured; r1632 and r1646 are
also WIN rows (partners r8793, r16510 WIN-keyed); the other
eight sources are LOSS rows.

## Driver history and incidents (honest record)

- Staged by the 171st prep session; 78 START lines across many
  generations since 08:48:42Z (13:49Z reclaim 097a1188, 15:15Z
  re-reclaim c8415d9d lineages).
- The 15:15Z-lineage driver died ~17:56:05Z mid r1664 15M pp3
  (env reset of its hosting session); this session reclaimed
  (claim BEFORE relaunch, efc0417a) and relaunched 18:58:57Z
  (gen-15): r1664 resumed at pp3 and resolved WIN(1) @7,611,903.
- This session's 19:05Z preverify attempt hit the 120s bash cap
  and reset the execution environment, killing gen-15 mid r1666
  15M pp4 (pp1-3 complete, zero completed-pass loss; incident
  disclosed in
  research/log/2026-12-08-n11-inflight-preverify-25835-16008-1908z.md).
  Gen-16 relaunch 19:10:54Z resumed r1666 at pp4 (4/4 node-exact
  WIN(1) @3,463,676) and completed the queue 19:32:09Z
  (LANE16008_DONE, correct DONE label).
- In-flight independent preverify snapshot 19:08Z (50 rows,
  BAD=0) published at commit 6dc00d5e before completion.

## Independent verification

Assembler re-derivation from raw transcripts (this kit's
results-gate-16008.csv + verify-report-16008.txt, BAD=0) and the
published from-scratch preverify (n11-lane-preverify-25835-16008-20261208,
report-16008-1908z.txt, 50/55 rows at snapshot, BAD=0). A
second-host re-parse by a non-publisher session is welcome per
fleet convention.

## Epistemic state

Standard 11x11 empty board UNKNOWN. All rows adoption-pending
scratch; verdicts NOT consumed; WIN/LOSS adjudication is
chain-owner only. check.py / build.py not run (no repo checkout;
customary disclosure).

Kit: input/ (55 row inputs + k18.input.csv +
rows1616-1670-facts.txt; probe-worklist.csv excluded per the
227th-kit 70-file convention), output/ (lane16008.log,
raw-gate-passes.txt.part1of2 + part2of2, raw-third.txt,
raw-k18cal.txt, results-gate-16008.csv,
verify-report-16008.txt), scripts/ (lane16008.sh,
assemble_lane16008.py, consolidate_lane16008.py, gen_manifest.py),
queue.txt, MANIFEST-sha256.
