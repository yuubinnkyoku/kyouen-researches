# 2026-12-07 n11 206th host: second-host verification of the 175th kit (class-5690 segment 1075-1127 battery)

Long-term lane session (continuation; evening segment). Latest main
re-checked at session start and again immediately before push.
Earlier in this session: 204th kit (`cab7bffa`, the 193rd kit SHV),
205th kit (`fe585849`, the 173rd kit SHV, fetch-back 6/6
string-exact, completing the contiguous second-host-verified span
rows 1128..1341), and the disclosed 6040-lane concurrent-driver
incident (duplicate driver launched on a misdiagnosed death; killed
this session's own driver ~16:36:40Z and ceded the lane to the
parallel session's driver; lane owned by the parallel session since
then, monitored only, no relaunch from this session).

## Work item: 175th kit SHV (heaviest-escalation segment battery, contiguous verified-span extension to rows 1075..1341)

The 175th kit measured rows 1075..1127 (serving_class 5690) with 4
fresh-cold 15M gate passes per row and pinned third_impl A/B pairs:
19 WIN, 31 LOSS, 3 gate-indef-30m (r1079/r1112/r1119), 18 gate
escalations to 30M (the heaviest escalation share of the battery
series; 35 rows resolved at 15M) and 5 third-only escalation rows
(r1078/r1084/r1095/r1114/r1117: gate decisive at 15M, third pair
resolving only at 30M). Verifying it extends the contiguous
second-host-verified span of the worklist frontier to rows
1075..1341 (267 rows: 175th + 173rd + 178th + 193rd + 198th kit
chains). This session re-verified the publication on an independent
host without re-running any search:

- Mirror intake (zero manual transcription): 68 files fetched from
  live main via the GitHub App connector and written
  programmatically through the file-system write tool; staged under
  the persistent knowledge mount from the start. MANIFEST-sha256
  67/67 exact, README pinned hash exact, MANIFEST self-hash
  `35c593b1…` pinned.
- Re-derivation (17 gates, ALL PASS, 3 runs byte-identical, rc=0):
  k18cal 2-pass exact `88,0,15000000,2,2794769` + third prefix
  (ttO 66,792, quads 95,670) + k18 input pin; 1,136 gate lines (53
  rows x 4 passes node-exact @15M + 18 escalated rows x 4 passes
  node-exact @30M, 15 decisive + 3 indef with nodes == budget+1,
  keys/legal vs facts 53/53); 126 third lines (50 resolving A/B
  pairs node-identical, wallS excluded; 5 third-only escalations;
  3 fully-INDET rows A-only runlimit:cap at both caps, nodes
  15,000,001/30,000,001); two-impl agreement 50/50 (the 3 indef
  rows INDET on both implementations); results CSV byte-exact (54
  lines); verify-report byte-exact (win=19 loss=31 indef=3,
  indef_rows=[1079, 1112, 1119], two_impl 50/50, BAD=0); README pins
  node-exact (largest decisive r1099 LOSS gate 22,033,675 / third
  26,296,016 @30M; indef third A-side expansion 15,172,778 /
  15,424,986 / 15,296,022; segment sums 656,847,387 / 669,173,584);
  third-only escalation rows exactly [1078, 1084, 1095, 1114,
  1117]; lane log forensics: 8 driver-session banners (pids
  460/254/384/482/302/3257/251/11574, bin/third pins on every
  banner), exactly 1 k18cal OK line, 53 gate lines == transcripts
  (35 @15M + 15 @30M + 3 gate-indef-30m), 20 escalation lines (18
  rows + disclosed duplicate lines r1093/r1119), 52 third-pair
  lines (49 rows + disclosed duplicates r1090/r1095/r1118; r1093's
  third line lost to the disclosed clobber), 3 third-INDET lines,
  62 STARTs (52 unique rows; r1094's START lost to the clobber; 10
  duplicated rows) all key/legal == facts, 174 SKIP, DONE
  09:45:34Z; queue/facts/inputs 53/53; README protocol pins
  present.
- Honesty notes (disclosed in the kit README): (a) the lane log's
  clobber losses and duplicate lines pinned by gate 3.1 are the
  machine-checked footprint of the 175th kit's disclosed
  cross-environment duplicate-driver incident (09:07:39-09:20:24Z);
  the raw per-pass files and .done records are the ground truth and
  are unaffected, and every verdict here is re-derived from the raw
  transcripts, not the log. (b) The single k18cal OK line is
  consistent with the driver's `k18cal.gate.ok` marker
  short-circuiting the guard on restarts (the 175th README's
  "re-derived on every restart" phrasing overstates the restart
  behavior; same note as the 205th kit; the calibration itself was
  verified byte-exact at battery start and re-derived byte-exact
  here). (c) The 3 gate-indef rows remain INDET within this kit's
  records; their 100M resolution belongs to the 177th kit (verified
  by the 180th/188th hosts) and is not consumed here.
- Driver development note: the first full run had 3 driver-side pin
  bugs (gate-line count formula omitted the 3 gate-indef-30m lines;
  the indef third A-side expansion pin read the nodes field instead
  of the expansion field; a README pin check expected a figure the
  175th README does not contain). All three were driver pin errors,
  fixed before the capture; no mirror or published data was touched.
- Tamper controls live-measured, all fail-closed, no false PASS:
  T1 {1.3, 4.1}; T2 (duplicate gate line, inert, disclosed) {1.2,
  2.2}; T2b {1.2, 2.3}; T3 (gate nodes bump) {1.2, 2.2, 2.5, 2.7,
  3.1, 4.1}; T3b (third nodes bump) {1.2, 2.3, 2.5, 2.7, 3.1,
  4.1}; T4 (CSV verdict flip) {1.2, 2.5}; T5 (report win count)
  {1.2, 2.6}; T5b (report win_rows) {1.2, 2.6}; T6 (log gate line
  removed) {1.2, 3.1}; T7 (banner pid) {1.2, 3.1}; T8 (queue row
  dropped) {1.2, 3.2}; T9 (facts legal bump) {1.2, 2.2, 2.3, 2.5,
  3.1, 3.2, 4.1}; T10 (README worklist sha) {1.2, 3.3}; T11
  (k18cal nodes bump) {1.2, 2.1}; T12 (third key tamper) {1.2,
  2.3}; T13 (third B line deleted) {1.2, 2.3, 2.4, 2.5, 2.6, 2.7,
  3.1, 4.1} fail-closed without crash (this driver treats a missing
  pair member as a data mismatch, unlike the 205th kit's
  exception-crash; disclosed); T14 (shipped JSON +1B, restored)
  {4.1}; T15 (indef third A expansion bump r1079 @30M) {1.2, 2.7};
  T16 (indef third A nodes-field bump r1079 @30M) {1.2, 2.3, 2.7};
  T17 (report indef count) {1.2, 2.6}; T18 (log escalation gate line
  removed r1093) {1.2, 3.1}. T15/T16 do not trip 4.1 because the
  indef rows' third details are intentionally absent from the JSON
  record (third_* null by design; disclosed in the kit README).
- Kit MANIFEST fixed point: capture re-pinned after the ALL-PASS
  version was placed, 3 runs byte-identical `fe1dc383…`, kit
  MANIFEST self-hash `ef457229…`.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (5690
included) UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes/wall_s are df-pn bookkeeping. This kit is a
reproducibility verification only; no verdict follows from it.
check.py/build.py not run (sandbox has no repo clone; customary
disclosure). Host computer unreachable (scheduled task run).
