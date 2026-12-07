# 2026-12-07 n11 205th host: second-host verification of the 173rd kit (class-34263 segment 1128-1180 battery)

Long-term lane session (continuation; ~16:2x-17:xxZ). Latest main
re-checked at session start and again immediately before push.
Earlier in this session: 196th kit (`178962bd`), 6040 lane launch
(15:05:13Z), 199th kit (`60050b26`), 200th kit (`78bc4de2`), the
disclosed 174th-lane duplicate-staging incident, 201st kit
(`aa1f6bbd`), the disclosed ~15:54Z environment reset (non-persistent
mirror loss, rebuilt under the persistent mount), 202nd kit
(`22542e95`), the 203rd->204th renumber (parallel session had
published the 203rd, `2958c312`, a fresh-live third-host
verification of the 198th kit), and 204th kit (`cab7bffa`, the 193rd
kit SHV, fetch-back 6/6 string-exact). 6040 lane: r1739 resolved WIN
at 30M (the lane's first escalation); a concurrent-driver incident
with the parallel session was detected and resolved (this session's
duplicate driver killed, lane ceded to the parallel session's
driver; disclosed in the lane-state section below).

## Work item: 173rd kit SHV (zero-escalation segment battery, contiguous verified-span extension)

The 173rd kit measured rows 1128..1180 (serving_class 34263) with 4
fresh-cold 15M gate passes per row and pinned third_impl A/B pairs,
resolving 53/53 rows with zero 30M escalations (lightest segment of
the battery series): 4 WIN (r1136, r1137, r1170, r1180), 49 LOSS.
Verifying it extends the contiguous second-host-verified span of the
worklist frontier to rows 1128..1341 (173rd kit + 178th kit +
193rd kit + 198th kit chains). This session re-verified the
publication on an independent host without re-running any search:

- Mirror intake (zero manual transcription): 68 files fetched from
  live main via the GitHub App connector and written
  programmatically through the file-system write tool; staged under
  the persistent knowledge mount from the start. MANIFEST-sha256
  67/67 exact, README pinned hash exact, MANIFEST self-hash
  `588c2251…` pinned.
- Re-derivation (18 gates, ALL PASS, 3 runs byte-identical, rc=0):
  k18cal 2-pass exact `88,0,15000000,2,2794769` + third prefix
  (ttO 66,792, quads 95,670) + k18 input pin; 848 gate lines (53
  rows x 4 passes node-exact @15M, zero 30M lines, all rows
  decisive, keys/legal vs facts 53/53); 106 third lines (53
  resolving A/B pairs node-identical, wallS excluded, all clean,
  quads 95,670); two-impl agreement 53/53; results CSV byte-exact
  (54 lines); verify-report byte-exact (win=4 loss=49 indef=0,
  win_rows=[1136, 1137, 1170, 1180], two_impl 53/53, BAD=0); WIN
  rows node-exact vs published pins (r1136 5,638,052/6,602,327;
  r1137 3,306,094/3,804,765; r1170 9,024,422/10,600,882; r1180
  3,443,598/3,874,483); cross-segment duplicates r1136=r668 and
  r1137=r703 re-measured fresh and node-exact vs the README pins
  (third 6,602,327 / exp 3,739,685 / ttO 2,413,231 and 3,804,765 /
  2,108,283 / 211,137, both WIN); largest row r1164 (LOSS) node-exact
  (gate 12,515,248 / third 14,478,356) and confirmed as the segment
  max on both implementations; lane log 7 driver-session banners
  (pids 461/255/385/545/215/192/216, bin/third pins on every
  banner), exactly 1 k18cal OK line, 53 gate + 53 third lines all
  matching the transcripts, 59 row STARTs (53 unique + 6 restart
  duplicates r1144/r1149/r1151/r1155/r1156/r1172) with key/legal ==
  facts, 159 SKIP, zero escalation lines, DONE 06:20:47Z;
  queue/facts/inputs 53/53; README protocol pins present.
- Honesty note (disclosed in the kit README): the lane log carries
  exactly one k18cal OK line; the driver script's `k18cal.gate.ok`
  completion marker short-circuits the guard on restarts, so the
  173rd README's "re-derived calibration byte-exact on every
  restart" phrasing overstates the restart behavior. The
  calibration itself was verified byte-exact at battery start
  (01:22:53Z) and the marker survived the disclosed incidents; the
  measurement is unaffected.
- Re-derivation record shipped as output/rederivation-data.json
  (deterministic JSON, byte-compared every run, gate 4.1).
- Tamper controls live-measured, all fail-closed, no false PASS:
  T1 {1.3, 4.1}; T2 (duplicate gate line, inert, disclosed) {1.2,
  2.2}; T2b {1.2, 2.3}; T3 (gate nodes bump) {1.2, 2.2, 2.5, 3.1,
  4.1}; T3b (third nodes bump) {1.2, 2.3, 2.5, 3.1, 4.1}; T4 (CSV
  verdict flip) {1.2, 2.5}; T5 (report win count) {1.2, 2.6}; T5b
  (report win_rows) {1.2, 2.6}; T6 (log gate line removed) {1.2,
  3.1}; T7 (banner pid) {1.2, 3.1}; T8 (queue row dropped) {1.2,
  3.2}; T9 (facts legal bump) {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1};
  T10 (README worklist sha) {1.2, 3.3}; T11 (k18cal nodes bump)
  {1.2, 2.1}; T12 (third key tamper) {1.2, 2.3}; T13 (third B line
  deleted) {1.2, 2.3, 2.4} + fail-closed crash at 2.5 (157th
  convention, disclosed); T14 (shipped JSON +1B, restored) {4.1}.
- Kit MANIFEST fixed point: capture re-pinned after the ALL-PASS
  version was placed, 3 runs byte-identical `9e7fa4b2…`, kit
  MANIFEST self-hash `dc6c8f59…`.

## Lane state (6040-lane concurrent-driver incident, disclosed)

- r1739 = the 6040 lane's first 15M 4/4 INDET -> 30M escalation,
  resolved WIN at 30M (gate 4/4 node-exact result=1 nodes=18,376,126;
  third pair node-identical result=1 nodes=22,017,893). r1740 WIN
  (gate 14,757,339 @15M, third 17,380,805 @30M), r1741 LOSS
  (7,516,617 / 8,887,887), r1742 WIN (8,238,566 / 9,607,045), r1743
  escalated to 30M at 16:34:34Z.
- **Concurrent-driver incident (honest disclosure)**: this session
  misdiagnosed the 16:16:46Z driver (banner pid=4479) as dead (log
  quiet for ~11 min after its 30M pp1; no lane process visible in
  this environment's /proc) and relaunched at 16:24:25Z (pid 3178).
  In fact pid 4479 was a driver launched by the parallel session in
  ITS environment (invisible to this /proc) and was alive the whole
  time; the quiet period was the 30M pass duration plus mount sync
  delay. The relaunch created two drivers racing the same queue.
  Concurrent-write symptoms in the shared-mount log: this session's
  driver banner + SKIP lines were lost by the sync layer (not
  present in the current log), and duplicate lines appeared
  (r1740 third pair line twice, START r1741/r1742 twice). The
  parallel session relaunched again at 16:30:19Z (banner pid=205,
  deadline ~19:30Z). This session killed its own driver (pid 3178)
  at ~16:36:40Z and ceded the lane to the parallel session's driver.
- **Measurement-safety assessment**: no raw was corrupted. The
  per-pass `.out` files are written whole by deterministic engines
  (last writer wins with byte-identical content), the per-pass
  `# replay_done` markers and per-row `.done`/`.third.done` guards
  make row processing idempotent, and node-exactness is asserted per
  pass file by whichever driver reads it. The damage is confined to
  the lane log transcript (lost lines + duplicates), which the
  assembler does not parse (it reads the per-pass raws); the log
  gaps and duplicates must be disclosed in the eventual 6040-lane
  kit README.
- **Lessons**: (a) /proc visibility is per-environment: a lane driver
  launched by a parallel session in its own environment is INVISIBLE
  here, so "no process in /proc" does NOT imply the lane is dead when
  the lane dir is on the shared knowledge mount; (b) before any
  relaunch of a shared-mount lane, wait for a full banner-cycle (a
  new banner from another session means the lane is owned and alive
  elsewhere) and treat duplicate log lines as a concurrency alarm;
  (c) the 3-point death diagnosis (log tail + newest file mtime +
  /proc) must be applied per-environment with cross-environment
  ownership (banners) checked first.
- Parallel session's class-14295 lane (rows 1836-1890): running, at
  r1837/r1838 (r1837 LOSS at 15M). Not interfered with.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root
{60,27}, third move {100,108}, S2 and all closure classes (34263
included) UNKNOWN at all times. Verdicts NOT consumed; all rows
adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only; nodes/wall_s are df-pn bookkeeping. This kit is a
reproducibility verification only; no verdict follows from it.
check.py/build.py not run (sandbox has no repo clone; customary
disclosure). Host computer unreachable (scheduled task run).
