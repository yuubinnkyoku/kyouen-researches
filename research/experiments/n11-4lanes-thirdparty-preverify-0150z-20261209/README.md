# n11 4-lane third-party inflight preverify (14161 / 14168 / 14170 / 14171) — ~0150Z snapshot, 2026-12-09

Third-party (not the lane owner) read-only LIVE snapshot of the four
closeout-queue lanes owned by the 04f5c9e1 reclaim lineage (drivers
relaunched 00:41:49-54Z after the ~00:41Z hosting-env reset). Nothing was
written to any lane dir, any battery dir, or any owner asset. This kit
follows the third-party inflight-preverify precedents (ad398fa2, 8da547d8,
3abfc488, c146fa4d) and the concurrent owner snapshot published at 00:50Z
(`25407008`/`18b8e9f2`/`0a607f52`/`8c1a276a`/`402dfa23`,
`n11-inflight-preverify-4lanes-0050z-20261209`, 142 rows).

A from-scratch parser (`preverify_4lanes.py`, written independently of the
owner kit's parsers; no code shared with any lane assembler) re-derives
every completed row's verdict from the primary per-pass transcripts on the
knowledge mount. In-flight and pending rows are disclosed as such, never
verdict-claimed.

## Snapshot state (both parser runs, 01:45-02:00Z)

| lane | rows | measured | win | loss | indef | two-impl | third-INDET | in-flight |
| ---- | ---- | -------- | --- | ---- | ----- | -------- | ----------- | --------- |
| 14161 (5738-5795) | 58 | 45 | 9 | 36 | 0 | 44/44 | r5778 (owner 60M battery: A WIN(1) @34,961,532 @60M clean 01:38:06Z, B in flight, prereg e34920cf) | r5783 (gate 15M pp1-2 written) |
| 14168 (5854-5911) | 58 | 34 | 6 | 28 | 0 | 33/33 | none | r5887 third-pending (gate 30M LOSS(2) @19,357,865 4/4 done 01:26:37Z; third A@30M written 01:38Z, pair pending) |
| 14170 (5912-5969) | 58 | 28 | 8 | 20 | 0 | 25/25 | r5919, r5931 (both resolved WIN(1) by the published 237th/239th/246th 60M battery kits) | r5939 third-pending (gate 30M WIN(1) @15,244,617 4/4 done 01:36:02Z; third A@15M written 01:40Z) |
| 14171 (2724-2779) | 56 | 46 | 10 | 36 | 0 | 45/45 | r2746 (resolved LOSS(2) by the published 245th 60M battery kit) | r2770 (gate 30M escalation pp1-2 written) |

Total: 153 measured rows re-derived (33W/120L/0I), 151 third-done rows
(147 resolved two-impl + 4 third-INDET with published/in-flight battery
resolutions), 0 substantive derivation failures, 0 WIN/LOSS conflicts.

Delta vs the owner's 00:50Z kit (142 rows): +11 rows closed between
00:45Z and the snapshot — 14161 r5780 (LOSS(2) gate 30M @15,898,077 +
third @18,731,577), r5781 (WIN(1) @6,079,618 + third @7,042,692), r5782
(LOSS(2) @8,720,851 + third @10,216,484); 14168 r5884/r5885/r5886
(LOSS(2) each, two-impl) + r5887 gate; 14170 r5937 third pair closed
(LOSS(2) @21,315,886 @30M, cap-asymmetry verdict-only per ledger-v2) +
r5938 (LOSS(2) @12,419,914 + third @14,838,282) + r5939 gate; 14171
r2768 (LOSS(2) gate 30M @18,477,091 + third @21,769,319), r2769
(LOSS(2) @8,247,465 + third @9,807,424).

## Checks (all machine-checked; PREVERIFY_BAD=0, twice)

- S1 per-lane snapshot listing (bounded set; 613/…/…/… files).
- S2 pinned worklist sha256 202992f5... (fleet pin); all done rows are
  worklist rows; per-lane row range / serving class re-derived.
- S3 gate: all 153 measured rows re-derived 4/4 pp node-exact
  (result+nodes at the done cap, key/legal vs worklist, budget == cap).
- S4 third: all 151 third-done rows re-derived (A/B pair node-identity
  on fields 1-9,11-, wall excluded; clean status; nodes < cap;
  pair-identical marker); 4 INDET rows verified as A-side
  runlimit:cap raws at both caps.
- S5 two-impl: 147/147 resolved-third rows agree with the gate verdict;
  0 conflicts.
- S7 lane log: every START line's key/legal agrees with the worklist.
- S8 k18cal markers (gate x2 `88,0,15000000,2,2794769` + third pinned
  prefix) and all .err files 0 bytes, per lane.
- X1 cross-lane dupkey inside the 4 lanes: no pair has both sides
  measured yet (r5786/r5902, r5794/r5960, r5793/r2771, r5910/r5967,
  r5911/r2777, r5969/r2779 all still single-sided or unmeasured).
- X2 external anchors re-derived from partner-lane PRIMARY raws
  (12857 lane gate+third; 143rd gate lane), all node-exact:
  - CLOSED with third on both sides: r5755==r1272 (WIN(1) gate
    @9,974,293 + third @11,769,370), r5871==r1275 (WIN(1) @7,055,066 +
    third @8,238,527), r5929==r1278 (WIN(1) @6,295,954 + third
    @7,348,597), r2742==r1280 (LOSS(2) @3,829,414 + third @4,316,276).
  - Gate-side closed, this snapshot's lanes add the key's FIRST decisive
    third measurement: r5772==r583 (LOSS(2) @2,912,845; third
    @3,337,342), r2759==r585 (WIN(1) @3,172,022; third @3,628,170),
    r5779==r636 (WIN(1) @7,307,912; third @8,543,646), r2766==r638
    (WIN(1) @7,653,487; third @8,858,144).
  - Obligations still pending (rows not yet reached by the drivers):
    r5889==r593 (LOSS(2) @2,504,702 expected), r5896==r646 (LOSS(2)
    @3,168,656), r5947==r597 (LOSS(2) @12,769,284), r5954==r649 (WIN(1)
    @4,207,891).

## Determinism

Two full runs back-to-back (01:45-01:52Z, 01:54-02:00Z):
`preverify-4lanes-output.txt` == `preverify-4lanes-output-run2.txt`
byte-identical (diff exit 0), and the 1235-file sha256 manifests are
byte-identical: no raw file changed or appeared between the runs
(snapshot stable; drivers mid-pass at snapshot time — last owner-lane
raw writes 01:37-01:40Z, disclosed).

## Honest disclosure: k18cal check bug in the first parser pass

The first parser pass (pre-fix, not published as kit output) reported 4
k18cal FAILs. Root cause: the parser sliced the k18cal replay line with
python `[4:9]` where the lane scripts' pinned comparison is
`cut -d, -f4-8` (1-based) = python `[3:8]`; the raws themselves were
always correct (`88,0,15000000,2,2794769` x2 + third pinned prefix, all
four lanes). After the one-line fix, both published runs report
PREVERIFY_OK=346 / PREVERIFY_BAD=0. No verdict, row, or anchor value was
affected. The buggy pass's per-row S3/S4/S5/X results were identical to
the fixed runs on every row present in both.

## Fleet context observed (not touched)

- The owner session's r5778 third-60M battery (prereg e34920cf,
  launched 00:31:14Z, killed by the ~00:41Z env reset, relaunched
  00:41:49Z, A-side attempt-1 hit runlimit:wall @6,029,312 disclosed in
  the owner battery log, relaunched 01:27:57Z) completed A =
  WIN(1) @34,961,532 @60M clean at 01:38:06Z; B side in flight at
  snapshot time. The 247th host kit is the owner's to publish.
- This session separately reclaimed and relaunched the two top orphan
  lanes 34197 and 15601 (claim
  `research/log/2026-12-09-n11-lane-reclaim-34197-15601-0145z.md`,
  pushed BEFORE relaunch); those lanes are NOT part of this preverify
  kit.

## Epistemic state

Standard 11x11 empty board: UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and every closure class (incl. 14161, 14168,
14170, 14171, 34197, 15601) UNKNOWN at all times. No verdict is consumed
by these lanes; all rows remain adoption-pending scratch; WIN/LOSS
adjudication is chain-owner only. nodes/wall_s are df-pn bookkeeping,
not win/loss distance. check.py/build.py not run (no repo checkout;
customary disclosure). Computer unreachable (scheduled task).
