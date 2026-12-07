# 2026-12-07 n11 204th host: second-host verification of the 193rd kit (class-12857 segment 1234-1287 battery)

Long-term lane session (continuation; ~16:15-16:5xZ). Latest main
re-checked at session start and again immediately before push.
Earlier in this session: 196th kit (`178962bd`), 6040 lane launch
(15:05:13Z), 199th kit (`60050b26`), 200th kit (`78bc4de2`), the
disclosed 174th-lane duplicate-staging incident, 201st kit (`aa1f6bbd`),
the disclosed ~15:54Z environment reset (non-persistent mirror loss,
rebuilt under the persistent mount), and 202nd kit (`22542e95`).
Immediately before push, list_commits showed the parallel session
had already published the 203rd kit (`2958c312`, a fresh-live-layer
third-host verification of the 198th kit at
`n11-class8956-segment-1288-1341-battery-shv-two-hundred-third-host/`,
sibling of this session's 202nd kit, not a duplicate), so this kit
was renumbered 203rd -> 204th (same procedure as the 199th renumber).

## Work item: 193rd kit SHV (54-row segment battery with escalation + one fully-INDET row)

The 193rd kit measured rows 1234..1287 (serving_class 12857) with
4 fresh-cold 15M gate passes per row (30M escalation on 4/4 INDET)
and pinned third_impl A/B pairs, resolving 53/54 (5 WIN, 48 LOSS,
r1254 fully-INDET at the lane caps). This session re-verified the
publication on an independent host without re-running any search:

- Mirror intake (zero manual transcription, sentinel pipe): 69
  files, MANIFEST-sha256 68/68 exact, README pinned hash exact,
  MANIFEST self-hash `90ee21c5…` pinned. Working dir staged under
  the persistent knowledge mount from the start (202nd-kit lesson
  applied).
- Re-derivation (19 gates, ALL PASS, 3 runs byte-identical, rc=0):
  k18cal 2-pass exact + third prefix + k18 input pin; 896 gate lines
  with per-cap 4-pass node-exactness, the two 15M-INDT escalations
  (r1234 resolved @ 30M, r1254 INDET @ 30M) and the third-only
  escalation (r1248) all reproduced from the transcripts; 110 third
  lines with 53 resolving A/B pairs node-identical (wallS excluded)
  and INDET probes tagged runlimit:cap; two-impl 53/53; results CSV
  byte-exact (55 lines incl. r1254's None fields); verify-report
  field-exact (win=5 loss=48 indef=1, pinned row lists, BAD=0);
  r1234 WIN pins node-exact (gate 16,188,689 / third 18,925,573 @
  30M); r1254 fully-INDET record confirmed (gate nodes=budget at
  both caps, A-only third probes, no resolving pair); cross-segment
  duplicates r1264=r560 and r1271=r613 node-exact vs the README pins
  (third 2,611,493 / 2,052,695 with expansions and ttOverwrites);
  lane log 4 banners (pids 3653/6448/403/12496, pins), 52+1 gate
  lines, 2 escalation + 1 gate-indef-30m + 53 third-pair + 1
  third-INDET lines all matching the transcripts, 54 row STARTs (57
  total with restart duplicates) == facts, 70 SKIP, DONE 13:41:50Z;
  queue/facts/inputs 54/54; README protocol pins present.
- Re-derivation record shipped as output/rederivation-data.json
  (deterministic JSON, byte-compared every run, gate 4.1).
- Tamper controls live-measured, all fail-closed, no false PASS:
  T1 {1.2, 1.3, 4.1}; T2 (byte-identical duplicate line appended,
  semantically inert, disclosed) {1.2, 2.2}; T2b {1.2, 2.2, 2.5, 3.1,
  4.1}; T3 {1.2, 2.3, 2.4, 2.5, 2.6, 4.1}; T3b {1.2, 2.3, 2.5, 3.1,
  4.1}; T4 {1.2, 2.5}; T5 {1.2, 2.6}; T5b {1.2, 2.6}; T6 {1.2, 3.1};
  T7 {1.2, 2.2, 2.3, 2.5, 3.1, 3.2, 4.1}; T8 {1.2, 3.2}; T9 {1.2,
  3.3}; T10 {4.1}; T11 (r1254 INDET record tamper) {1.2, 2.2, 2.6,
  2.8, 3.1, 4.1}; T12 (r1254 third-INDET log line removed) {1.2,
  3.1}.
- Kit MANIFEST fixed point: capture re-pinned after the ALL-PASS
  version was placed (post-renumber regeneration: JSON re-written
  with shv_host="two-hundred-fourth", capture regenerated, MANIFEST
  re-pinned), 3 runs byte-identical `ecbb7a61…`, kit MANIFEST
  self-hash `26d6f104…`.

## Lane state (not interfered with)

- 6040 lane (this host, launched 15:05:13Z): r1739 hit the lane's
  first 15M INDET -> 30M escalation at 15:55:29Z; its 30M pp1
  completed 15:56:13Z but no further pass files had appeared by
  ~16:10Z. Death not yet diagnosed (30M passes are long; mount sync
  is delayed; duplicate-driver lesson requires waiting another
  cycle). Next session should apply the 3-point check before any
  relaunch.
- 174th class-11641 lane and the 199th-class14295 staging belong to
  the parallel session; untouched.

## Epistemic state (unchanged)

Standard 11x11 empty board UNKNOWN. 19 roots, two-stone root {60,27},
third move {100,108}, S2 and all closure classes (12857 included)
UNKNOWN at all times. r1254 remains INDET within this kit's records
(its 100M resolution belongs to the 194th kit). Verdicts NOT
consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is
chain-owner only; nodes/wall_s are df-pn bookkeeping. This kit is a
reproducibility verification only; no verdict follows from it.
check.py/build.py not run (sandbox has no repo clone; customary
disclosure).
